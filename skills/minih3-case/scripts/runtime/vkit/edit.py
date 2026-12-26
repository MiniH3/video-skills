"""Lossless local picture replacement plus separate playback copies and technical checks."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import re

from .core import (contained, digest, ensure, file_id, fraction_string, local_file, ratio,
                   read_doc, seal, sentence, verify, whole, write_doc)
from .media import (exact_range, extract_frames, ffmpeg, inspect_media, probe, summary)
from .plan import check_binding, check_plan, ensure_edit_source, ensure_match
from .shots import asset_id, samples, shot_id


def frame_hashes(path, media):
    text = ffmpeg([path], ["-map", f"0:{media['video_stream']}", "-an", "-c:v", "rawvideo",
                           "-pix_fmt", media["pixel_format"], "-fps_mode", "passthrough",
                           "-threads", "1", "-f", "framehash", "-hash", "SHA256", "-"])
    hashes = [line.split(",")[-1].strip() for line in text.splitlines()
              if line and not line.startswith("#")]
    ensure(len(hashes) == media["count"] and all(re.fullmatch("[a-f0-9]{64}", h) for h in hashes),
           "Frame hashing did not cover the full clip")
    return hashes


def _presentation(track, container, info):
    """Exclude a final decoded AAC tail only when the track end and packet timing agree."""
    tb = ratio(info["streams"][0]["time_base"])
    hz = track["sample_rate"]
    n, drift = 0, Fraction(0)
    for f in info["frames"]:
        pts = f.get("best_effort_timestamp")
        ensure(type(pts) is int, "Audio timestamps are incomplete")
        drift = max(drift, abs(pts * tb - Fraction(n, hz)))
        n += whole(f.get("nb_samples"), "sample count", 1)
    ensure(n and drift <= max(tb, Fraction(1, hz)) and drift <= Fraction(1, 500),
           "Audio has a gap, overlap or offset. Review it before cutting")
    keep = n
    if track["codec"] == "aac" and "mov" in container.split(",") and track.get("duration"):
        declared = ratio(track["duration"], "audio duration") * hz
        if declared != n:
            # One AAC packet can decode to 1024 samples despite a shorter duration in the MP4.
            # Never guess from the video length or remove a genuinely longer soundtrack.
            final = info["frames"][-1]
            span = final.get("duration", final.get("pkt_duration"))
            start = final["best_effort_timestamp"] * tb * hz
            ensure(type(span) is int and declared.denominator == 1 and
                   start == n - final["nb_samples"] and 0 < declared - start < final["nb_samples"]
                   and start + span * tb * hz == declared,
                   "AAC length differs from its track or final packet. Confirm the audio edit externally")
            keep = int(declared)
    return {"channels": track["channels"], "rate": hz, "samples_per_channel": keep,
            "decoded_samples_per_channel": n, "excluded_tail_per_channel": n - keep,
            "largest_timestamp_delta": fraction_string(drift)}


def _audio_span(path, media):
    track = media["audio"][0]
    info = probe(path, "stream=time_base:frame=best_effort_timestamp,nb_samples,duration,pkt_duration",
                 ("-select_streams", str(track["stream"]), "-show_frames"))
    return _presentation(track, media["container"], info)


def _trim(span):
    if span["excluded_tail_per_channel"]:
        return ["-af", f"atrim=end_sample={span['samples_per_channel']}"]
    return []


def audio_options(path, media):
    if not media["audio"]:
        return []
    # Verify offsets, discontinuities and any AAC tail first. After an intermediate
    # MKV, converting rounded milliseconds back to samples can shift packet PTS.
    # Give each sample one tick and derive times from the presented sample count.
    # Neither filter resamples, fills gaps or changes the samples themselves.
    span = _audio_span(path, media)
    filters = _trim(span)[1:] + ["asettb=1/sr", "asetpts=N"]
    return ["-af", ",".join(filters)]


def sound_check(path, media):
    """Verify normalized presentation PCM, sample count, channel count and the source clock."""
    if not media["audio"]:
        return None
    track = media["audio"][0]
    span = _audio_span(path, media)
    text = ffmpeg([path], ["-map", f"0:{track['stream']}", "-vn", *_trim(span),
                           "-c:a", "pcm_s32le", "-f", "hash", "-hash", "SHA256", "-"])
    check = re.fullmatch("SHA256=([a-f0-9]{64})", text.strip())
    ensure(check, "Could not hash the decoded audio")
    return {"sha256_pcm_s32le": check[1], **span}


def _same_pcm(a, b):
    if a is None or b is None:
        return a is b
    return all(a[k] == b[k] for k in ("sha256_pcm_s32le", "channels", "rate", "samples_per_channel"))


def spans(indexes):
    result = []
    for i in indexes:
        if result and result[-1][1] == i:
            result[-1][1] += 1
        else:
            result.append([i, i + 1])
    return result


def prove_edit(original, a, edited, b, start, end, *, take=None, in_frame=0):
    exact_range(a, start, end)
    ensure_match(a, b)
    ensure(a["count"] == b["count"], "Frame count changed")
    src = frame_hashes(original, a)
    dst = frame_hashes(edited, b)
    dif = [i for i, (left, right) in enumerate(zip(src, dst)) if left != right]
    outside = [i for i in dif if i < start or i >= end]
    before = sound_check(original, a)
    after = sound_check(edited, b)
    sound_same = _same_pcm(before, after)
    matched = None
    if take is not None:
        path, meta = take
        ensure_match(a, meta)
        exact_range(meta, in_frame, in_frame + end - start)
        frames = frame_hashes(path, meta)
        matched = frames[in_frame:in_frame + end - start] == dst[start:end]
    issues = []
    if outside:
        issues.append("protected_frames_changed")
    if matched is False:
        issues.append("candidate_mismatch")
    if not any(start <= f < end for f in dif):
        issues.append("no_visible_edit")
    if not sound_same:
        issues.append("audio_changed")
    return {"schema": "vs/proof-1", "scope": [start, end], "frames": len(src),
            "changed_ranges": spans(dif), "protected_total": len(src) - (end - start),
            "protected_equal": len(src) - (end - start) - len(outside),
            "outside_edits": spans(outside), "target_matches_candidate": matched,
            "before_frame_list": digest(src), "after_frame_list": digest(dst),
            "source_audio": before, "result_audio": after, "same_audio": sound_same,
            "issues": issues, "technical": "reject" if issues else "pass"}


def _filters(n, a, b, c, rate):
    # Only sanitized integers/fractions enter the filter graph. No user expression is evaluated.
    before, after = a > 0, b < n
    pieces = []
    edits = []
    if before and after:
        edits.append("[0:v:0]split=2[prefix][suffix]")

    def trim(which, start, stop):
        label = f"[seg{len(pieces)}]"
        edits.append(f"{which}trim=start_frame={start}:end_frame={stop},setpts=PTS-STARTPTS{label}")
        pieces.append(label)

    if before:
        trim("[prefix]" if after else "[0:v:0]", 0, a)
    trim("[1:v:0]", c, c + b - a)
    if after:
        trim("[suffix]" if before else "[0:v:0]", b, n)
    concat = f"concat=n={len(pieces)}:v=1:a=0," if len(pieces) > 1 else ""
    edits.append("".join(pieces) + concat +
                 f"settb={rate.denominator}/{rate.numerator},setpts=N[outv]")
    return ";".join(edits)


def _color_args(src):
    result = []
    for key, opt in (("color_range", "-color_range"), ("color_space", "-colorspace"),
                     ("color_transfer", "-color_trc"), ("color_primaries", "-color_primaries")):
        value = src["color"][key]
        if value and value not in ("unknown", "unspecified", "reserved"):
            ensure(re.fullmatch("[a-zA-Z0-9_-]{1,32}", value), "Unexpected video color tag")
            result.extend((opt, value))
    return result


def playback(source, out, meta):
    """Viewing proxy. It is deliberately excluded from the lossless proof."""
    ensure_edit_source(meta)
    args = ["-map", "0:v:0", "-map", "0:a:0?", "-map_metadata", "-1", "-map_chapters", "-1",
            "-c:v", "libx264", "-threads", "3", "-pix_fmt", "yuv420p", "-crf", "16",
            "-preset", "fast", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]
    ffmpeg([source], [*args, *audio_options(source, meta), *_color_args(meta), out])
    copy = inspect_media(out)
    ensure(all(copy[k] == meta[k] for k in ("width", "height", "fps", "count"))
           and len(copy["audio"]) == len(meta["audio"]), "Viewing copy changed the timeline")
    return {"file": out.name, "sha256": copy["asset"], "kind": "lossy-playback"}


def decision_form(identity):
    return {"schema": "vs/decision-1", "comparison": identity, "quality": "pending",
            "use": "undecided", "reason": "", "checklist": {}}


def _check_assembly(evidence):
    group = verify(evidence["assembly"], "vs/assembly-proof-1")
    a, b = evidence["original"], evidence["candidate"]
    ensure(evidence["purpose"] == "remake" and evidence["technical"] == "pass"
           and evidence["proof"] is None and evidence["scope"] is None
           and group["source"] == a["asset"] and group["master"] == b["asset"]
           and asset_id(group["context"]) == evidence["context"] and a["count"] == b["count"]
           and group["same_audio"] is True and _same_pcm(group["source_audio"], group["result_audio"]),
           "Assembly evidence belongs to a different review")
    ensure_match(a, b)
    asset_id(group["frame_list"])
    cursor = replaced = 0
    for row in group["timeline"]:
        left, right = exact_range(a, *row["range"])
        n = right - left
        changed = whole(row["changed"])
        start = whole(row["in"])
        take = asset_id(row["take"])
        asset_id(row["frame_list"])
        ensure(row["shot"] == shot_id(a["asset"],left,right) and left == cursor
               and whole(row["expected_frames"]) == n and row["matched"] is True,
               "Recheck the shot sequence and the frame evidence")
        if row["action"] == "keep":
            ensure(take == a["asset"] and start == left and changed == 0, "An original span changed")
        else:
            ensure(row["action"] == "replace" and 0 < changed <= n, "Replacement mismatch")
            replaced += 1
        cursor = right
    ensure(replaced >= 2 and cursor == a["count"], "Incomplete assembly")


def _assembly_samples(assembly):
    # Include both sides of each illustrated boundary. The full list stays in the proof.
    swapped = [r for r in assembly["timeline"] if r["action"] == "replace"]
    if len(swapped) > 8:
        swapped = [swapped[i*(len(swapped)-1)//7] for i in range(8)]
    n = assembly["timeline"][-1]["range"][1]
    points = {0, n-1}
    for row in swapped:
        a,b = row["range"]
        points.update(samples(a,b))
        points.update(i for i in (a-1,b) if 0 <= i < n)
    return sorted(points)


def check_decision(decision, evidence):
    from .core import fields
    verify(evidence, "vs/compare-1")
    review_files = evidence.get("review_files", {})
    ensure(isinstance(review_files, dict) and set(review_files).issubset(
        {"before.mp4", "after.mp4", "motion.mp4", "master.mkv"}), "Unexpected review filename")
    for identity in review_files.values():
        asset_id(identity)
    if "master.mkv" in review_files:
        ensure(review_files["master.mkv"] == evidence["candidate"]["asset"], "Master identity mismatch")
    if evidence.get("captions") is not None:
        info = fields(evidence["captions"], ("asset", "local"), label="caption binding")
        asset_id(info["asset"])
        ensure(isinstance(info["local"], bool), "Check subtitle location")
    ensure(evidence["purpose"] in CHECKLISTS and evidence["checklist"] == CHECKLISTS[evidence["purpose"]],
           "The checklist does not match this review")
    proof = evidence["proof"]
    if evidence.get("context") is not None:
        asset_id(evidence["context"])
    if evidence.get("assembly") is not None:
        _check_assembly(evidence)
    elif proof is None:
        ensure(evidence["technical"] == "manual-only" and evidence["scope"] is None,
               "Technical proof is missing")
    else:
        ensure(proof["schema"] == "vs/proof-1" and proof["scope"] == evidence["scope"]
               and evidence["technical"] == proof["technical"] == ("reject" if proof["issues"] else "pass"),
               "The technical result does not agree with its evidence")
        if evidence["technical"] == "pass":
            x, y = exact_range(evidence["original"], *proof["scope"])
            ensure(proof["frames"] == evidence["original"]["count"] == evidence["candidate"]["count"]
                   and proof["protected_equal"] == proof["protected_total"] == proof["frames"] - (y - x)
                   and not proof["outside_edits"] and proof["target_matches_candidate"] is not False
                   and proof["same_audio"] is True and _same_pcm(proof["source_audio"], proof["result_audio"])
                   and proof["changed_ranges"] and all(x <= i < j <= y for i, j in proof["changed_ranges"]),
                   "The evidence does not support a passing result")
    fields(decision, ("schema", "comparison", "quality", "use", "reason", "checklist"),
           label="decision")
    ensure(decision["schema"] == "vs/decision-1" and decision["comparison"] == evidence["digest"],
           "Decision refers to a different comparison")
    ensure(decision["quality"] in ("pending", "usable", "reject") and
           decision["use"] in ("undecided", "selected", "discarded"), "Unknown review state")
    chosen = decision["use"] == "selected"
    if chosen:
        ensure(decision["quality"] == "usable" and evidence["technical"] != "reject",
               "Only a technically eligible, human-approved clip can be selected")
    checks = decision["checklist"]
    ensure(isinstance(checks, dict) and set(checks).issubset(set(evidence["checklist"])) and
           all(x in ("pass", "fail", "pending") for x in checks.values()), "Invalid checklist")
    if decision["quality"] == "usable":
        ensure(evidence["technical"] != "reject", "Fix the technical failure before approving")
        ensure(all(checks.get(k) == "pass" for k in evidence["checklist"]), "Complete the review first")
    sentence(decision["reason"], "decision reason", blank=decision["use"] == "undecided"
             and decision["quality"] == "pending")
    return decision


CHECKLISTS = {
    "product": ["quantity", "outline", "color", "lettering", "crop"],
    "retake": ["entry", "exit", "continuity", "dialogue", "subtitles"],
    "hook": ["promise", "body", "audio", "cta"],
    "remake": ["rhythm", "identity", "transitions", "sound"],
    "generic": ["appearance", "timing", "sound"],
}


def record_review(review, decision, out, *, original=None, candidate=None, captions=None):
    """Bind a human decision to the exact comparison. Report which files were rechecked."""
    primary = local_file(review)
    record = verify(read_doc(primary), "vs/compare-1")
    choice = check_decision(read_doc(decision), record)
    ensure((original is None) == (candidate is None), "Supply both original and candidate or neither")
    paired = original is not None
    if paired:
        for side, p in (("original", original), ("candidate", candidate)):
            ensure(file_id(local_file(p)) == record[side]["asset"],
                   "The supplied files differ from the reviewed pair. Use the master rather than a viewing copy")
    root = primary.parent
    names = ("original", "candidate")
    info = record.get("captions")
    files = record.get("review_files", {})
    expected_files = [*names, *files]
    if info and info["local"]:
        expected_files.append("source.srt")
    present = any((root / name).exists() or (root / name).is_symlink() for name in expected_files)
    checked_caption = False
    if captions is not None:
        ensure(info and file_id(local_file(captions)) == info["asset"],
               "The supplied subtitle file differs from the reviewed subtitles")
        checked_caption = True
    n = 0
    if present:
        if info and info["local"]:
            ensure(file_id(contained(root, "source.srt")) == info["asset"], "The reviewed subtitles changed")
            checked_caption = True
        ensure(not info or checked_caption, "Supply the shared SRT with --captions for this review")
        for name, expected in files.items():
            ensure(file_id(contained(root, name)) == expected, "The master or a viewing copy changed")
        ensure(len(record["frame_sets"]) == len(names), "Incomplete frame evidence")
        for side, expected in zip(names, record["frame_sets"]):
            data = verify(read_doc(contained(root, side + "/frames.json")), "vs/frames-1")
            ensure(data["digest"] == expected and data["source"] == record[side]["asset"]
                   and [f["frame"] for f in data["items"]] == record[side + "_frames"],
                   "Frame evidence belongs to another revision")
            for item in data["items"]:
                expected_path = f"frame-{whole(item['frame']):07d}.png"
                ensure(item["path"] == expected_path and
                       file_id(contained(root, side + "/" + expected_path)) == item["asset"],
                       "An evidence picture changed")
                n += 1
    receipt = seal({"schema":"vs/review-receipt-1", "comparison":record["digest"],
                    "decision":digest(choice), "picture_files_verified":n,
                    "captions_verified":checked_caption,
                    "playback_files_verified":sum(k.endswith(".mp4") for k in files) if present else 0,
                    "local_master_verified":present and "master.mkv" in files,
                    "supplied_media_pair_verified":paired, "record_only":not (paired or n),
                    "technical":record["technical"], "quality":choice["quality"], "use":choice["use"],
                    "reason":choice["reason"], "publication_authorized":False})
    write_doc(out / "reviewed.json", choice)
    write_doc(out / "receipt.json", receipt)
    return receipt


def compare(a_path, b_path, out, *, a=None, b=None, purpose="generic", start=None, end=None,
            proof=None, players=None, decision=None, language="en", additional=None, caption_info=None,
            assembly=None, context=None):
    """Extract review evidence. Human quality and adoption are independent of technical checks."""
    from .compare_page import comparison_page
    ensure(purpose in CHECKLISTS, "Unknown comparison purpose")
    a = a or inspect_media(a_path)
    b = b or inspect_media(b_path)
    ensure(a["kind"] != "audio" and b["kind"] != "audio", "Compare two visual sources")
    if purpose in ("retake", "hook"):
        x, y = exact_range(a, start, end)
        ensure(y < a["count"] and (x == 0 if purpose == "hook" else x > 0),
               "A hook starts at zero. A retake has neighbors on both sides")
    if assembly is not None:
        ensure(start is None and end is None and proof is None, "An assembly needs a whole timeline")
        first = second = _assembly_samples(assembly)
    elif start is not None or end is not None:
        exact_range(a, start, end)
        ensure(b["kind"] == "video" and a["count"] == b["count"], "Timelines do not match")
        proof = proof or prove_edit(a_path, a, b_path, b, start, end)
        points = set(samples(start, end))
        points.update(i for i in (start - 1, end, a["count"] - 1) if 0 <= i < a["count"])
        first, second = sorted(points), sorted(points)
    else:
        first, second = samples(0, a["count"]), samples(0, b["count"])
    images = []
    for media, path, positions, label in ((a, a_path, first, "original"),
                                          (b, b_path, second, "candidate")):
        record = extract_frames(path, media, positions, out / label, width=520)
        images.append(record["digest"])
    files = {p["file"]:p["sha256"] for p in players or []}
    if Path(b_path).resolve() == (Path(out) / "master.mkv").resolve():
        files["master.mkv"] = b["asset"]
    for name, identity in files.items():
        ensure(file_id(contained(out, name)) == identity, "A review file changed")
    if caption_info and caption_info["local"]:
        ensure(file_id(contained(out, "source.srt")) == caption_info["asset"], "The subtitle file changed")
    rec = seal({"schema": "vs/compare-1", "purpose": purpose,
                "review_files": files, "captions": caption_info,
                "original": summary(a), "candidate": summary(b),
                "original_frames": first, "candidate_frames": second, "frame_sets": images,
                "scope": [start, end] if start is not None else None,
                "technical": proof["technical"] if proof else "pass" if assembly else "manual-only",
                "proof": proof, "assembly": assembly, "context": context,
                "checklist": CHECKLISTS[purpose], "notes": additional or {}})
    choice = check_decision(decision or decision_form(rec["digest"]), rec)
    write_doc(out / "comparison.json", rec)
    write_doc(out / "decision.json", choice)
    comparison_page(out, rec, choice, players or [], language)
    return rec


def preview(path, take_path, plan, out, *, language="en", table=None, additional=None, references=None,
            caption_info=None, context=None):
    """Build an exact master, verify it, then make two identically encoded playback copies."""
    check_plan(plan)
    ensure(plan["action"] == "replace", "This preview needs an existing, approved replacement")
    src, take = inspect_media(path), inspect_media(take_path)
    check_binding(plan, src, table, references=references)
    ensure(summary(take) == plan["candidate"]["media"], "An input changed. Review a fresh plan")
    ensure_match(src, take)
    a, b, c = plan["start"], plan["end"], plan["candidate"]["start"]
    graph = _filters(src["count"], a, b, c, ratio(src["fps"]))
    master = out / "master.mkv"
    ffmpeg([path, take_path], ["-filter_complex", graph, "-map", "[outv]", "-map", "0:a:0?",
                               "-map_metadata", "-1", "-map_chapters", "-1", "-c:v", "ffv1",
                               "-pix_fmt", src["pixel_format"], "-level", "3", "-threads", "2",
                               "-r", src["fps"], "-fps_mode", "cfr", "-c:a", "pcm_s32le", "-fflags", "+bitexact",
                               *audio_options(path, src), *_color_args(src), master])
    result = inspect_media(master)
    evidence = prove_edit(path, src, master, result, a, b, take=(take_path, take), in_frame=c)
    ensure(evidence["technical"] == "pass", "Lossless proof failed. " + ", ".join(evidence["issues"]))
    players = [playback(path, out / "before.mp4", src), playback(master, out / "after.mp4", result)]
    notes = dict(additional or {})
    notes["change"] = plan["change"]
    notes["locks"] = " · ".join(plan["locks"])
    for ref in plan["references"]:
        use, exclude = " · ".join(ref["use"]), " · ".join(ref["exclude"])
        notes["ref-" + ref["id"]] = {
            "en": f"{ref['id']} · Use {use}. Exclude {exclude}.",
            "zh": f"{ref['id']} · 只参考{use}。排除{exclude}。"}
    rec = compare(path, master, out, a=src, b=result, purpose=plan["purpose"], start=a, end=b,
                  proof=evidence, players=players, language=language, additional=notes,
                  caption_info=caption_info, context=context or plan["digest"])
    ensure(file_id(take_path) == take["asset"], "Replacement changed during editing")
    if references:
        check_binding(plan, src, table, references=references)
    write_doc(out / "plan.json", plan)
    record = seal({"schema": "vs/preview-1", "plan": plan["digest"], "comparison": rec["digest"],
                   "master": result["asset"], "playback": players, "visual_review": "pending"})
    write_doc(out / "preview.json", record)
    return record
