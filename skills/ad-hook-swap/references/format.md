# Opening delivery manifest · 开头交付清单

Keep `openings.json` and the clips in the same directory. Paths can also refer to a subdirectory. Use different IDs and different opening pictures. All listed files must be available locally and match the approved body. Each must cover exactly the opening duration. For an intentionally longer take, state an explicit zero-based starting frame with `"in": 12` or another measured value.

```json
{
  "schema": "vs/hooks-1",
  "delivery": "edits",
  "include_original": true,
  "items": [
    {"id":"Dial","file":"dial.mp4","rights":"owned","change":"Begin with a detail of the control."},
    {"id":"Letter","file":"letter.mp4","rights":"owned","change":"Open with the letter on the desk."},
    {"id":"Crown","file":"overhead.mp4","rights":"owned","change":"Start above the product."}
  ]
}
```

| `delivery` | `include_original` | Silent openers 独立无声开头 | Full videos 完整片 | Video files 交付文件 |
|---|---|---:|---:|---:|
| `openings` | `false` | 3 | 0 | 3 |
| `edits` | `false` | 0 | 3 | 3 |
| `edits` | `true` | 0 | 4 | 4 |
| `both` | `false` | 3 | 3 | 6 |
| `both` | `true` | 3 | 4 | 7 |

`include_original` counts one full control version. The control is a losslessly verified local master with the original soundtrack if present. It does not add another independent opener. A reference control can appear in the viewer without being included in the file list. Only full versions carry the original sound. Alternative soundtracks are excluded. A shared SRT, if requested with full edits, is counted separately. Confirm distribution permission independently. This command only works locally.

把清单和片段放在同一目录，或使用下级目录中的相对路径。每个 `id` 都不同，`original` 留给原版。候选时长应与片头相同。若素材更长，用 `in` 明确从哪一帧开始，帧号从零算。`rights` 填确有依据的 `owned` 或 `licensed-for-edit`。`change` 描述一项画面变化。正文和原声都沿用原片，候选片的声音不引入。

表格按三个新开头计算。`include_original` 只决定是否交一条原版完整母版。清单只统计无损中间片，网页副本、审片页、原版对照和另存的字幕不计为新创意。预估生成量、实际调用量、素材数、成片数和投放效果各自记录。此模式只用已有素材，服务请求数为零。
