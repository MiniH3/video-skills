"""Command-line entry points for the independent skills and five local tools and four MiniH3 commands."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

from . import __version__
from .core import Problem, dumps, ensure, package, read_doc, write_doc

TOOLS = {
    "inspect": "Read display dimensions, timing and track metadata",
    "frames": "Extract exact frames by zero-based index or local time",
    "plan-shot": "Bind one frame range, change, protected details and optional assets",
    "quote": "Check the current public Plus price for one photo, without uploading it",
    "submit": "Upload the approved photo and send ONE paid MiniH3 request",
    "status": "Look up the existing request and billed amount, without submitting",
    "fetch": "Download that completed video without a new generation",
    "compare": "Review two sources or check a saved human decision",
    "preview": "Assemble and verify one planned replacement",
}
SKILLS = {
    "video-breakdown": "Review shots, edit cuts and export a timeline",
    "video-remake": "Map one authorized rhythm to new footage",
    "video-adaptation": "Trace a timed rewrite back to the original material",
    "video-storyboard": "Build separate shot panels and a timed paper animatic",
    "product-shot": "Make a conservative product move or review an existing take",
    "shot-retake": "Replace an interior shot and check both joins",
    "ad-hook-swap": "Replace an opening, protecting the body and original audio",
}
RIGHTS = ("unknown", "reference-only", "owned", "licensed-for-edit")


def _numbers(s):
    if s == "none":
        return []
    parts = [w.strip() for w in s.split(",")]
    if not all(re.fullmatch("[0-9]{1,12}", w) for w in parts):
        raise argparse.ArgumentTypeError("Use comma-separated frame numbers")
    return [int(x) for x in parts]


def _one(parser, key):
    if key in ("quote", "submit", "status", "fetch"):
        from h3_job import arguments
        return arguments(parser, key)
    add = parser.add_argument
    add("--out", type=Path, required=True, metavar="NEW_DIR", help="Write a new local directory")
    if key in SKILLS or key in ("preview", "compare", "frames"):
        add("--language", choices=("en", "zh"), help="Initial review language")
    if key in ("video-adaptation", "video-storyboard"):
        add("--read-through", type=Path, help="Compare a saved timed read or PCM WAV list with planned turns")
    if key in ("inspect", "frames", "plan-shot", "preview", "video-breakdown", "video-adaptation",
               "video-storyboard", "product-shot", "shot-retake", "ad-hook-swap"):
        add("source", type=Path)
    if key in ("video-breakdown", "video-remake", "video-adaptation", "product-shot",
               "shot-retake", "ad-hook-swap", "plan-shot"):
        add("--rights", choices=RIGHTS, help="Use only the rights you can verify")
    if key in ("plan-shot", "preview", "shot-retake", "ad-hook-swap","frames"):
        add("--sheet", type=Path, help="Current shots.json used by this plan")
    if key in ("plan-shot", "shot-retake", "ad-hook-swap", "compare"):
        add("--start", type=int, help="First frame in the edit")
        add("--end", type=int, help="First protected frame after the edit")
    if key in ("plan-shot", "shot-retake", "ad-hook-swap"):
        add("--shot", help="Use a stable shot ID with --sheet instead of frame positions")
        add("--candidate", type=Path, help="Existing local replacement")
        add("--candidate-rights", choices=RIGHTS)
        add("--candidate-in", type=int, help="Explicit first frame in a longer replacement")
        add("--change", required=True, help="Describe one proposed change")
    if key in ("plan-shot", "shot-retake", "ad-hook-swap", "product-shot"):
        add("--lock", dest="locks", action="append", required=True, help="Repeat for each protected detail")
    if key in ("shot-retake", "ad-hook-swap"):
        add("--captions", type=Path, help="Preserve and check a separate SRT")
    if key in ("plan-shot", "preview", "shot-retake", "ad-hook-swap"):
        add("--references", type=Path, help="Local reference bindings, if any")
    if key == "preview":
        add("--plan", type=Path, required=True)
    if key in ("video-adaptation", "video-remake"):
        add("--brief", type=Path, help="Edited brief.json from the planning pass")
    if key in ("video-breakdown", "video-remake"):
        add("--confirm-cuts", action="store_true", help="Only after a human has checked these positions")
    if key == "frames":
        add("--indices", type=_numbers, help="E.g. 0,12,24")
        add("--seconds", help="E.g. 0,0.5,23/24. Time starts at the first displayed frame")
        add("--width", type=int, help="Limit image width without enlarging")
        add("--neighbors", type=int, help="Review 1–12 nearby frames per side within a confirmed shot")
        add("--study", type=Path, help="Study to verify, alongside --choices and --sheet")
        add("--choices", type=Path, help="Selected frames downloaded from a neighbor study")
    elif key == "plan-shot":
        add("--action", choices=("keep", "replace", "reshoot", "generate", "missing"), required=True)
        add("--purpose", choices=("generic", "remake", "retake", "hook"), default="generic")
    elif key == "compare":
        add("original", type=Path, nargs="?")
        add("candidate", type=Path, nargs="?")
        add("--purpose", choices=("generic", "product", "retake", "hook", "remake"), default="generic")
        add("--review", type=Path, help="Verify an existing comparison.json with a human decision")
        add("--captions", type=Path, help="Verify a shared SRT in an existing review")
        add("--decision", type=Path)
    elif key == "preview":
        add("candidate", type=Path)
    elif key == "video-breakdown":
        add("--method", choices=("review", "cross-check", "ffmpeg", "content", "adaptive", "manual"), default="review")
        add("--cuts", type=_numbers, help="Manual interior frame positions, or none for a single shot")
        add("--minimum", type=int, help="PySceneDetect minimum length in frames")
        add("--description", help="Optional human-authored summary")
        add("--previous", type=Path, help="Previous shots.json for this very file")
        add("--edits", type=Path, help="Revised edits.json from the review sheet")
        add("--timeline", type=Path, help="VIDEO.md directory with a single timeline or numbered parts")
        add("--otio", action="store_true", help="Also write an OpenTimelineIO cut track for CFR")
    elif key == "video-remake":
        which = parser.add_mutually_exclusive_group(required=True)
        which.add_argument("--sheet", type=Path)
        which.add_argument("--rhythm", type=Path)
        which.add_argument("--reelbench", type=Path, help="Import only the timings of ReelBench shots.json")
        which.add_argument("--cuts", type=_numbers)
        add("--target-fps", help="Explicit target rate for a timing import, such as 24 or 30000/1001")
        add("--source", type=Path)
        make = parser.add_mutually_exclusive_group()
        make.add_argument("--assemble", action="store_true", help="Assemble existing takes with the original audio")
        make.add_argument("--new-cut", action="store_true", help="Use new takes only. Silent unless given a new WAV")
        add("--landmarks",type=Path,help="Check timing labels against the current take trims")
        add("--mark-actions",action="store_true",help="Write stills of all take frames for local labelling")
        add("--soundtrack",type=Path,help="Separate full-duration PCM WAV for --new-cut")
        add("--soundtrack-rights",choices=RIGHTS,help="Editing rights to the separate WAV")
    elif key == "video-storyboard":
        layout = parser.add_mutually_exclusive_group()
        layout.add_argument("--coverage", type=Path, help="Edited panel instructions")
        layout.add_argument("--shot-list", type=Path, help="Project a planned shot list onto this scene")
        layout.add_argument("--selection", type=Path, help="Verify one reviewed picture choice against board.json")
        add("--list-rights", choices=RIGHTS, help="Permission to adapt the incoming layout")
        add("--anchor-origin", choices=("top-left", "bottom-left"), help="Input screen coordinate origin")
    elif key == "product-shot":
        add("--width", type=int)
        add("--height", type=int)
        add("--frames", type=int)
        add("--fps")
        add("--zoom")
        add("--protect", type=_numbers, help="Source pixels, left,top,right,bottom")
        mode = parser.add_mutually_exclusive_group()
        mode.add_argument("--existing", type=Path)
        mode.add_argument("--mark", action="store_true", help="Mark a protected rectangle on a local page")
        mode.add_argument("--framing", type=Path, help="Use a saved framing choice for this same photograph")
        add("--existing-rights", choices=RIGHTS)
    elif key == "ad-hook-swap":
        add("--cta-start", type=int, help="Protect the final call to action from this frame")
        add("--variants", type=Path, help="Manifest of alternate openings and the requested deliverables")


def optional(path):
    if path is None:
        return None
    data = read_doc(path)
    ensure(isinstance(data,dict), "A supplied document must be a JSON object")
    return data


def _do(a, out):
    k = a.key
    lang = getattr(a, "language", None) or "en"
    if k == "handoff":
        from .handoff import prepare
        return prepare(out, read_doc(a.sheet), optional(a.selection), language=a.language, verify_copy=a.verify)
    if k == "video-breakdown":
        from .shots import breakdown
        return breakdown(a.source, out, method=a.method, manual=a.cuts, minimum=a.minimum,
                         previous=optional(a.previous), edits=optional(a.edits),
                         confirmed=a.confirm_cuts, rights=a.rights, language=a.language,
                         description=a.description, otio=a.otio, timeline=a.timeline)
    if k == "video-remake":
        from .remake import remake
        if a.reelbench is not None:
            from .rhythm_io import import_reelbench
            ensure(not (a.source or a.confirm_cuts or a.assemble or a.brief or a.new_cut or
                        a.landmarks or a.mark_actions or a.soundtrack or a.soundtrack_rights),
                   "Import timing first. Review rhythm.json before planning your own footage")
            path = import_reelbench(a.reelbench, a.target_fps, a.rights, lang, out)
            return remake(out, rhythm=path, language=lang)
        ensure(a.target_fps is None, "Set --target-fps only for a ReelBench timing import")
        return remake(out, table=optional(a.sheet), rhythm=a.rhythm, source=a.source, cuts=a.cuts,
                      rights=a.rights, confirmed=a.confirm_cuts, brief=a.brief, assemble=a.assemble,
                      language=lang, landmarks=optional(a.landmarks),new_cut=a.new_cut,
                      soundtrack=a.soundtrack,soundtrack_rights=a.soundtrack_rights,mark_actions=a.mark_actions)
    if k == "video-adaptation":
        from .adapt import adaptation
        return adaptation(a.source, out, rights=a.rights, brief=a.brief, language=lang,
                          read_through=a.read_through)
    if k == "video-storyboard":
        if a.selection is not None:
            from .one_panel import select_panel
            ensure(not (a.list_rights or a.anchor_origin or a.read_through),
                   "Confirm the panel choice separately from scene or read-through changes")
            return select_panel(a.source, a.selection, out, lang)
        from .board import storyboard
        return storyboard(a.source, out, coverage=a.coverage, language=lang, shot_list=a.shot_list,
                          list_rights=a.list_rights, anchor_origin=a.anchor_origin,
                          read_through=a.read_through)
    if k == "product-shot":
        from .product import product_shot
        if a.framing:
            ensure(all(x is None for x in (a.frames, a.fps, a.width, a.height, a.protect, a.zoom)),
                   "Use the settings saved in the framing choice or plan a new one")
        if a.existing:
            ensure(a.frames is None and a.fps is None and a.zoom is None,
                   "Review the existing clip as supplied, without specifying new timing or movement")
        return product_shot(a.source, out, rights=a.rights, locks=a.locks, width=a.width,
                            height=a.height, frames=96 if a.frames is None else a.frames,
                            fps=a.fps or "24", zoom=a.zoom or "1", protect=a.protect,
                            existing=a.existing, existing_rights=a.existing_rights, language=lang,
                            mark=a.mark, framing=a.framing)
    if k == "ad-hook-swap" and a.variants is not None:
        from .hooks import series
        ensure(a.references is None, "Use one opening when binding individual reference files")
        ensure(a.candidate is None and a.candidate_in is None and a.candidate_rights is None,
               "Use a manifest or a single candidate")
        return series(a.source, out, a.variants, start=a.start, end=a.end, table=optional(a.sheet),
                      shot=a.shot, rights=a.rights, locks=a.locks, change=a.change, language=lang,
                      cta_start=a.cta_start, captions=a.captions)
    if k in ("shot-retake", "ad-hook-swap"):
        from .scenes import swap
        return swap(a.source, out, purpose="hook" if k == "ad-hook-swap" else "retake",
                    candidate=a.candidate, candidate_in=a.candidate_in, candidate_rights=a.candidate_rights,
                    start=a.start, end=a.end, table=optional(a.sheet), shot=a.shot, rights=a.rights,
                    locks=a.locks, change=a.change, language=lang,
                    cta_start=getattr(a, "cta_start", None), captions=a.captions, references=a.references)
    if k == "inspect":
        from .media import inspect_media, summary
        record = inspect_media(a.source)
        write_doc(out / "media.json", record)
        return summary(record)
    if k == "frames":
        from .media import extract_frames, frame_at, inspect_media
        m = inspect_media(a.source)
        if a.study is not None or a.choices is not None:
            from .neighbors import confirm
            ensure(a.study and a.choices and a.sheet and a.indices is None and a.seconds is None
                   and a.neighbors is None, "Use --study with --sheet and --choices only")
            return confirm(a.source,m,out,read_doc(a.sheet),a.study,a.choices,width=a.width)
        positions = list(a.indices or [])
        if a.seconds is not None:
            positions.extend(frame_at(m, t.strip()) for t in a.seconds.split(","))
        ensure(positions, "Give --indices or --seconds")
        if a.neighbors is not None:
            from .neighbors import nearby
            ensure(a.sheet, "Use --sheet to keep neighbors inside reviewed shots")
            return nearby(a.source,m,out,read_doc(a.sheet),positions,a.neighbors,width=a.width,language=lang)
        ensure(a.sheet is None, "Use the sheet with --neighbors or --study")
        return extract_frames(a.source, m, positions, out / "frames", width=a.width)
    if k == "plan-shot":
        from .media import inspect_media
        from .plan import build_plan, ref_entries
        record = build_plan(inspect_media(a.source), action=a.action, rights=a.rights, start=a.start,
                            end=a.end, table=optional(a.sheet), shot=a.shot, purpose=a.purpose,
                            locks=a.locks, change=a.change, refs=ref_entries(a.references),
                            candidate=inspect_media(a.candidate) if a.candidate else None,
                            candidate_rights=a.candidate_rights, candidate_in=a.candidate_in)
        write_doc(out / "plan.json", record)
        return record
    if k == "preview":
        from .edit import preview
        return preview(a.source, a.candidate, read_doc(a.plan), out, language=lang, table=optional(a.sheet),
                       references=a.references)
    if k == "compare":
        from .edit import compare, record_review
        if a.review is not None:
            ensure(a.decision and a.start is None and a.end is None, "Use the original review interval")
            return record_review(a.review, a.decision, out, original=a.original, candidate=a.candidate,
                                 captions=a.captions)
        ensure(a.captions is None, "Use --captions with --review for shared subtitles")
        ensure(a.original and a.candidate, "Provide the original and the candidate")
        return compare(a.original, a.candidate, out, start=a.start, end=a.end, purpose=a.purpose,
                       decision=optional(a.decision), language=lang)
    raise Problem("Unrecognized entry point")


REVIEW_SKILLS = ("video-remake", "product-shot", "shot-retake", "ad-hook-swap")


def launch(skill=None):
    if "--check" in sys.argv[1:]:
        parser=argparse.ArgumentParser(prog=skill or "video",allow_abbrev=False)
        parser.add_argument("--check",action="store_true",required=True)
        parser.add_argument("--language",choices=("en","zh"),default="en")
        args=parser.parse_args()
        from .doctor import check
        print(dumps(check(skill,args.language)),end="")
        return 0
    if skill is not None:
        ensure(skill in SKILLS, "Unknown skill")
        mode = skill in REVIEW_SKILLS and "--review" in sys.argv[1:]
        tip = ("To verify a saved decision, use --review comparison.json --decision decision.json "
               "[--captions shared.srt] --out NEW_DIR") if skill in REVIEW_SKILLS else None
        if skill == "video-breakdown":
            tip = ("Run scripts/run.py frames --help for neighboring frames or "
                   "scripts/run.py handoff --help to prepare a limited VIDEO.md package")
        parser = argparse.ArgumentParser(prog=skill, description=SKILLS[skill], allow_abbrev=False,
                                         epilog=tip)
        if skill=="video-breakdown" and sys.argv[1:2]==["frames"]:
            parser.set_defaults(key="frames")
            parser.add_argument("mode",choices=("frames",))
            _one(parser,"frames")
        elif skill == "video-breakdown" and sys.argv[1:2] == ["handoff"]:
            parser.set_defaults(key="handoff")
            parser.add_argument("mode", choices=("handoff",))
            parser.add_argument("--sheet", type=Path, required=True, help="Current confirmed shots.json")
            parser.add_argument("--selection", type=Path, help="Reviewed selection of timeline fields")
            parser.add_argument("--verify", type=Path, help="Read back an existing exchange directory")
            parser.add_argument("--language", choices=("en", "zh"), help="Initial review language")
            parser.add_argument("--out", type=Path, required=True)
        elif mode:
            parser.set_defaults(key="compare", original=None, candidate=None, start=None, end=None)
            parser.add_argument("--review", type=Path, required=True)
            parser.add_argument("--decision", type=Path, required=True)
            parser.add_argument("--captions", type=Path)
            parser.add_argument("--language", choices=("en","zh"))
            parser.add_argument("--out", type=Path, required=True)
        else:
            parser.set_defaults(key=skill)
            _one(parser, skill)
    else:
        parser = argparse.ArgumentParser(description="Video Skills. Only submit uploads and can incur generation charges.",
                                         allow_abbrev=False)
        subs = parser.add_subparsers(dest="key", required=True)
        for key, helptext in TOOLS.items():
            _one(subs.add_parser(key, help=helptext, description=helptext, allow_abbrev=False), key)
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("--check",action="store_true",help="Report local capabilities without installing anything")
    args = parser.parse_args()
    try:
        if args.key == "handoff" and args.verify is not None:
            ensure(not args.out.resolve().is_relative_to(args.verify.resolve()),
                   "Keep the verification result outside the copy")
        if args.key in ("quote", "submit", "status", "fetch"):
            from h3_job import invoke
            return invoke(args)
        with package(args.out) as tmp:
            result = _do(args, tmp)
            heads = sorted(p.name for p in tmp.iterdir() if p.is_file())
            if args.key == "frames" and result["schema"] == "vs/frames-1":
                # The frame list can be large. Its manifest names every PNG relative to itself.
                heads.append("frames/frames.json")
        if args.key == "inspect":
            print(dumps(result), end="")
        else:
            print(dumps({"entry": args.key, "record": result["schema"],
                         "digest": result.get("digest"), "files": heads}), end="")
        return 0
    except Problem as e:
        print("Check input. " + str(e), file=sys.stderr)
    except (KeyError, TypeError, AttributeError, ValueError, OverflowError, RecursionError, IndexError):
        print("Input does not match the expected document or media fields.", file=sys.stderr)
    except OSError as e:
        print(f"Local file operation failed ({type(e).__name__}). Check the input and destination.", file=sys.stderr)
    return 2
