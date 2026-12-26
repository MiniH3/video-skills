# 10 · Cut three useful pieces out of an unboxing

[中文](#中文) · [Edit the timing sheet](sheets/10.csv) · [Find the source frames](../guides/breakdown.md) · [Trim an interval](../guides/finish.md#trim)

**[Related shoot · Buckle to full shoe](../examples/make.md#detail)** · **[实拍参考 · 从鞋扣拉到全鞋](../examples/make.zh-CN.md#detail)** · $0.075 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。

**Worked plan · 10 s · 24 fps**

Start with a single continuous overhead recording at 24 fps. In this worked edit the three source ranges are [48,120), [312,408) and [624,696). Confirm box contents, assembly and actual size each make sense when played independently.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–71 | List what came in the box | Keep all supplied parts visible. Exclude optional accessories. |
| B · 72–167 | Fit the stand into its socket | Retain the actual contact and the final seated position. |
| C · 168–239 | Show the assembled item beside a ruler | Keep the ruler plane aligned. State the unit. |

For every cut preserve a moment before contact and a readable result. If a claim needs something outside the shot, qualify it or leave it out. A loose accessory lying on the table cannot establish what the buyer receives.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 10 --out work/review-10
```

Open `work/review-10/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-10).

## 中文

**10 · 开箱片拆成三段独立证据**　剪辑练习 · 10 s · 24 fps

[改时间表](sheets/10.csv) · [找原片帧号](../guides/breakdown.md#中文) · [截取区间](../guides/finish.md#trim)

拿一段每秒 24 帧的连续俯拍。例子按源片 [48,120)、[312,408)、[624,696) 取三段。盒内有哪些、怎样装、实际多大，分开播放都要能看懂。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–71 | 拍清盒内清单 | 配件拍全，选配件不算标配。 |
| B · 72–167 | 把支架插进底座 | 保留插入瞬间和装到底的状态。 |
| C · 168–239 | 组装后紧邻直尺拍摄 | 直尺与被量部位在同一平面，注明单位。 |

每一段都留接触前一刻和看得清的结果。需要镜外依据的卖点要限定或删除。仅凭桌上放着一个配件，不能说买家一定能收到。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 10 --language zh --out work/zh-review-10
```

打开 `work/zh-review-10/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-10)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-10) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
