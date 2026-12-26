---
name: video-breakdown
description: "Break an authorized local video into an editable shot sheet with evidence frames and uncertain cut suggestions. Use for shot analysis, 拉片, 剪点校正 or timing exports. A review never generates a replacement video."
---

# Video breakdown

[中文操作说明](references/guide.zh.md) · [Check this installation](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed) · [检查安装](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed-zh) · [Timing and interchange](references/format.md)

For **new generation from an example**, offer [the case skill](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case) only after checking the user’s intent. [See the clip and quote](https://github.com/MiniH3/video-skills/blob/main/examples/make.md#outfit) · [按案例先问价](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#outfit). Keep this skill’s existing scope. Do not install another skill, upload or spend without approval.

## When to use MiniH3

[Set up a limited key](https://github.com/MiniH3/video-skills/blob/main/START.md#account) · [MiniH3 steps for this task](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#breakdown) · [Example](https://github.com/MiniH3/video-skills/blob/main/examples/field-test/review.md) · [Updates](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md)

Identify uncertain boundaries locally before paying for analysis. For remote timing alone, request `shot`. For a downstream remake, request `shot`, `story` and `asset` together. Save the record IDs. Review a proposed cut on the original frames. Never pass a local `shots.json` as a remote record ID.

Run the local reviewer from this skill directory. For a service request, use a trusted client separately. Confirm upload rights, selected files, public estimate and the user's spending limit before any upload or paid step. Use a secret manager. Keep credentials and job records out of chat. Recover an uncertain request before retrying. Distinguish local work, API results and remaining manual checks.

For an approved paid submission to MiniH3, explain that optional labels help measure usage and charges. If `python3 -ISB scripts/run.py --version` reports `0.2.1` and the official client supports labels, set `MINIH3_SOURCE=github-video-skills` and `MINIH3_SOURCE_VERSION=0.2.1` for that command only. Skip both for free plans, uploads, lookups, a version mismatch or an opt-out (`MINIH3_NO_SOURCE=1`). Let the official client report its own pack version. Never resubmit to add labels.

[Check the video](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#video-limits) and use async mode. Check existing receipts first. Only on `409 breakdown_in_progress` use `error.details.job_id` to [recover the earlier job](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#resume-analysis). Without a usable ID, stop and check usage. First collection can cost money. Confirm approval before collecting with the original account.

If a Grok breakdown ends with `breakdown_failed`, check usage and [review the default analyzer](https://minih3.dev/api-docs/en/guides/agents#v38) with the user. The failed attempt is free. A different analyzer needs a fresh quote and consent. A timeout alone gives no final status.

## Local review

Give an editor a shot sheet they can correct. Use Python 3.10+ and local FFmpeg and ffprobe. Run `scripts/run.py` relative to this skill. Use a new output directory on each pass. No account or remote media service is needed.

## Start with the footage

1. Establish what the person may review. Select only an authorized local file. If edit rights are unknown, keep the sheet at `unknown` or `reference-only` and describe that limitation. Do not fetch a public link or infer permission to reuse its contents.
2. Read the original when it is available. Generate evidence first. For a clip provided for analysis only, run the following command.

```sh
python3 -I -B scripts/run.py clip.mp4 --rights reference-only --out pass-01
```

3. Review `index.html`, `proposals.json` and the source at uncertain boundaries. Look at the frame before the change as well as the first frame after it. Inspect fast pans, flashes, inserts, same-set angle changes and gradual transitions. If the source is unavailable for playback, report which judgments are still open.
4. Fill `edits.json` on the user's behalf when observations are available. Describe visible events under `observed`, specific camera evidence under `framing` and audible material under `sound`. Put uncertain causes under `inferred` with reasons. Mark `role` as editorial interpretation when appropriate. A still cannot establish movement or sound. Leave unavailable evidence blank. Never infer the exact production model or rights from pixels.
5. Review the cuts with the user or apply positions already verified by them. Preserve the earlier pass. Changing a span retires its ID and its notes. Re-open the changed intervals and annotate them under their new IDs.

```sh
python3 -I -B scripts/run.py clip.mp4 --previous pass-01/shots.json --edits corrected.json --out pass-02
```

## Resolve disagreements

For an upright, single-stream constant-rate source starting at zero, try `--method cross-check` when PySceneDetect is available. This adds two optional suggestions alongside the ordinary draft. Check the paired frames, then make a deliberate choice. A cut detected by both PySceneDetect methods may still be a lighting effect. They use the same library. Do not change a confirmed sheet on the basis of a majority vote. A manual cut list remains available without PySceneDetect.

## Return the evidence

Link to the review sheet and the current `shots.json`. Give the cut positions, outstanding transitions, a concise account of how the sequence works, and which IDs changed. Mention unavailable audio, approximate end timing and any uncertain source match. Use `shots.csv` for viewing and `edits.json` for changes. The exact frame ranges live in JSON. The optional timeline bridges have narrower coverage.

If local decoding is unavailable, give a manual table with in/out time, visible event, sound, interpretation and evidence location. Label precision as unknown until checked from the source.

## Choose an extra frame without moving a cut

Check local support with `python3 -I -B scripts/run.py --check`. Use the `frames` command with confirmed cuts when a requested frame is blurred or obstructed. Pass zero-based indices inside the actual clip, with a radius of 1–12. The choice list is constrained to the requested frame's own shot.

```sh
python3 -I -B scripts/run.py frames clip.mp4 --indices 47,48 --neighbors 6 --sheet pass-02/shots.json --width 500 --out close-look
python3 -I -B scripts/run.py frames clip.mp4 --sheet pass-02/shots.json --study close-look/study.json --choices saved-choices.json --out checked
```

Between the commands, open `close-look/index.html` and save the downloaded `choices-*.json` as `saved-choices.json`. Explain any offset. Inspect `checked/selection.csv` and both original and selected images. A nearby frame provides supplementary context. Keep the requested frame and avoid attributing its neighbor's details to it.

## Choose what another editor receives

The ordinary `videomd/` folder includes local notes and a source fingerprint. To prepare a limited exchange, start with the latest confirmed `shots.json` and known analysis rights.

```sh
python3 -I -B scripts/run.py handoff --sheet pass-02/shots.json --out choose
```

Open `choose/index.html`. Start with timing alone. Enter only the story beats, visible events and camera movement supported by the source and intended for the other editor. Include the identifying fingerprint only when both parties can use it. Review the fields, save a copy of the downloaded JSON as `selected.json` and keep the working page private.

```sh
python3 -I -B scripts/run.py handoff --sheet pass-02/shots.json --selection selected.json --out prepared
python3 -I -B scripts/run.py handoff --sheet pass-02/shots.json --selection selected.json --verify prepared/exchange --out checked
```

Check `prepared/index.html` and the actual files in `prepared/exchange/`. The verification step reads an existing directory. A match only confirms its current bytes. This command never shares files. Confirm audience, rights and text before any distribution. See [the field contract](references/format.md#limited-exchange).
