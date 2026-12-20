# 22 · Match each sentence with a shot

[中文](#中文) · [Edit the timing sheet](sheets/22.csv) · [Map sentences to beats](../skills/video-adaptation/SKILL.md) · [Add the approved read](../guides/finish.md#voice)

**Worked plan · 10 s · 24 fps**

Record a scratch read before fixing the duration. Use one sentence per visible action. In the overhead shot a square sits on a corner. The left and right corners fold in turn. Make the paper asymmetric with a small dot so a mirrored shot is easy to catch.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–71 | Place the paper square point up | Keep all four corners visible and time the read. |
| B · 72–167 | Fold the left corner to the center | Show the fingers releasing the fold. |
| C · 168–239 | Repeat on the right | Align the subtitle with the right-hand action. |

With narration muted, point to the crease that proves each step. Then listen with eyes closed to catch missing transitions. Retime the sheet to the actual read. Its SRT output holds editor notes. Prepare audience captions from the words that were actually spoken.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 22 --out work/review-22
```

Open `work/review-22/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-22).

## 中文

**22 · 一句旁白配一条可核的画面**　剪辑练习 · 10 s · 24 fps

[改时间表](sheets/22.csv) · [把句子分成节拍](../skills/video-adaptation/references/guide.zh.md) · [加入录音](../guides/finish.md#voice)

定时前先录试读。一句话只讲一个可见动作。俯拍方纸一角向上，再依次折左右两角。给纸的一侧点个小点，镜头意外镜像时就容易发现。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–71 | 把方纸一角朝上放好 | 四个角同时可见，按实读定时。 |
| B · 72–167 | 把左角折到中心 | 手指移开，让人看见折痕。 |
| C · 168–239 | 右边重复一次 | 字幕落在右侧实际操作上。 |

静音看时逐步指出哪条折痕能证明操作做完。再闭眼听一遍，找遗漏的衔接。按实读时长重定表。工具导出的 SRT 是剪辑批注，给观众的字幕请按实际口播另做。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 22 --language zh --out work/zh-review-22
```

打开 `work/zh-review-22/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-22)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-22) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
