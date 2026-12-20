# 19 · Make two clips without dropping the condition

[中文](#中文) · [Edit the timing sheet](sheets/19.csv) · [Trim each answer](../guides/finish.md#trim) · [Check caption timing](../guides/finish.md#captions)

**Worked plan · 16 s · 24 fps**

Use a cleared interview and a speaker-labeled transcript. Mark the end of each question and preserve all conditions in its answer. The edit below is a review reel with two independent eight-second sections. Split at output frame 192 for delivery and reset the second clip’s captions to zero.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–71 | Ask when the studio is open | Clip A starts here. Retain the question subject. |
| B · 72–191 | Only on weekends, by appointment | Keep both restrictions with the answer. |
| C · 192–263 | Ask what visitors should bring | Clip B starts here. Check the active speaker after the cut. |
| D · 264–383 | Bring a sketch, on paper or on your phone | Keep both accepted formats in the caption. |

The first clip must say both “weekends” and “by appointment.” The second accepts a paper sketch or a phone image. Check those four facts against the uncut recording. If the edit leaves an ambiguous “it,” restore enough of the question for the viewer to know what it refers to.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 19 --out work/review-19
```

Open `work/review-19/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-19).

## 中文

**19 · 访谈拆两条，别剪掉前提**　剪辑练习 · 16 s · 24 fps

[改时间表](sheets/19.csv) · [分开截取](../guides/finish.md#trim) · [核字幕时点](../guides/finish.md#captions)

用获授权的访谈和标明说话人的逐字稿。先标每个问题的结尾，再保留回答的限定条件。下表是两条各八秒的审片串联版。交付时从输出第 192 帧拆开，第二条字幕重新从零计时。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–71 | 问工作室何时开放 | A 条从这里开始，保留问题主体。 |
| B · 72–191 | 只在周末，且需要预约 | 回答同时保留两个限制。 |
| C · 192–263 | 问来访需要带什么 | B 条从这里开始，检查切镜后的说话人。 |
| D · 264–383 | 带一张草图，纸质和手机都可以 | 字幕保留两种可接受形式。 |

第一条必须同时说清“周末”和“需预约”。第二条允许纸质草图或手机图片。对着完整录音核四个事实。剪完只剩指代不清的“它”，就把问题补回到听得懂为止。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 19 --language zh --out work/zh-review-19
```

打开 `work/zh-review-19/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-19)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-19) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
