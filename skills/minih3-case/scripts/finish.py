"""Local delivery. All media comes from a downloaded receipt or from the user's local original."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
from vkit.core import file_id, local_file, package, write_doc, read_doc, ensure, seal, verify
from vkit.edit import preview, _color_args
from vkit.media import inspect_media, ffmpeg, extract_frames
from vkit.plan import build_plan, ensure_edit_source, ensure_match


def _edit(plan, original, take, dest, zh):
    src = ensure_edit_source(inspect_media(original))
    spec = plan["local"]
    ensure(src["asset"] == spec["asset"], "Original changed. Preserve the download and restore the quoted source.")
    fps, w, h = src["fps"], src["width"], src["height"]
    # Match the insert to the cut. Contain instead of cropping or stretching the product.
    fit = (f"fps={fps},scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2,"
           f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,format={src['pixel_format']}")
    piece = dest/"insert.mkv"
    ffmpeg([take], ["-an","-vf",fit,"-map_metadata","-1","-c:v","ffv1","-threads","2",
                    "-pix_fmt",src["pixel_format"],*_color_args(src),piece])
    part = inspect_media(piece)
    ensure_match(src,part)
    start, end = spec["start"],spec["end"]
    ensure(part["count"] >= end-start, "Keep the shorter take for manual review. Do not stretch or resubmit.")
    at = 0 if plan["mode"] == "hook" else part["count"] - (end-start)
    p = build_plan(src, action="replace", rights=spec["rights"], start=start, end=end,
                   purpose=plan["mode"], locks=["original audio", "every frame outside the selected interval"],
                   change="Replace the selected frames only", candidate=part,
                   candidate_rights="licensed-for-edit", candidate_in=at)
    preview(original, piece, p, dest, language="zh" if zh else "en")
    proof = read_doc(dest/"comparison.json")["proof"]
    return {"delivery":"review/after.mp4","master":"review/master.mkv","page":"review/index.html",
            "changed_interval":[start,end],"insert_first_frame":at,
            "protected_equal":proof["protected_equal"],"audio_verified":proof["same_audio"]}


def _combine(plan, inputs, dest):
    # Compose a viewing copy. A split screen cannot represent two competing soundtracks.
    paired = plan["mode"] == "pair"
    shape = plan["orientation"]
    width,height = {"portrait":(540,960), "landscape":(960,540), "1:1":(720,720)}[shape]
    lengths = []
    for f in inputs:
        m = inspect_media(f)
        ensure(m["kind"]=="video" and m["duration"], "Missing video or duration")
        lengths.append(int(Fraction(m["duration"])*24))
    if paired:
        ranges = [(0,min(lengths))]*2
        combine = "hstack" if shape == "portrait" else "vstack"
    else:
        # Re-find the action by eye. Leave handles rather than inventing missing frames.
        ensure(min(lengths)>=156, "A take needs manual trimming. Both originals have been kept.")
        ranges = [(min(lengths[0]-156,12),156),(min(lengths[1]-84,66),84)]
        combine = "concat=n=2:v=1:a=0"
    pieces = []
    for i,(at,n) in enumerate(ranges):
        pieces.append(f"[{i}:v:0]fps=24,trim=start_frame={at}:end_frame={at+n},setpts=PTS-STARTPTS,"
                      f"scale={width}:{height}:force_original_aspect_ratio=decrease:force_divisible_by=2,"
                      f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[v{i}]")
    graph = ";".join(pieces+[f"[v0][v1]{combine}[out]"])
    path = dest/("pair.mp4" if paired else "teaser.mp4")
    ffmpeg(inputs, ["-filter_complex",graph,"-map","[out]","-an","-map_metadata","-1","-c:v","libx264",
                   "-threads","3","-crf","17","-movflags","+faststart",path])
    check = inspect_media(path)
    ensure(check["count"] == (ranges[0][1] if paired else 240) and not check["audio"],
           "Review the originals. Local edit length changed.")
    return {"delivery":"review/"+path.name, "viewing_copy":"muted","frames":check["count"],
            "fps":24,"input_ranges":[[a,a+n] for a,n in ranges]}


def render(plan, folder, zh=False):
    files = [folder / f"take-{i+1}.mp4" for i in range(len(plan["shots"]))]
    identities = [file_id(local_file(p)) for p in files]
    out = folder / "review"
    ensure(not out.is_symlink(), "Keep review files private.")
    if out.exists():
        report = verify(read_doc(out/"delivery.json"), "minih3/delivery-1")
        ensure(report["plan"]==plan["digest"] and report["takes"]==identities, "Check saved delivery.")
        for key, value in report["checksums"].items():
            item = Path(key)
            ensure(not item.is_absolute() and ".." not in item.parts and
                   file_id(local_file(folder/item)) == value, "Preserve originals. Review file changed.")
        return report["result"]
    with package(out) as dest:
        if plan["mode"] in ("retake","hook"):
            r = _edit(plan,local_file(plan["local"]["path"]),files[0],dest,zh)
        elif plan["mode"] in ("pair","join"):
            r = _combine(plan,files,dest)
        else:
            r = {"delivery": files[0].name}
        for i,f in enumerate(files):
            m = inspect_media(f)
            n = m["count"]
            points = sorted({0,n//4,n//2,n*3//4,n-1})
            extract_frames(f,m,points,dest/f"take-{i+1}",width=480)
        r.update(visual_review="pending",review_frames="review/take-*/frames.json")
        checksums = {str(Path("review")/f.relative_to(dest)):file_id(f)
                     for f in dest.rglob("*") if f.is_file() and f.name != "decision.json"}
        ensure(identities == [file_id(local_file(p)) for p in files], "A source changed.")
        write_doc(dest/"delivery.json",seal(dict(schema="minih3/delivery-1",plan=plan["digest"],
                                                result=r,checksums=checksums,takes=identities)))
    return r
