# Slot formats and decisions

The optional timing importer accepts the documented [ReelBench structure](https://github.com/eternityspring/reelbench-skills/blob/8d8444894524c9beedbf8815dab517afb3ce3cbe/skills/video-shots/references/schema.md#L19-L36). It checks the list identity fields, a positive duration, contiguous intervals, the redundant seconds field and ordered shot IDs. It does not validate upstream detection, motion measurements or narrative judgments. Keep those checks in the source tool.

Set the new rate explicitly, for instance `--target-fps 30000/1001`. A displayed frame rate such as 23.98 cannot establish the original rational time base. Each absolute end time is mapped once to the nearest target frame. Ties go to the later frame. This limits error relative to the supplied times to half a target frame at each cut. The original frame timing remains unknown. A zero-frame result, a gap or overlap, or an inconsistent duration requires a new decision. The output stays reference-only.

An original rhythm needs no video decoder. Run `python3 -I -B scripts/run.py --rhythm rhythm.json --out route`. The local JSON could contain the following two intervals.

```json
{
  "schema": "vs/rhythm-1",
  "rights": "owned",
  "fps": "24",
  "shots": [
    {"id": "A", "frames": 24, "role": "Establish an unlit harbor"},
    {"id": "B", "frames": 48, "role": "A lamp answers from a boat"}
  ]
}
```

Copy the generated brief. Keep `basis` exactly as generated. Set a title, new goal, one or more locks and an assignment per generated ID. For instance, a row using an owned take could be written this way.

```json
{
  "id": "B",
  "action": "replace",
  "change": "Use our own pilot light",
  "keep": ["Two flashes"],
  "file": "boat.mkv",
  "rights": "owned",
  "in": 0
}
```

`in` is zero-based. Omit it to require the exact duration. Supply it explicitly only to select a known interval in a longer take. Media paths are relative to the brief directory and may not escape it. `keep` needs editable original footage. Use `--assemble` for authorized footage with its own soundtrack, or `--new-cut` for a cut made exclusively from new pictures.

Use an explicit change reason for `missing`, `reshoot` and `generate`. A hypothetical generated duration excludes provider rounding and cannot be used as a quote. This local workflow has no service client. For an existing clip, match cadence, dimensions, color tags and 8-bit planar YUV format. Preserve the user's original files and report the need for a separate conform when inputs differ.

## Fresh cuts, separate sound and action marks

A `--new-cut` run accepts a `--rhythm` or a confirmed `--sheet` without the original video. Use a local editable take in every slot. All takes need the same resolution, frame rate, planar 8-bit pixel format and compatible color tags. Take audio is never selected. Default to silent output. For new audio supply `--soundtrack music.wav --soundtrack-rights owned` or `licensed-for-edit` as applicable. Use a mono or stereo integer PCM WAV at 44.1 or 48 kHz, 16, 24 or 32 bit. Its sample duration must equal the full cut. A mismatch of one sample stops assembly.

Open `motion.html` after `--mark-actions` or fill the generated `landmarks.template.json`. The optional page writes small stills for **every** frame in each distinct replacement file. Prefer a short take. A valid point in a `vs/landmarks-1` take can look like this.

```json
{"label": "First contact", "expected": 54, "take_frame": 55, "tolerance": 0}
```

`expected` is the zero-based frame in the complete timeline. `take_frame` is the zero-based frame counted from the start of the full take. A mark appearing at frame 55 in an uncut 97-frame take lands on frame 54 in a 96-frame output when the first included frame is 1 and the shot starts at zero. A trimmed-out mark always fails. Keep the generated shot IDs, asset identities and order. A take with no observed event can have `"points": []`. Omit `--landmarks` if every event is unobserved.

With `--landmarks`, a plan-only run reports mismatches in `timing.json`. It intersects the permitted in-points for each observed event and suggests the nearest feasible one. Disjoint intervals require a different edit or take. The tool does not shift the cut automatically. A mismatched mark blocks both assembly modes. Re-check adjacent frames and take edges even when the numbers align.

Use `review/fresh-cut.json` to verify the supplied frame ranges and the decoded PCM record. The viewing copy is lossy. The recorded identity check prevents accidentally selecting the complete original file in a sheet-based fresh cut. Transcodes and renamed content need independent provenance checks. A file hash cannot establish ownership or identify a character.
