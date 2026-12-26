---
name: product-shot
description: "Plan one MiniH3 shot, check label and color in a downloaded take or make an explicitly local still edit. Use for 商品一镜, 商品图轻推, packaging and label checks, or review of a supplied product take."
---

# Product shot

[中文操作说明](references/guide.zh.md) · [Check this installation](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed) · [检查安装](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed-zh)

For **new generation from an example**, offer [the case skill](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case) only after checking the user’s intent. [See the clip and quote](https://github.com/MiniH3/video-skills/blob/main/examples/make.md#detail) · [按案例先问价](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#detail). Keep this skill’s existing scope. Do not install another skill, upload or spend without approval.

## When to use MiniH3

[Set up a limited key](https://github.com/MiniH3/video-skills/blob/main/START.md#account) · [MiniH3 steps for this task](https://github.com/MiniH3/video-skills/blob/main/guides/product-shot.md) · [Example](https://github.com/MiniH3/video-skills/blob/main/examples/field-test/README.md) · [Updates](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md) · [Check Plus before upload](https://github.com/MiniH3/video-skills/blob/main/START.md#check-plus)

If the user asks for H3 video, use the real MiniH3 command in the linked guide with their own photo after approval. First fix the desired framing, label, color and final hold. Review the downloaded take with `--existing`. A local still move is an edit and must be labeled as such. Never substitute it for the requested generation.

Run the local reviewer from this skill directory. For a service request, use a trusted client separately. Confirm upload rights, selected files, public estimate and the user's spending limit before any upload or paid step. Use a secret manager. Keep credentials and job records out of chat. Recover an uncertain request before retrying. Distinguish local work, API results and remaining manual checks.

For an approved paid submission to MiniH3, explain that optional labels help measure usage and charges. If `python3 -ISB scripts/run.py --version` reports `0.2.1` and the official client supports labels, set `MINIH3_SOURCE=github-video-skills` and `MINIH3_SOURCE_VERSION=0.2.1` for that command only. Skip both for free plans, uploads, lookups, a version mismatch or an opt-out (`MINIH3_NO_SOURCE=1`). Let the official client report its own pack version. Never resubmit to add labels.

## Local review

Deliver a conservative image move and a visual checklist, or compare an existing take to the supplied photograph. Use Python 3.10+, FFmpeg and ffprobe. Run the script from this folder. No Blender installation or online generation is required.

## Select the route

1. Ask what must remain unchanged if the brief leaves it ambiguous. Inspect the actual photograph. Identify the item count, silhouette, color, labels, accessory positions and visible face. Confirm that the user owns or may edit the imagery.
2. If holding the image meets the goal, keep `--zoom 1`. For a subtle centered move, mark the entire protected rectangle in source pixels, including the handle, base and label. Choose even output dimensions with the original aspect ratio. Check the tightest crop. An impossible crop must be revised.
3. If the brief calls for a reverse angle, an internal part, changing reflections or a physical demonstration, obtain an authorized additional view, a verified model or real footage. Keep that need explicit. The local image move cannot prove a new viewpoint, feature or product effect.

These values apply to an illustrative 1296 × 2304 source. Measure each new image independently.

## Draw the box first

If the user prefers a visual choice or the protected area is uncertain, create a local framing page. Open `mark/index.html`. Drag a rectangle or enter all four edges. Adjust the zoom slider or enter the factor. Inspect the edge clearance and save `framing.json`. Use the saved file with the same image, permission and detail list. With an output as large as the source, only a hold is available.

```sh
python3 -I -B scripts/run.py lamp.png --rights owned --lock "Keep the handle, dial, base and label" --width 540 --frames 96 --fps 24 --mark --out mark
python3 -I -B scripts/run.py lamp.png --rights owned --lock "Keep the handle, dial, base and label" --framing framing.json --out framed
```

The marker never sends the image. Its page folder contains a local viewing copy. The downloaded settings include the source hash, the stated permissions and the details to protect. Keep both private. Framing is measured on the displayed source, right and bottom excluded. The calculation reserves room for integer rounding. A suggested maximum is a geometry limit. Choose a gentler push if that looks better.

## Use known coordinates

When the intended bounds are clear, one command is enough.

```sh
python3 -I -B scripts/run.py lamp.png --rights owned --width 540 --frames 96 --fps 24 --zoom 1.085 --protect 224,301,1084,2080 --lock "One lamp" --lock "Handle, dial, base and label" --out shot-v1
```

To review a separately supplied compatible clip, use its own rights declaration. Leave all motion and crop options out.

```sh
python3 -I -B scripts/run.py lamp.png --rights owned --existing take.mp4 --existing-rights owned --lock "Compare the printed label" --out review-v1
```

## Check and return

Review first, middle and last against the original, then watch the motion for edge jitter, missing details, brightness changes or drift. Record what was actually seen. Leave subjective approval pending unless the user has decided. Deliver `index.html`, `product.json`, `motion.mp4` and `decision.json`. The viewing copy of a supplied video is re-encoded. Keep the supplied file as the original.

The current move accepts opaque 8-bit PNG, JPEG and compatible static WebP. Transparent images need a chosen background. If local processing is unavailable, supply a measured crop plan and the same five visual checks without claiming a rendered candidate.

## Save a review

Run `python3 -I -B scripts/run.py --check` to see available local tools. Each run needs a new directory.

In the comparison page record a human decision. Keep the folder intact and use the downloaded `decision-*.json` file, named `saved.json` below. The initial `decision.json` is a template. Leave the decision open if no person reviewed it.

```sh
python3 -I -B scripts/run.py --review shot-v1/comparison.json --decision saved.json --out recorded
```

Add `--captions` for a shared subtitle file kept outside that comparison folder. Check `receipt.json` for the files actually verified. `record_only` means no media proof was rechecked. A technical pass, creative choice and permission to publish are separate decisions.
