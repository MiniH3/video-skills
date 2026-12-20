# 23 · Replace one line without shifting the next

[中文](#中文) · [Edit the timing sheet](sheets/23.csv) · [Choose an audio editor](../catalog/dubbing.md) · [Align and check subtitles](../guides/finish.md#captions)

**Worked plan · 8 s · 24 fps**

Use a consenting speaker, the original dialogue stem and the corrected line. Preserve music and room tone on separate tracks. The slot is [48,120) at 24 fps. At 48 kHz that gives 144,000 audio samples per channel. Align the first consonant and final breath by ear.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–47 | Keep the lead-in untouched | Check the breath and the room tone up to frame 48. |
| B · 48–119 | Read the corrected sentence | Allow 3 seconds. Keep music on a separate track. |
| C · 120–191 | Resume the next speaker | Check frame 120 and the next visible mouth movement. |

Compare background noise, timing and the next visible lip closure. If a natural read does not fit, shorten the wording with approval or widen the edit. Update captions and review the full exchange. This sheet only marks the interval. Use an audio editor for the actual repair.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 23 --out work/review-23
```

Open `work/review-23/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-23).

## 中文

**23 · 只换一句配音，下一句不移位**　剪辑练习 · 8 s · 24 fps

[改时间表](sheets/23.csv) · [挑音频工具](../catalog/dubbing.md) · [对齐和核字幕](../guides/finish.md#captions)

取得说话人同意，准备原对白分轨和改正的一句。音乐与环境底声另轨保留。每秒 24 帧时，窗口为 [48,120)，在 48 kHz 下每声道是 144,000 个采样点。靠听觉对齐首音和尾部呼吸。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–47 | 保留上句结尾 | 核对第 48 帧前的呼吸和底噪。 |
| B · 48–119 | 重新读出改正后的一句 | 留出三秒，音乐另轨保留。 |
| C · 120–191 | 接回下一位说话人 | 核第 120 帧和下一次可见的口型。 |

核底噪、节奏和下一次能看见的闭口。自然语速读不完就经同意改短文字，或放宽替换范围。修订字幕，连听上下句。这张表只标区间，真正的修音用音频编辑器完成。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 23 --language zh --out work/zh-review-23
```

打开 `work/zh-review-23/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-23)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-23) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
