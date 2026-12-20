# 17 · Test two openings against one match

[中文](#中文) · [Edit the timing sheet](sheets/17.csv) · [Set the fixed portion](../guides/hook.md) · [Compare the two openings](../skills/ad-hook-swap/SKILL.md)

**Worked plan · 12 s · 24 fps**

Keep one match, one audience and one call to action. A begins with a route choice. For B, copy this sheet, change the first source to a replay from that match and mark the replay in the picture. Give both intros exactly 48 frames.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–47 | Open on the player's choice of lane | For B show the close finish as a replay of this match. |
| B · 48–239 | Show the run from the lane change | Use the exact same 192 frames of gameplay for both variants. |
| C · 240–287 | Show the same invitation | Keep audio, disclosure text and CTA identical. |

Compare the 192 frames of play and 48 frames of the end card after the hook. Keep disclosure, mix and captions identical there. A mismatch in that region gives you two different ads. Without a measured audience result there is no winning version.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 17 --out work/review-17
```

Open `work/review-17/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-17).

## 中文

**17 · 同场对局换两个开头**　剪辑练习 · 12 s · 24 fps

[改时间表](sheets/17.csv) · [锁定实机段](../guides/hook.md) · [比较开头](../skills/ad-hook-swap/references/guide.zh.md)

同一场对局、同一受众、同一句行动提示。A 从选路开始。B 复制这张表，首段换成同场回放，在画面上标“回放”。两个开头各占 48 帧。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–47 | 从玩家选路起笔 | B 版用同场冲线回放并标明回放。 |
| B · 48–239 | 从变道开始展示这次操作 | 两版正文用同一段 192 帧实机画面。 |
| C · 240–287 | 同一张邀请卡 | 声轨、披露和行动提示一致。 |

从开头之后开始比较，核完 192 帧实机和 48 帧尾卡。披露文字、混音和字幕在这里要一致。若不同就成了两条不同的广告。没拿到真实受众结果前不评胜负。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 17 --language zh --out work/zh-review-17
```

打开 `work/zh-review-17/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-17)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-17) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
