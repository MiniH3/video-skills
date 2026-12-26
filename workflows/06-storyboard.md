# 06 · Turn four panels into independent shots

[中文](#中文) · [Edit the timing sheet](sheets/06.csv) · [Separate picture and voice](../examples/mitten/README.md) · [Check individual shots](../guides/storyboard.md)

**[Related shoot · Two people from frame one](../examples/make.md#dialogue)** · **[实拍参考 · 开场两人同框](../examples/make.zh-CN.md#dialogue)** · $0.150 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。

**Worked plan · 12 s · 24 fps**

Start from a script or four images you may use. Number them in reading order and give each a duration. Label the offscreen speaker independently. For a grid, identify the single intended panel before supplying an image as a reference.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–47 | Wide shot of a stopped dryer | Keep the curtain in the right background. |
| B · 48–119 | Nell lifts a red mitten | The speaker stays off screen. Show only Nell. |
| C · 120–191 | Close on the same hand turning the mitten | Check wrist direction and which side of the cuff is visible. |
| D · 192–287 | A small paper star slips onto the counter | Check the first reveal and look for stray grid lines or notes. |

Open the four-shot exercise and check the cast file. Nell should be visible and silent in B. Ivo speaks offscreen from frame 60 up to but excluding 96. If the only actor in a panel is made to speak, correct the speaker binding before another take. Check for grid lines even when positioning is correct.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 06 --out work/review-06
python3 -ISB examples/mitten/build.py --out work/mitten-board
```

Open `work/review-06/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-06).

## 中文

**06 · 四格分镜，分别交镜头**　剪辑练习 · 12 s · 24 fps

[改时间表](sheets/06.csv) · [分开人物和声音](../examples/mitten/README.md#中文) · [拆成单镜](../guides/storyboard.md#中文)

从剧本或四张授权图开始，按阅读顺序编号并给每格定时。画外说话人另记。遇到多格图，先选出本镜需要的单格再给参考。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–47 | 全景，烘干机停稳 | 帘子在右后方。 |
| B · 48–119 | 中景，小宁拎起红手套 | 说话者在画外，画面只见小宁。 |
| C · 120–191 | 近景，同一只手翻出手套内里 | 核手腕方向和袖口露出的那一边。 |
| D · 192–287 | 特写，一颗纸星星滑到柜台上 | 核首次露出时点，找格线与标注穿帮。 |

打开四镜练习的演员表。B 镜小宁出镜但不说话，阿禾在画外从第 60 帧说到第 96 帧之前。若自动让唯一可见的人开口，先改说话人绑定。站位对了也要找格线穿帮。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 06 --language zh --out work/zh-review-06
python3 -ISB examples/mitten/build.py --language zh --out work/zh-mitten-board
```

打开 `work/zh-review-06/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-06)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-06) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
