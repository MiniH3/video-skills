# Independent scene input

A short example needs no preceding adaptation skill. Save this as `scene.json`.

```json
{
  "schema": "vs/scene-1",
  "rights": "owned",
  "title": "Last call",
  "goal": "Make a return signal legible",
  "audience": "Viewers on mute",
  "aspect": "9:16",
  "fps": "24",
  "total_frames": 72,
  "beats": [
    {"id":"B1","frames":24,"location":"Pier","on_screen":"A lamp blinks.","exit":{"lamp":"on"},"assets":["Lamp"]},
    {"id":"B2","frames":48,"location":"Deck","on_screen":"A pilot waves back.","entry":{"lamp":"on"},"assets":["Pilot"]}
  ]
}
```

The first pass writes `coverage.json`. Keep `basis` and replace the example positions. A slot can read as follows.

```json
{"id":"P01","beat":"B1","frames":24,"framing":"close","move":"Hold on the light",
 "shape":"lamp","focus":[45,51],"to":[45,51],"action":"The glass turns amber."}
```

`focus` and `to` are integer percentages from the top left. Use equal values for stationary subjects. Choices for `framing` are `wide`, `medium`, `close` and `detail`. Available schematic shapes include `person`, `object`, `screen`, `place`, `window`, `boat`, `letter`, `wheel` and `lamp`. Describe everything that cannot be represented by a shape in the action. The diagrams do not model exposure, occlusion or 3D camera tracking.

To include a local still, add `"reference":{"file":"lamp.png","rights":"owned","use":"Confirm the handle shape"}` to one slot. Use paths beneath the coverage directory. Keep the still separate from the diagram. A multi-panel beat shares one audio cue. Each panel still needs its own ID and duration.

## Across the cut

For a cut inside one beat, describe the outgoing panel with `"exit":{"seal":"red","lamp":"dim"}` and its neighbor with `"entry":{"seal":"red","lamp":"dim"}`. The outside edges of a beat inherit its original state. Add detail as necessary. To change an existing fact on those edges, reconcile it in the source first.

Read `joins.csv` at every cut. `same-text` compares recorded descriptions only. `missing` means that one or both entries are absent. `review` means their wording differs. Verify the images, direction, props and any intentional change by eye. Use the reference toggle during playback. A panel without a still keeps its diagram.

An independent scene also accepts the following beat-level field for two timed lines.

```json
{"turns":[{"speaker":"Courier","text":"Wait!","start":1,"end":19,"timing":"draft"},
          {"speaker":"Pilot","text":"I see you.","start":23,"end":45,"timing":"draft"}]}
```

Use an ordered, non-overlapping list of intervals measured in frames within one beat, start included and end excluded. Here the beat needs at least 45 frames. One line can span two panels. Leave single-line `dialogue` and `voice_frames` unset for this beat. Mark a turn `measured` only when timed. The viewer displays cues without playing speech.

## Cast and read-through

A beat may declare `cast` when its people are known. Use each name consistently. `visible` lists everyone visible anywhere in this beat, `offscreen` names the people present only off screen, and `mentioned` is reserved for people referred to but never present. List names once per beat. An empty `visible` explicitly describes an insert or empty view. Use named `turns` when a cast is present. Each speaker must be in the first two groups.

```json
{"cast":{"visible":["Courier"],"offscreen":["Pilot"],"mentioned":["Sender"]}}
```

This is a field to add to the beat, alongside the earlier `turns` example. Names are matched exactly. Verify `cast.csv` against the script. Without a cast, a speaker's visibility remains unknown.

On a panel, the optional `visible` list can narrow the beat's visible cast. If every panel declares visibility, show each required role at least once. A missing list keeps the question open. Check `panel-list.csv` for missing stills. For each line in `line-spans.csv`, add its per-panel counts once. The total must equal the original turn length.

Open `board-v1/read-through.html`. Time each complete line with the stopwatch or enter whole milliseconds. The page does not record voices. One cue gets one timing even when a cut falls inside the line. The download holds only the revision identifier, line IDs, durations and methods.

```sh
python3 -I -B scripts/run.py scene.json --coverage directed.json --read-through read-through.json --out board-timed
```

For local recordings, copy `read-through.template.json` next to the WAV files and keep its `basis`. Replace the entry for a recorded line with an object like the one below, using an actual line ID and correct rights.

```json
{"id":"B2-01","wav":"takes/line-01.wav","rights":"owned"}
```

Use one authorized PCM WAV per complete line. Basic RIFF only, integer PCM, one or two channels, 8–192 kHz, 8/16/24/32 bits, at most 64 MiB and 5 minutes per line. Include intended pauses. Remove unrelated pre-roll explicitly. Silence is included in elapsed time. Fully digitally silent samples are rejected. The tool records a digest and counts, without copying the recording.

Manual and stopwatch values can range from 1 to 300000 ms. Leave unmeasured lines blank. A file passed to `--read-through` needs at least one timing. The comparison uses the exact frame rate, rounding the measured length up to whole frames. A change in script, timing, cast or source requires a new check. A board derived from the same `beats.json` can reuse a timed read after a panel split.

Review `read-report.csv` and `read-report.json`. `fits` checks duration alone. `over` requires a writing or timing decision. `unmeasured` has no new evidence in this check. The original cue timing, draft labels and captions stay intact. Check words, breathing, acting and lip sync separately.

## One planned shot list

Use a validated, standalone `shot-list` object from [script-to-shootable-storyboard](https://github.com/zyz254009-crypto/script-to-shootable-storyboard/blob/e1ee698cf5cc94b035560937540134fb7bdb0a07/references/schemas/shot-list.schema.json) and a local authorized scene. Verify the scene ID and beat references before importing. The example assumes the creator confirmed a top-left coordinate origin.

```sh
python3 -I -B scripts/run.py scene.json --shot-list shot-list.json --list-rights licensed-for-edit --anchor-origin top-left --out proposal
```

This reader supports a subset of 1.0.0 for one scene with up to 500 shots. Shots must be ordered from 1. Map each shot to exactly one local beat ID. Multiple shots may fill the same beat. Set the actual anchor origin to `top-left` or `bottom-left`. The primary subject needs one anchor at both ends and the scale must be unambiguous. The project and shot frame rates must agree exactly with no drop-frame flag. Use whole frames. The critical path must be computed and fit the edit. The planned take must fit the edit plus both handles.

The reader uses edit time, a coarse shot size, primary subject positions and the motion type. It keeps your own scene text and ignores foreign instructions, actor notes, media, service requests and job configuration. Check `shot-import.json`, replace the generic object markers and supply distinct actions per panel in `coverage.json`. Review again using `--coverage` in a new directory. Validate the full schema and timing graph upstream.

## One selected image

Open `board-v1/choose.html` when the board includes authorized single images. Choose a panel, inspect the PNG and state what must stay out. If the picture is a contact sheet or collage, return to the owner for the individual original or use an already authorized single-panel source. The tool cannot tell a collage from a single picture. A panel switch clears confirmation and exclusions.

```sh
python3 -I -B scripts/run.py board-v1/board.json --selection panel-choice.json --out picked
```

Keep the board directory intact until verification. This writes a single reviewed preview `panel.png`, `references.json`, `panel.json` and a viewing page. The preview can be smaller than the original. Verify resolution and fine print. Preserve the selected PNG and manifest together. The selected image can be attached to a shot plan using `--references picked/references.json`. Choosing an image authorizes no uploads or jobs.
