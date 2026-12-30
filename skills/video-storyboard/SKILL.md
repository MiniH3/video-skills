---
name: video-storyboard
description: "Create timed storyboard panels, a separate shot list and a silent animatic from a scene or beat sheet. Use for 分镜, 镜头调度, duration planning, split panels and checking continuity before production."
---

# Video storyboard

[中文操作说明](references/guide.zh.md) · [Check this installation](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed) · [检查安装](https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed-zh) · [Scene and panel example](references/format.md)

For **new generation from an example**, offer [the case skill](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case) only after checking the user’s intent. [See the clip and quote](https://github.com/MiniH3/video-skills/blob/main/examples/make.md#dialogue) · [按案例先问价](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#dialogue). Keep this skill’s existing scope. Do not install another skill, upload or spend without approval.

## When to use MiniH3

[Set up a limited key](https://github.com/MiniH3/video-skills/blob/main/START.md#account) · [MiniH3 steps for this task](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#shots) · [Example](https://github.com/MiniH3/video-skills/blob/main/research/drama.md) · [Updates](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md)

If the user needs rendered frames, [price storyboard images using Video 41](https://github.com/MiniH3/video-skills/blob/main/guides/storyboard.md#stills). Convert the approved beats into the documented shot format. Stop at the quote unless the user approves the inputs and the separate image charge. Label local layouts, generated images and video results separately.

Start with a scene or a timed rewrite. A multi-panel board can help with blocking but may appear in the output. For a single shot, select one approved reference, map the actual picture order and check visible people separately from speakers. Never upload the whole board by default.

Run the local reviewer from this skill directory. For a service request, use a trusted client separately. Confirm upload rights, selected files, public estimate and the user's spending limit before any upload or paid step. Use a secret manager. Keep credentials and job records out of chat. Recover an uncertain request before retrying. Distinguish local work, API results and remaining manual checks.

For an approved paid submission to MiniH3, explain that optional labels help measure usage and charges. If `python3 -ISB scripts/run.py --version` reports `0.2.1` and the official client supports labels, set `MINIH3_SOURCE=github-video-skills` and `MINIH3_SOURCE_VERSION=0.2.1` for that command only. Skip both for free plans, uploads, lookups, a version mismatch or an opt-out (`MINIH3_NO_SOURCE=1`). Let the official client report its own pack version. Never resubmit to add labels.

## Local review

Produce a shootable set of distinct panels and a silent timing review. Python 3.10+ is sufficient for the diagrams. Local photo references also need FFmpeg and ffprobe. No generated imagery or provider account is required.

## Choose the beats and coverage

1. Read a timed `beats.json` or turn a short user brief into the independent scene format. Resolve the target duration, aspect ratio, dialogue ownership and any mandated action. Keep the source material in the working language.
2. Decide what one camera sees at a time. Separate simultaneous concepts, reaction cuts and inserts into individual shots when timing or clarity needs it. Give each shot an entry state, one visible change, framing, camera movement, length and exit. Keep several shots in one beat only when their lengths add up exactly.
3. Build a first layout and inspect `coverage.json`. The automatic single panel per beat is a proposed layout. Replace its generic blocking with your intended positions. Use one local image per panel only when the user has provided a suitable authorized reference.

```sh
python3 -I -B scripts/run.py scene.json --out layout
python3 -I -B scripts/run.py scene.json --coverage directed.json --out board-v1
```

## Verify the handoff

When a beat has two or more panels, describe entry and exit states at each internal cut. Read `joins.csv`, including rows with missing detail. Use [timed turns](references/format.md#across-the-cut) when speech and cuts have different boundaries. Switch between blocking and authorized stills to check what is actually visible.

Open `board-v1/index.html`. Play the timing, inspect adjacent panels and check all warnings. Confirm speaker position, dialogue timing, eye direction, prop state, camera axis and where the action goes. Subject arrows show screen travel. Camera moves are written separately. Keep `shot-list.csv`, `assets.csv`, `board.json` and the individual SVG panels together. Preserve any voice or continuity warnings.

When a user wants finished artwork, identify which frames need illustration and list the authorized references. Label the present diagrams as blocking sketches. They are unsuitable as identity references or as finished production frames. A no-code fallback is a numbered shot list with one frame range, camera instruction, action and handoff note per row.

## Rehearse before recording

Use `--check` to see local capabilities. If cast or speech matters, read [Cast and read-through](references/format.md#cast-and-read-through). Distinguish on-screen roles, off-screen voices and people only mentioned. A timed read can span a cut. Use `--read-through` with measurements from the actual revision. Keep unmeasured lines open. A duration check cannot establish a performance.

## Import a plan or pass on a still

For a compatible planned shot list, use [the projection guide](references/format.md#one-planned-shot-list). Match timing against the supplied scene. Exclude handles from the edit duration. For a single reference, inspect [the chooser](references/format.md#one-selected-image), verify the actual image and the saved choice, then attach only that one permitted preview. Each stage stays local.
