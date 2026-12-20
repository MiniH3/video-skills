# Beat contract

`basis` binds the edit to the supplied source. Keep its generated value. A text source uses T001, T002 and later paragraph IDs. A structured source keeps its slot IDs.

A short beat could look like the following example.

```json
{
  "id": "B2",
  "from": ["T001", "T003"],
  "reason": "Bring the signal and the letter into one close-up",
  "frames": 48,
  "location": "Pier",
  "on_screen": "A lamp reveals the red seal.",
  "sound": "A buoy rings once.",
  "dialogue": "",
  "entry": {"lamp": "off"},
  "exit": {"lamp": "on"},
  "assets": ["Letter", "Lamp"]
}
```

Use `from: []` for new writing with its reason. Include at least one traceable source unit. List unused units in `omitted` with `id` and `reason`. Units may appear in multiple beats. The `locked_text` list holds exact phrases that must be present both in the source and in a linked beat's visible action or dialogue. Human review is still required for meaning, permission, factual accuracy and translations.

Use whole frames and a rational frame rate such as `30000/1001`. Set `total_frames` explicitly. For one line starting at the beat boundary, use `dialogue` and optionally `voice_frames`. Supply a length only after timing a read or measuring a recording. Without a measurement, the cue spans the beat as a draft.

## Multiple speakers or delayed delivery

For a 48-frame beat with a gap, omit `dialogue` and `voice_frames` and include this field.

```json
{"turns":[
  {"speaker":"Courier","text":"Wait!","start":4,"end":16,"timing":"draft"},
  {"speaker":"Pilot","text":"I see you.","start":22,"end":46,"timing":"draft"}
]}
```

Use frame offsets from the start of the beat. The first cue covers frames 4 through 15. Frame 16 is silent. Use `measured` only for timed material. Keep the turns ordered in one lane. For overlapping voices use separate audio tracks in an editor. A turn may continue across a panel cut inside its beat. If it runs past the end of a beat, revise the beat or split the line explicitly.

During review, follow the source IDs in `mapping.csv`. Compare `wording.csv` with the original for protected phrases. If present, `dialogue.csv` uses absolute frames and `dialogue-draft.srt` rounds them to milliseconds. Confirm the final wording and timing against the actual performance.

## Cast and read-through

A beat may declare `cast` when its people are known. Use each name consistently. `visible` lists everyone visible anywhere in this beat, `offscreen` names the people present only off screen, and `mentioned` is reserved for people referred to but never present. List names once per beat. An empty `visible` explicitly describes an insert or empty view. Use named `turns` when a cast is present. Each speaker must be in the first two groups.

```json
{"cast":{"visible":["Courier"],"offscreen":["Pilot"],"mentioned":["Sender"]}}
```

This is a field to add to the beat, alongside the earlier `turns` example. Names are matched exactly. Verify `cast.csv` against the script. Without a cast, a speaker's visibility remains unknown.

Open `scene-v1/read-through.html`. Time each complete line with the stopwatch or enter whole milliseconds. The page does not record voices. One cue gets one timing even when a cut falls inside the line. The download holds only the revision identifier, line IDs, durations and methods.

```sh
python3 -I -B scripts/run.py scene.txt --rights owned --brief rewrite.json --read-through read-through.json --out scene-timed
```

For local recordings, copy `read-through.template.json` next to the WAV files and keep its `basis`. Replace the entry for a recorded line with an object like the one below, using an actual line ID and correct rights.

```json
{"id":"B2-01","wav":"takes/line-01.wav","rights":"owned"}
```

Use one authorized PCM WAV per complete line. Basic RIFF only, integer PCM, one or two channels, 8–192 kHz, 8/16/24/32 bits, at most 64 MiB and 5 minutes per line. Include intended pauses. Remove unrelated pre-roll explicitly. Silence is included in elapsed time. Fully digitally silent samples are rejected. The tool records a digest and counts, without copying the recording.

Manual and stopwatch values can range from 1 to 300000 ms. Leave unmeasured lines blank. A file passed to `--read-through` needs at least one timing. The comparison uses the exact frame rate, rounding the measured length up to whole frames. A change in script, timing, cast or source requires a new check. A board derived from the same `beats.json` can reuse a timed read after a panel split.

Review `read-report.csv` and `read-report.json`. `fits` checks duration alone. `over` requires a writing or timing decision. `unmeasured` has no new evidence in this check. The original cue timing, draft labels and captions stay intact. Check words, breathing, acting and lip sync separately.
