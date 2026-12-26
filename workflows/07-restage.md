# 07 · Keep the beat, replace the gesture

[中文](#中文) · [Edit the timing sheet](sheets/07.csv) · [Plan with timing alone](../skills/video-remake/SKILL.md) · [From one clip to an episode](../guides/remake.md)

**[Related shoot · A rover crests a dune](../examples/make.md#race)** · **[实拍参考 · 纸板车冲上沙丘](../examples/make.zh-CN.md#race)** · $0.072 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。 Generated concept only. 生成概念片不能替代实机录屏。

**Worked plan · 5 s · 24 fps**

Describe the reference as timing alone. For this original restaging, the beat is setup, release, reveal. A closed notebook and a leaf replace the reference objects. Use new images, action and sound. Treat the three rows as separate slots.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–23 | A closed notebook rests on the desk | Match only the one-second setup. Use new materials. |
| B · 24–71 | Release the elastic strap | The strap clears the corner at frame 60. |
| C · 72–119 | A pressed leaf becomes visible | First reveal at frame 72. No copied label, picture or sound. |

Confirm the first and last action frame for each slot. A five-second cut can still fail if the strap stays on past the reveal. If the only material you have is a reference, request a breakdown first. A timing map alone is ready to review but cannot supply missing pictures.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 07 --out work/review-07
python3 -ISB skills/video-remake/scripts/run.py --rhythm work/review-07/rhythm.json --out work/leaf-plan
```

Open `work/review-07/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-07). Open `work/leaf-plan/brief.json` and decide what to reshoot for each slot.

## 中文

**07 · 保留节奏，重拍动作**　剪辑练习 · 5 s · 24 fps

[改时间表](sheets/07.csv) · [只用节奏做计划](../skills/video-remake/references/guide.zh.md) · [从一段做到一集](../guides/remake.md#中文)

把参考片抽成时间关系。这里重新设计成铺垫、松开、揭晓，用合上的笔记本和树叶替代原道具。画面、动作和声音都另做。三行对应三个拍摄位置。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–23 | 桌上放着合上的笔记本 | 只借一秒铺垫，用新道具。 |
| B · 24–71 | 松开笔记本束带 | 第 60 帧束带离开书角。 |
| C · 72–119 | 一片压干的树叶露出来 | 第 72 帧才揭晓，不带参考片标签、画面和声音。 |

逐段确认动作首尾帧。总长正好五秒，若树叶露出时束带还没松，节奏仍然错。只有参考片就先拉片。只有时序计划还得另备画面。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 07 --language zh --out work/zh-review-07
python3 -ISB skills/video-remake/scripts/run.py --rhythm work/zh-review-07/rhythm.json --language zh --out work/zh-leaf-plan
```

打开 `work/zh-review-07/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-07)。打开 `work/zh-leaf-plan/brief.json`，逐段定下要重拍什么。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-07) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
