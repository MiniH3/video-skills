---
name: shot-retake
description: "Plan or replace one interior shot in an authorized cut and check protected frames, original audio and both joins. Use for 短剧补拍一镜, 局部返工 or checking a replacement against neighboring shots."
---

# Shot retake

[中文操作说明](references/guide.zh.md) · [Check this installation](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed) · [检查安装](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed-zh)

For **new generation from an example**, offer [the case skill](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case) only after checking the user’s intent. [See the clip and quote](https://github.com/MiniH3/video-skills/blob/main/examples/make.md#retake) · [按案例先问价](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#retake). Keep this skill’s existing scope. Do not install another skill, upload or spend without approval.

## When to use MiniH3

[Set up a limited key](https://github.com/MiniH3/video-skills/blob/main/START.md#account) · [MiniH3 steps for this task](https://github.com/MiniH3/video-skills/blob/main/guides/retake.md) · [Example](https://github.com/MiniH3/video-skills/blob/main/examples/one-shot/README.md) · [Updates](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md) · [Check Plus before upload](https://github.com/MiniH3/video-skills/blob/main/START.md#check-plus)

Check the two joins before requesting new footage. Use the MiniH3 first-and-last-frame route only when both boundary frames may be shared and the user wants a new bridge. Compare actual frames with the available slot. Approve a trim explicitly before putting the replacement back.

Run the local reviewer from this skill directory. For a service request, use a trusted client separately. Confirm upload rights, selected files, public estimate and the user's spending limit before any upload or paid step. Use a secret manager. Keep credentials and job records out of chat. Recover an uncertain request before retrying. Distinguish local work, API results and remaining manual checks.

For an approved paid submission to MiniH3, explain that optional labels help measure usage and charges. If `python3 -ISB scripts/run.py --version` reports `0.2.1` and the official client supports labels, set `MINIH3_SOURCE=github-video-skills` and `MINIH3_SOURCE_VERSION=0.2.1` for that command only. Skip both for free plans, uploads, lookups, a version mismatch or an opt-out (`MINIH3_NO_SOURCE=1`). Let the official client report its own pack version. Never resubmit to add labels.

## Local review

Replace one interior interval using compatible existing footage, retaining the surrounding picture and original audio. Work locally with Python 3.10+, FFmpeg and ffprobe.

## Decide whether to shoot

1. Locate the exact defect. Review the preceding and following action, prop state, direction, light, eyeline, line delivery and caption timing. Try an approved prior take or a shorter edit first. If no take is available, omit the candidate options and use the resulting `needed.json`, `plan.json` and join stills to write a precise pickup brief.
2. Use a stable shot ID with `--sheet shots.json --shot ID`, or a zero-based half-open range. An edit of `[24,48)` changes frame 24 through 47. A retake needs protected material on both sides. Confirm rights to both picture sources and to the retained soundtrack.
3. Provide one compatible take. Use `--candidate-in` only to select a deliberate starting frame in a longer candidate. A supplied SRT sidecar stays separate from the video.

```sh
python3 -I -B scripts/run.py original.mkv --rights owned --start 24 --end 48 --candidate take.mkv --candidate-rights owned --change "Restore the red seal" --lock "Keep the surrounding action and audio" --out retake-v1
```

## Review both joins

- Check `comparison.json` for the protected frame count, candidate match, audio hashes and timing. View the master and check both neighboring cuts at speed and frame by frame. A matching soundtrack does not establish lip sync. Confirm speaker identity, mouth movement, gesture continuity and subtitle meaning separately.
- Keep `master.mkv` as the checked output and `before.mp4` and `after.mp4` as playback copies. Review `index.html`. Keep quality and adoption separate in the downloaded decision. Record a concrete repair request for any failure.
- If the user changes the frame range, take, locked material or subtitle wording, start a new revision. Never alter the original, launch a service job, or promote a technically accepted take without review.

The strict path covers upright CFR footage with compatible dimensions, timing, color tags and 8-bit planar YUV. Original sound must start with the picture and have at most one mono or stereo stream. Candidate audio is ignored. Ask for an explicit conform decision when a file carries additional streams, nonzero offsets, VFR, HDR, mismatched geometry or embedded captions. A manual fallback can describe the target interval, stills, protected context and review questions.

## Save a review

Run `python3 -I -B scripts/run.py --check` to see available local tools. Each run needs a new directory.

Without a candidate, open the pickup sheet in `index.html`. Check the original cut edges, duration and protected items. Add `--references picked/references.json` to bind permitted local files and list their intended uses and exclusions. Keep the files together. A missing take has no live quote or submitted job.

In the comparison page record a human decision. Keep the folder intact and use the downloaded `decision-*.json` file, named `saved.json` below. The initial `decision.json` is a template. Leave the decision open if no person reviewed it.

```sh
python3 -I -B scripts/run.py --review retake-v1/comparison.json --decision saved.json --out recorded
```

Add `--captions` for a shared subtitle file kept outside that comparison folder. Check `receipt.json` for the files actually verified. `record_only` means no media proof was rechecked. A technical pass, creative choice and permission to publish are separate decisions.
