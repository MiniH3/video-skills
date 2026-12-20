"""Batch opening comparisons with explicit deliverables and a separate reference control."""
from __future__ import annotations

from .core import (contained, digest, ensure, fields, file_id, ident, local_file, ratio,
                   read_doc, seal, sentence, whole, write_doc, write_text)
from .edit import (_color_args, _same_pcm, audio_options, frame_hashes, playback,
                   sound_check, preview)
from .hook_page import hook_page
from .media import extract_frames, ffmpeg, inspect_media
from .plan import build_plan, ensure_match, resolve_range
from .scenes import copy_srt
from .shots import table_csv


def _output(base, file, meta, kind, label):
    return {"kind": kind, "id": label, "file": file.relative_to(base).as_posix(),
            "asset": meta["asset"], "frames": meta["count"], "fps": meta["fps"],
            "width": meta["width"], "height": meta["height"],
            "audio": bool(meta["audio"])}


def _lossless(path, m, dest, *, interval=None):
    """A silent, frame-exact opener or the complete approved control with original sound."""
    if interval is None:
        args = ["-map", "0:a:0?", "-c:a", "pcm_s32le", *audio_options(path, m)]
    else:
        start, end = interval
        args = ["-an", "-vf", f"trim=start_frame={start}:end_frame={end},setpts=PTS-STARTPTS"]
    ffmpeg([path], ["-map", "0:v:0", *args, "-map_metadata", "-1", "-map_chapters", "-1",
                    "-c:v", "ffv1", "-level", "3", "-pix_fmt", m["pixel_format"],
                    "-threads", "2", "-r", m["fps"], "-fps_mode", "cfr",
                    "-fflags", "+bitexact", *_color_args(m), dest])
    got = inspect_media(dest)
    ensure_match(m, got)
    if interval is not None:
        ensure(not got["audio"], "The standalone opener must have no audio")
    else:
        ensure(_same_pcm(sound_check(path, m), sound_check(dest, got)), "The control audio changed")
    return got


def _configure(spec, original, opts):
    rows = fields(read_doc(spec), ("schema", "delivery", "include_original", "items"), label="openings")
    ensure(rows["schema"] == "vs/hooks-1" and rows["delivery"] in ("openings", "edits", "both"),
           "Choose silent openings, full edits, or both")
    include = rows["include_original"]
    ensure(type(include) is bool and not (rows["delivery"] == "openings" and include),
           "Counting the original requires a full-edit delivery")
    ensure(isinstance(rows["items"], list) and rows["items"], "List one or more alternative openings")
    used = {"original"}
    candidates = []
    for item in rows["items"]:
        fields(item, ("id", "file", "rights", "change"), ("in",), "opening")
        label = ident(item["id"])
        ensure(label.lower() not in used, "Give each variant its own ID. The original ID is reserved")
        used.add(label.lower())
        path = contained(spec.parent, item["file"])
        media = inspect_media(path)
        plan = build_plan(original, **opts, purpose="hook", action="replace",
                          candidate=media, candidate_in=item.get("in"), candidate_rights=item["rights"],
                          change=sentence(item["change"], "visual change", 600))
        candidates.append((label, path, media, plan))
    return rows, candidates


def series(source, out, variants, *, start=None, end=None, table=None, shot=None, rights=None,
           locks=None, change="", language="en", cta_start=None, captions=None):
    master = inspect_media(source)
    question = sentence(change, "common creative question", 1200)
    manifest = local_file(variants)
    original_spec = file_id(manifest)
    if table is None and start is None:
        start = 0
    a, b = resolve_range(master, start, end, table, shot)
    ensure(a == 0 and b < master["count"], "Leave a protected body after the opening")
    if cta_start is not None:
        ensure(b <= whole(cta_start, "CTA frame") < master["count"], "Keep the CTA inside the body")
    bindings = dict(start=start, end=end, table=table, shot=shot, rights=rights, locks=locks)
    doc, items = _configure(manifest, master, bindings)
    full = doc["delivery"] != "openings"
    parts = doc["delivery"] != "edits"
    include = doc["include_original"]
    ensure(full or captions is None, "Preserve a full-length caption file with full edits only")
    sidecar = copy_srt(captions, out, ratio(master["duration"])) if captions is not None else None
    common_notes = {"brief": question}
    if sidecar:
        common_notes["captions"] = {"en":"Check the unchanged captions in the parent folder against this opening.",
                                    "zh":"请回上层目录对照原字幕，复查新开头的文意。"}
    if cta_start is not None:
        common_notes["cta"] = {"en":f"Keep the call to action starting at F{cta_start}.",
                               "zh":f"保留第 {cta_start} 帧起的行动提示。"}

    # Validate every requested interval and reject repeats even in a different container.
    original_frames = frame_hashes(source, master)
    seen = {digest(original_frames[:b])}
    prepared = []
    for label, path, meta, plan in items:
        t = plan["candidate"]
        frames = frame_hashes(path, meta)[t["start"]:t["end"]]
        fingerprint = digest(frames)
        ensure(len(frames) == b and fingerprint not in seen, "Duplicate opening pictures. Count each open once")
        seen.add(fingerprint)
        prepared.append((label, path, meta, plan, fingerprint))

    files, versions = [], []
    control = None
    if full:
        d = out / "control"
        d.mkdir()
        view = playback(source, d / "original.mp4", master)
        extract_frames(source, master, [0], d / "poster", width=432)
        control = {"view": "control/original.mp4", "poster": "control/poster/frame-0000000.png",
                   "view_asset": view["sha256"], "delivered": include}
        if include:
            target = d / "master.mkv"
            checked = _lossless(source, master, target)
            ensure(frame_hashes(target, checked) == original_frames, "The control frames changed")
            files.append(_output(out, target, checked, "control", "original"))
    for i, (label, path, m, plan, fingerprint) in enumerate(prepared, 1):
        folder = out / f"v{i:02d}"
        folder.mkdir()
        t = plan["candidate"]
        item = {"id":label, "change":plan["change"], "opening_frame_list":fingerprint, "plan":plan["digest"],
                "candidate":m["asset"], "candidate_interval":[t["start"], t["end"]],
                "rights":t["rights"], "visual_review":"pending"}
        if parts:
            opening = folder / "opening.mkv"
            actual = _lossless(path, m, opening, interval=(t["start"], t["end"]))
            ensure(actual["count"] == b and digest(frame_hashes(opening, actual)) == fingerprint,
                   "The exported opening changed")
            files.append(_output(out, opening, actual, "silent-opening", label))
            write_doc(folder / "opening-plan.json", plan)
            item["opening"] = files[-1]["file"]
            if not full:
                playback(opening, folder/"silent.mp4", actual)
                extract_frames(opening, actual, [0], folder/"poster", width=432)
                item.update(view=folder.name+"/silent.mp4", poster=folder.name+"/poster/frame-0000000.png")
        if full:
            result = preview(source, path, plan, folder, table=table, language=language, additional=common_notes,
                             caption_info={"asset":sidecar["asset"],"local":False} if sidecar else None)
            technical = read_doc(folder / "comparison.json")["proof"]
            ensure(technical["protected_equal"] == master["count"]-b and technical["same_audio"] and
                   technical["target_matches_candidate"], "Check the protected body and soundtrack")
            target = folder / "master.mkv"
            output = inspect_media(target)
            ensure(output["asset"] == result["master"], "The verified master changed")
            files.append(_output(out, target, output, "edit", label))
            item.update(review=folder.name+"/index.html", edit=files[-1]["file"],
                        view=folder.name+"/after.mp4", poster=folder.name+"/candidate/frame-0000000.png",
                        comparison=result["comparison"], protected_equal=technical["protected_equal"],
                        same_audio=technical["same_audio"])
        versions.append(item)
    ensure(file_id(manifest)==original_spec and file_id(source)==master["asset"], "A batch input changed")
    ensure(all(file_id(p)==m["asset"] for _,p,m,_,_ in prepared), "An opening changed during assembly")
    if sidecar:
        ensure(file_id(captions) == sidecar["asset"], "The caption file changed")
    count = len(versions)
    totals = {"new_openings":count, "standalone_silent_openings":count if parts else 0,
              "new_full_edits":count if full else 0, "included_control":int(include),
              "full_videos":(count if full else 0)+int(include), "video_files":len(files),
              "unchanged_caption_files":int(sidecar is not None), "service_jobs":0}
    rec = seal({"schema":"vs/hook-series-1", "question":question, "delivery":doc["delivery"],
                "inputs":original_spec, "source":master["asset"], "rights":items[0][3]["rights"],
                "fps":master["fps"], "audio":bool(master["audio"]), "opening":[0,b], "protected":[b,master["count"]],
                "cta_start":cta_start, "locks":items[0][3]["locks"], "source_captions":sidecar,
                "counts":totals, "control":control, "versions":versions, "delivery_files":files})
    write_doc(out / "series.json", rec)
    write_text(out / "delivery.csv", table_csv(files, list(files[0])))
    hook_page(out, rec, language)
    return rec
