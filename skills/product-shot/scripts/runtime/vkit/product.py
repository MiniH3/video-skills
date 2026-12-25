"""Create a conservative product move from one known face, or inspect an existing take."""
from __future__ import annotations

from fractions import Fraction
from math import ceil

from .core import (ensure, fields, fraction_string, ratio, read_doc, seal, seconds,
                   whole, write_doc)
from .edit import compare, playback
from .media import ffmpeg, inspect_media
from .plan import ensure_edit_source, text_items
from .shots import CAN_EDIT


def oversample(width, height):
    return min(4, max(1, 3888 // max(width, height)))


def guard_pixels(source_width, width, height):
    # The origin and window size are each rounded on the intermediate 4:4:4 grid.
    # For a large original that grid can be coarser than the reference image.
    return max(2, ceil(Fraction(2 * source_width, width * oversample(width, height))))


def crop_plan(still, width, height, count, fps, zoom, protect):
    """Use a centered monotonic push. The tightest crop is at the end."""
    ensure(still["kind"] == "image", "Start with one PNG, JPEG or static WebP")
    ensure(still["rotation"] in (0, 90, 180, 270) and still["sar"] in (None, "1:1", "0:1"),
           "Use a square-pixel image in a known orientation")
    ensure(still["pixel_format"] in ("rgb24", "bgr24", "yuv420p", "yuvj420p", "yuvj422p",
                                     "yuvj444p", "yuv444p", "gray"),
           "Flatten transparency and convert to an 8-bit RGB image with an approved background first")
    w, h = still["width"], still["height"]
    if width is None and height is None:
        width, height = w, h
    elif width is None:
        width = (whole(height, "height", 2) * w) // h
    elif height is None:
        height = (whole(width, "width", 2) * h) // w
    whole(width, "width", 2)
    whole(height, "height", 2)
    ensure(width * h == w * height and width % 2 == height % 2 == 0,
           "Use even dimensions with the original aspect ratio. No hidden cropping or stretching")
    whole(count, "frame count", 2)
    rate = ratio(fps, "frame rate")
    z = ratio(zoom, "zoom")
    ensure(1 <= z <= 10, "Use an FFmpeg zoom factor between 1 and 10")
    ensure(z == 1 or seconds(z - 1, 9) != "0", "The requested movement is below filter precision")
    ensure(z * width <= w and z * height <= h, "Choose a smaller output or zoom. Avoid enlarging pixels")
    if protect is None:
        ensure(z == 1, "Mark the product bounds before zooming or use a still hold")
        protect = [0, 0, w, h]
    ensure(isinstance(protect, list) and len(protect) == 4,
           "Give the product bounds as left, top, right, bottom in source pixels")
    x0, y0, x1, y1 = [whole(v, "protected bound") for v in protect]
    ensure(0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h, "Product bounds are out of range")
    margin_x, margin_y = w * (1 - 1 / z) / 2, h * (1 - 1 / z) / 2
    pad = guard_pixels(w, width, height) if z != 1 else 0
    ensure(margin_x + pad <= min(x0, w - x1) and margin_y + pad <= min(y0, h - y1),
           "The tightest crop touches a protected detail. Reduce zoom or hold the original")
    return {"width": width, "height": height, "count": count, "fps": fraction_string(rate),
            "zoom": fraction_string(z), "protected_bounds": protect,
            "rounding_guard_source_px": pad,
            "final_crop": [seconds(x) for x in (margin_x, margin_y, w - margin_x, h - margin_y)],
            "duration": fraction_string(count / rate), "path": "centered-push" if z > 1 else "hold"}


def render_still(path, plan, out):
    width, height, n = (plan[k] for k in ("width", "height", "count"))
    rate = plan["fps"]
    # Smoothing near endpoints avoids a sudden camera start. Retain full chroma until the final scale.
    sample = oversample(width, height)
    k = f"(on/{n-1})"
    amount = seconds(ratio(plan["zoom"]) - 1, 9)
    zoom = f"1+{amount}*{k}*{k}*(3-2*{k})"
    filters = (f"scale={width*sample}:{height*sample}:flags=lanczos:out_color_matrix=bt709,"
               "format=yuv444p,"
               f"zoompan=z='{zoom}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':"
               f"d={n}:s={width}x{height}:fps={rate},setsar=1,format=yuv420p")
    ffmpeg([path], ["-vf", filters, "-frames:v", str(n), "-an", "-map_metadata", "-1",
                     "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-threads", "3",
                     "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                     "-movflags", "+faststart", out])
    actual = inspect_media(out)
    ensure(all(actual[k] == plan[k] for k in ("width", "height", "count", "fps", "duration"))
           and not actual["audio"], "The product move has unexpected timing, size or audio")
    return actual


def _basis(still, rights, locks):
    return dict(source=still["asset"], size=[still["width"], still["height"]], rights=rights, locks=locks)


def _apply(path, still, rights, locks):
    data = fields(read_doc(path), ("schema", "basis", "width", "height", "frames", "fps", "zoom",
                                   "protect"), label="framing choice")
    ensure(data["schema"] == "vs/framing-1" and data["basis"] == _basis(still, rights, locks),
           "The source image, permissions or protected details changed. Review the framing again")
    whole(data["width"], "output width", 2)
    whole(data["height"], "output height", 2)
    ensure(data["protect"] is not None, "Mark or confirm the full image bounds")
    return crop_plan(still, **{k: data[k] for k in ("width", "height", "fps", "zoom", "protect")},
                     count=data["frames"])


def product_shot(path, out, *, rights, locks, width=None, height=None, frames=96, fps="24",
                 zoom="1", protect=None, existing=None, existing_rights=None, language="en",
                 mark=False, framing=None):
    ensure(rights in CAN_EDIT, "Use a product image you own or have permission to edit")
    fixed = text_items(locks, "visible details", required=True)
    image = inspect_media(path)
    ensure(image["kind"] == "image", "Choose a single reference image")
    ensure(sum((bool(mark), existing is not None, framing is not None)) <= 1,
           "Choose one route for the product image")
    if existing is None:
        ensure(existing_rights is None, "No existing clip was supplied")
        if mark:
            from .framing import mark_bounds
            ensure(zoom == "1" and protect is None, "Set zoom and bounds in the framing page")
            still = crop_plan(image, width, height, frames, fps, "1", None)
            return mark_bounds(path, image, out, _basis(image, rights, fixed), still, language,
                               guard_pixels(image["width"], still["width"], still["height"]))
        plan = (_apply(framing, image, rights, fixed) if framing is not None else
                crop_plan(image, width, height, frames, fps, zoom, protect))
        candidate = out / "motion.mp4"
        b = render_still(path, plan, candidate)
        player = {"file": candidate.name, "sha256": b["asset"], "kind": "local-picture-move"}
        label = {"en": "This is a crop of the supplied image. No unseen side was synthesized.",
                 "zh": "这段运动只裁切所给图片，没有补画看不见的侧面。"}
    else:
        ensure(existing_rights in CAN_EDIT, "Confirm the existing clip can be used for review")
        ensure(width is None and height is None and protect is None and ratio(zoom) == 1,
               "Do not apply crop settings when reviewing an existing clip")
        candidate = existing
        b = ensure_edit_source(inspect_media(candidate))
        plan = {"path": "existing-take", "rights": existing_rights}
        player = playback(candidate, out / "motion.mp4", b)
        label = {"en": "Existing clip. Check every new view against verified source material.",
                 "zh": "这是已有候选片。新角度需另有真实参考，不能只凭一张正面图验真。"}
    note = {"source": label, "details": " · ".join(fixed)}
    report = compare(path, candidate, out, a=image, b=b, purpose="product", language=language,
                     players=[player], additional=note)
    rec = seal({"schema": "vs/product-1", "source": image["asset"], "rights": rights, "locks": fixed,
                "move": plan, "candidate": b["asset"], "comparison": report["digest"],
                "visual_review": "pending", "player": player})
    write_doc(out / "product.json", rec)
    return rec
