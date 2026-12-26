# 16 · Show what the player does

[中文](#中文) · [Edit the timing sheet](sheets/16.csv) · [Plan a gameplay trailer](../guides/game.md) · [Connect the clips](../guides/finish.md#join)

**[Related shoot · Two shots, one teaser](../examples/make.md#trailer)** · **[实拍参考 · 两镜剪一条预告](../examples/make.zh-CN.md#trailer)** · $0.210 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。 Generated concept only. 生成概念片不能替代实机录屏。

**Worked plan · 15 s · 24 fps**

Pick a real encounter from a build you have permission to show. The gate closes, the player takes a route, the token counter changes. Keep enough interface to connect the action to the reward. Play at normal speed and verify the advertised platform can do the same thing.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–71 | Notice a gate closing ahead | Keep the player view and the route visible. |
| B · 72–167 | Choose a lane and dash | Preserve the input cue and normal game speed. |
| C · 168–287 | Clear the gate and collect the token | Show the actual outcome and the HUD change. |
| D · 288–359 | Hold on the game title | Only list platforms actually available. |

The first 12 seconds come from one contiguous stretch of gameplay. The title occupies only the last three. This follows [Steam’s advice for the first trailer](https://partner.steamgames.com/doc/store/trailer) to emphasize what the player does. Check any extra cinematic separately and label it accurately.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 16 --out work/review-16
```

Open `work/review-16/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-16).

## 中文

**16 · 商店预告先让人看懂操作**　剪辑练习 · 15 s · 24 fps

[改时间表](sheets/16.csv) · [做实机预告](../guides/game.md) · [连接片段](../guides/finish.md#join)

从获准展示的游戏版本里取一次真实遭遇。闸门合拢，玩家选路，代币数变化。界面留到足以让人看懂操作和奖励的关系。用正常速度，确认所宣传的平台也能完成这次操作。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–71 | 前方闸门正在关闭 | 保留玩家视角和路线。 |
| B · 72–167 | 选择路线并冲刺 | 保留操作反馈和游戏正常速度。 |
| C · 168–287 | 穿过闸门拿到代币 | 展示真实结果和界面数值变化。 |
| D · 288–359 | 停在游戏标题 | 只列实际可用的平台。 |

前十二秒取连续实机，片名只占最后三秒。参考 [Steam 首条预告建议](https://partner.steamgames.com/doc/store/trailer)，优先让观众看懂玩家要做什么。另加演出镜头时单独核查并如实标明。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 16 --language zh --out work/zh-review-16
```

打开 `work/zh-review-16/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-16)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-16) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
