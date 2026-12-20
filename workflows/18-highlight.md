# 18 · Keep the cause of the highlight

[中文](#中文) · [Edit the timing sheet](sheets/18.csv) · [Locate the scoring moment](../tools/README.md#inspect) · [Take a shorter excerpt](../guides/finish.md#trim)

**Worked plan · 9 s · 24 fps**

Start at the score change and scrub backward to the last decision that made it possible. Keep the tied score and incoming obstacle visible before the dodge. Remove chat, nicknames, private voices and any music you cannot use.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–71 | Show the tied score and incoming threat | Hide player IDs and chat without covering the score. |
| B · 72–119 | Keep the decisive dodge | Match the action to the clock. Do not use a replay as live play. |
| C · 120–215 | Show the resulting score change | Preserve the update and remove private voice chat. |

The nine seconds run from frame 648 up to 864 in a single capture. Cross-check the match clock before and after the action. If the new score appears later, extend the out-point. A caption claiming a point cannot replace the missing result.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 18 --out work/review-18
```

Open `work/review-18/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-18).

## 中文

**18 · 高光保留关键操作的起因**　剪辑练习 · 9 s · 24 fps

[改时间表](sheets/18.csv) · [找得分时点](../tools/README.md#inspect) · [截取高光](../guides/finish.md#trim)

找到比分变化，再往回拖到促成得分的最后一次判断。闪避前要看见平分和来袭障碍。去掉聊天、昵称、私人语音和没有使用权的音乐。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–71 | 展示平分和来袭的威胁 | 遮住昵称和聊天，不挡比分。 |
| B · 72–119 | 保留决定性闪避 | 对准比赛时钟，回放不当现场。 |
| C · 120–215 | 展示随后变化的比分 | 保留分数更新，去掉私人语音。 |

九秒取同一段录制的 [648,864)。用比赛时钟核对动作前后。如果新比分更晚才出现，就把出点后移。缺了结果不能靠一行“得分”字幕补证据。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 18 --language zh --out work/zh-review-18
```

打开 `work/zh-review-18/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-18)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-18) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
