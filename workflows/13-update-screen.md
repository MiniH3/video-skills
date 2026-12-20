# 13 · Replace one obsolete screen in a tutorial

[中文](#中文) · [Edit the timing sheet](sheets/13.csv) · [Plan the pickup](../skills/shot-retake/SKILL.md) · [Test the join](../examples/one-shot/README.md)

**Worked plan · 9 s · 24 fps**

Keep the approved narration, old screencast and a clean recording of the new export menu. Match the project, pointer scale, theme and window size. Use a demo workspace without personal records. Find the first outdated frame and the first unchanged state after it.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–47 | Open a saved project | Keep the selected project and narration in sync. |
| B · 48–143 | Choose the new Export menu item | Verify the recorder shows the new control before the spoken cue. |
| C · 144–215 | Read the unchanged confirmation | If the dialog changed too, extend the replacement to the next stable state. |

Here the replacement runs from source frame 24 to 119. It gets four seconds, between old frames 47 and 144. Listen for “Export” while watching the control appear. If the confirmation window also changed, move the return edit forward. Verify that the old menu is gone from thumbnails and captions too.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 13 --out work/review-13
```

Open `work/review-13/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-13).

## 中文

**13 · 录屏改版，只重录过时那一步**　剪辑练习 · 9 s · 24 fps

[改时间表](sheets/13.csv) · [规划替换段](../skills/shot-retake/references/guide.zh.md) · [核接缝](../examples/one-shot/README.md)

保留通过的旁白、旧教程和新版导出菜单的干净录屏。项目、光标大小、主题和窗口尺寸要一致。用没有私人记录的演示环境，找出第一帧过时画面和后面第一个未变的状态。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–47 | 打开已存项目 | 保持选中项目与原旁白同步。 |
| B · 48–143 | 点击新版导出菜单 | 说到导出前，控件已经露出。 |
| C · 144–215 | 回到未改的确认页 | 弹窗也改了就扩大替换区间，接到下一个稳定状态。 |

这里用新版源片第 24 至 119 帧，接在旧片第 47 帧和第 144 帧之间，正好四秒。听到“导出”时要能看到按钮。确认窗也改了就延后切回，封面和字幕里的旧菜单也要查。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 13 --language zh --out work/zh-review-13
```

打开 `work/zh-review-13/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-13)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-13) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
