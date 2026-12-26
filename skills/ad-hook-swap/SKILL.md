---
name: ad-hook-swap
description: "Compare two visual openings on the same authorized ad while preserving its demonstration, audio and final call to action. Use for 广告换头, 开场 A/B and replacing only the opening frames."
---

# Ad hook swap

[中文操作说明](references/guide.zh.md) · [Check this installation](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed) · [检查安装](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed-zh)

For **new generation from an example**, offer [the case skill](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case) only after checking the user’s intent. [See the clip and quote](https://github.com/MiniH3/video-skills/blob/main/examples/make.md#opening) · [按案例先问价](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#opening). Keep this skill’s existing scope. Do not install another skill, upload or spend without approval.

## When to use MiniH3

[Set up a limited key](https://github.com/MiniH3/video-skills/blob/main/START.md#account) · [MiniH3 steps for this task](https://github.com/MiniH3/video-skills/blob/main/guides/hook.md) · [Example](https://github.com/MiniH3/video-skills/blob/main/guides/cost.md) · [Updates](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md) · [Check Plus before upload](https://github.com/MiniH3/video-skills/blob/main/START.md#check-plus)

Lock the first frame of the common body. Price only the missing openings. Generate at most the agreed versions, compare the exact protected frames and audio and return a contact sheet. A technical match is not evidence of a lift in conversion.

Run the local reviewer from this skill directory. For a service request, use a trusted client separately. Confirm upload rights, selected files, public estimate and the user's spending limit before any upload or paid step. Use a secret manager. Keep credentials and job records out of chat. Recover an uncertain request before retrying. Distinguish local work, API results and remaining manual checks.

For an approved paid submission to MiniH3, explain that optional labels help measure usage and charges. If `python3 -ISB scripts/run.py --version` reports `0.2.1` and the official client supports labels, set `MINIH3_SOURCE=github-video-skills` and `MINIH3_SOURCE_VERSION=0.2.1` for that command only. Skip both for free plans, uploads, lookups, a version mismatch or an opt-out (`MINIH3_NO_SOURCE=1`). Let the official client report its own pack version. Never resubmit to add labels.

## Local review

Test one visual change per version. Use an approved original as A and supplied alternate openings as B, C or D. Work locally with Python 3.10+, FFmpeg and ffprobe. No ad platform, account, publication or paid generation is involved.

## Set the comparison

1. Identify the first frame of the protected body, the proof segment, any disclosures and the call to action. Choose a single visual hypothesis. Examples include a full product view versus a detail, or the result versus the initial problem. Preserve the original claims and audio. If the user wants different dialogue, explain that it would create another variable.
2. Confirm edit rights to both clips, soundtrack, product images and visible text. Keep the same aspect, frame rate, dimensions, 8-bit YUV format and color tags. Use one compatible take. If the new opening does not exist yet, omit the candidate options to prepare a frame-accurate request with no submission.
3. `--end 48` protects frame 48 and everything after it. The end is measured in frames from zero. `--cta-start` checks that the final call to action cannot be overwritten by the swap. Use an approved first-shot ID from a confirmed sheet as an alternative to `--end`.

```sh
python3 -I -B scripts/run.py original.mp4 --rights owned --end 48 --cta-start 144 --candidate opening.mp4 --candidate-rights owned --change "Lead with the dial" --lock "Original proof, audio, disclosures and CTA" --out test-v1
```

## Return the pair

Open `index.html` and check the join, original demonstration, spoken promise, visible labels, required disclosures, final frame and sound. Include the protected frame count and audio result from `comparison.json`. Keep `master.mkv` for decoded verification, and the paired MP4s for review. Review any separately copied SRT against the changed visual. For a longer candidate, supply `--candidate-in` after selecting a precise trim. Use another output directory for a new test.

Write the hypothesis and a consistent measurement plan. A visual pair establishes no lift in watch time, click-through or sales. Report only confirmed data from a separately authorized test. If media processing cannot run, return the hook alternatives, exact boundary and remaining evidence needed for the comparison.

## When a brief calls for several openings

Resolve the number of full videos, the count of separate opening clips and whether the original counts. When this matters and the brief is unclear, confirm the deliverable first. For a local study label the assumption explicitly. Use the [multi-opening handoff](references/format.md). This mode can deliver silent picture clips, complete edits, or both. It provides trimmed intermediates. Raw files with source audio, storage rights and external delivery require their own review.

```sh
python3 -I -B scripts/run.py original.mp4 --rights owned --end 48 --cta-start 144 --variants openings.json --change "Which detail sets up the demonstration?" --lock "Proof, audio, disclosures and CTA" --out study
```

Open `study/index.html` and switch versions at a fixed moment. Use the cut-point and call-to-action controls to check the common body. Present `delivery.csv` as the video file list and `series.json` for the separate counts, rights and verification records. When the original is only a reference, exclude it from the delivery count. Retain the comparison pages for human review.

## Save a review

Run `python3 -I -B scripts/run.py --check` to see available local tools. Each run needs a new directory.

Without a candidate, open the pickup sheet in `index.html`. Check the original cut edges, duration and protected items. Add `--references picked/references.json` to bind permitted local files and list their intended uses and exclusions. Keep the files together. Use this attachment only with one opening. A missing take has no live quote or submitted job.

In the comparison page record a human decision. Keep the folder intact and use the downloaded `decision-*.json` file, named `saved.json` below. The initial `decision.json` is a template. Leave the decision open if no person reviewed it.

```sh
python3 -I -B scripts/run.py --review test-v1/comparison.json --decision saved.json --out recorded
```

Add `--captions` for a shared subtitle file kept outside that comparison folder. In a multi-opening study, choose the individual edit's comparison. Check `receipt.json` for the files actually verified. `record_only` means no media proof was rechecked. A technical pass, creative choice and permission to publish are separate decisions.
