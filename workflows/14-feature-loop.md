# 14 · Make a feature demo loop cleanly

[中文](#中文) · [Edit the timing sheet](sheets/14.csv) · [Choose the loop point](../guides/launch.md) · [Inspect boundary frames](../tools/README.md#inspect)

**Worked plan · 6 s · 24 fps**

Record one session that starts and ends with the full list. Click the filter once, leave the narrowed result on screen long enough to read, then clear it. Capture a real change in count. Let scroll inertia settle before setting the last frame.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–35 | Show an unfiltered list | Keep the starting scroll and cursor positions. |
| B · 36–95 | Filter to open items | The count and list change in the same recording. |
| C · 96–143 | Clear the filter and return | Compare the last visible state with frame 0. Remove duplicate holds. |

Play the six-second edit three times without a gap. Compare the last frame to the first for cursor, row order, scroll position and focus ring. If the list reorders on reload, reset within the same view. A duplicated pause can look like a dropped frame at every loop.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 14 --out work/review-14
```

Open `work/review-14/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-14).

## 中文

**14 · 一次操作，做成能循环的演示**　剪辑练习 · 6 s · 24 fps

[改时间表](sheets/14.csv) · [选择循环点](../guides/launch.md) · [核首尾帧](../tools/README.md#inspect)

录一段从完整清单出发、最终回到完整清单的操作。点一次筛选，留下读结果的时间，再清空。数量要真的改变。等滚动停稳再定尾帧。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–35 | 显示未筛选的列表 | 记住起始滚动位置和光标位置。 |
| B · 36–95 | 点选仅看待办 | 数量和内容在同一条录屏里变化。 |
| C · 96–143 | 清空筛选并回到原处 | 末帧状态对照首帧，避免重复停顿。 |

六秒的片子连续放三遍。逐项对照首尾的光标、行序、滚动位置和焦点框。刷新会重排就留在同一页复位。两端同时留停顿会让每次循环都像卡了一下。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 14 --language zh --out work/zh-review-14
```

打开 `work/zh-review-14/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-14)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-14) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
