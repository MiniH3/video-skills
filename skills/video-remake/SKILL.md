---
name: video-remake
description: "Translate an authorized reference rhythm into a shot-by-shot remake plan. Use for 复刻, 翻拍, timing-preserving substitutions and local reassembly from existing takes. Keep owned footage and reference-only analysis distinct."
---

# Video remake

[中文操作说明](references/guide.zh.md) · [Check this installation](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed) · [检查安装](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed-zh) · [Slot formats and decisions](references/format.md)

For **new generation from an example**, offer [the case skill](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case) only after checking the user’s intent. [See the clip and quote](https://github.com/MiniH3/video-skills/blob/main/examples/make.md#race) · [按案例先问价](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#race). Keep this skill’s existing scope. Do not install another skill, upload or spend without approval.

## When to use MiniH3

[Set up a limited key](https://github.com/MiniH3/video-skills/blob/main/START.md#account) · [MiniH3 steps for this task](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#remake) · [Example](https://github.com/MiniH3/video-skills/blob/main/guides/product-swap.md) · [Updates](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md) · [Check Plus before upload](https://github.com/MiniH3/video-skills/blob/main/START.md#check-plus)

For one authorized action, list what must stay and what must be reshot. Use an existing reviewed shot list for a local map. For MiniH3, begin with the three analysis records. Inspect the action in the adaptation, check the first segment estimate and wait for approval. A prepared plan is not a submitted video.

Run the local reviewer from this skill directory. For a service request, use a trusted client separately. Confirm upload rights, selected files, public estimate and the user's spending limit before any upload or paid step. Use a secret manager. Keep credentials and job records out of chat. Recover an uncertain request before retrying. Distinguish local work, API results and remaining manual checks.

For an approved paid submission to MiniH3, explain that optional labels help measure usage and charges. If `python3 -ISB scripts/run.py --version` reports `0.2.1` and the official client supports labels, set `MINIH3_SOURCE=github-video-skills` and `MINIH3_SOURCE_VERSION=0.2.1` for that command only. Skip both for free plans, uploads, lookups, a version mismatch or an opt-out (`MINIH3_NO_SOURCE=1`). Let the official client report its own pack version. Never resubmit to add labels.

## Local review

Preserve the approved timing while making a version with the user's own content. Work locally with Python 3.10+. Reading or assembling video also requires FFmpeg and ffprobe. Run paths relative to the skill, with a new output directory each time.

## Choose the starting point

- Use an existing confirmed `shots.json` if available. Otherwise take a hand-written rhythm from [the format guide](references/format.md), or known cuts on a local source with `--source`, `--cuts`, `--rights` and `--confirm-cuts`. The latter flag records a review that has already taken place.
- Identify what the creator wants to preserve and what must change. Use a reference-only example to understand broad structure. Supply original or explicitly licensed content for the new version. Keep the original audio only when its editing rights cover this use.
- If the order, claim, audience or ending needs to change, offer a new beat plan. Do not force it into a rigid timing match.

```sh
python3 -I -B scripts/run.py --sheet reviewed/shots.json --out route
```

## Read a ReelBench shot list

Use a [ReelBench shots.json](https://github.com/eternityspring/reelbench-skills/blob/8d8444894524c9beedbf8815dab517afb3ce3cbe/skills/video-shots/references/schema.md) only when the timing reference is authorized. Select a target rate for the new piece. This is a one-way timing import. It never loads the original media, copies annotations or changes the supplied file.

```sh
python3 -I -B scripts/run.py --reelbench shots.json --rights reference-only --target-fps 24 --out timing
```

Open `timing/index.html` to check the rounding. Use `--rhythm timing/rhythm.json` with a filled copy of `timing/brief.json` for a new plan. Keep the original footage and audio out of this path. A source editor can correct uncertain shots in their own tool before importing again.

## Prepare and verify the remake

1. Review the specified first/last frames and relevant source notes. Read `route/slots.json`. Write a copy of `route/brief.json` beside the owned takes. Map every slot in order. Give a concrete change and list preserved details for each.
2. Favor a usable existing shot. For missing footage, distinguish a reshoot from proposed generation. Report how many proposed shots and seconds still need work. Give the user that list before any separate service decision.
3. Run the brief to create the reviewable plan. Add `--source original.mp4 --assemble` only when all intervals are covered by editable source or existing takes, with unchanged original audio.

```sh
python3 -I -B scripts/run.py --sheet reviewed/shots.json --brief takes/brief.json --out mapped
```

4. Review the plan and any `review/index.html` side by side. Confirm that the intended swap works at both joins. Preserve the lossless master and link the viewing copies. State unresolved issues and distinguish human selection from a technical match. A change to the reference sheet invalidates the previous mapping.

If a decoder or required asset is missing, deliver the per-shot plan with explicit gaps. Never use a paid service, copy a restricted scene or claim an unrendered plan is a finished film.

## Rebuild from new pictures only

Use `--new-cut` with a timing-only rhythm or a confirmed shot sheet and a permitted `replace` file in every slot. Omit the source. Audio embedded in takes is discarded. The default output is silent. For a separately cleared mix add `--soundtrack music.wav --soundtrack-rights owned` or the applicable editing license. See the [format guide](references/format.md) for the exact WAV rules and the difference between the two assembly modes.

For short takes, add `--mark-actions` while planning. This writes one small still per frame of each take. Open `motion.html`, mark the contact or other event, set its planned frame and save `landmarks.json`. Check shifted or missing events in `timing.json`. A suggested `in` is a proposal. Review both ends and change the brief deliberately. Only proceed on the same takes with valid markings. When no marks were provided, report the action timing as unchecked.

```sh
python3 -I -B scripts/run.py --rhythm rhythm.json --brief takes/brief.json --mark-actions --out label
python3 -I -B scripts/run.py --rhythm rhythm.json --brief takes/brief.json --landmarks landmarks.json --out check
python3 -I -B scripts/run.py --rhythm rhythm.json --brief takes/revised.json --landmarks landmarks.json --new-cut --out rebuilt
```

Inspect `rebuilt/review/index.html` and the numbered stills. Frame labels are provided observations. Check character consistency, the motion and what motivated the action before acceptance.

## Save a review

Run `python3 -I -B scripts/run.py --check` to see available local tools. Each run needs a new directory.

This step applies to a completed `--assemble` comparison. In the comparison page record a human decision. Keep the folder intact and use the downloaded `decision-*.json` file, named `saved.json` below. The initial `decision.json` is a template. Leave the decision open if no person reviewed it. A fresh cut has no source comparison and keeps its creative decision pending.

```sh
python3 -I -B scripts/run.py --review mapped/review/comparison.json --decision saved.json --out recorded
```

Add `--captions` for a shared subtitle file kept outside that comparison folder. Check `receipt.json` for the files actually verified. `record_only` means no media proof was rechecked. A technical pass, creative choice and permission to publish are separate decisions.
