# 09 · A twist lid cannot pop open

[中文](#中文) · [Edit the timing sheet](sheets/09.csv) · [Review the failed board](../examples/field-test/review.md) · [Item photo and reference](../guides/product-swap.md)

**[Related shoot · Two products, one setup](../examples/make.md#splash)** · **[实拍参考 · 两款鞋，同一拍法](../examples/make.zh-CN.md#splash)** · $0.180 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。 This uses separate photos. 这是两次独立试拍。

**Worked plan · 10 s · 24 fps**

Gather the authorized reference, a photo of your actual item and proof of how the lid opens. If you have no item photo, pause before inventing details. If you have only the photo, start a single product shot. This worksheet is for a twist cap. A reference with a button is useful for timing only.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–47 | Show the new lid closed | Verify the cap type and where the hand grips it. |
| B · 48–143 | Turn the lid before lifting it | Stop if a push button, a click or the old line survives. |
| C · 144–191 | Show the exposed threads | Use the actual product for the mechanical proof. |
| D · 192–239 | Put the cap beside the cup | Show only this model. No unverified leakproof claim. |

Run the shot, story and asset analyses together if you plan to adapt. Replace the old control in the object card, story beat, camera action and line. Search for “press” and listen for the old click. Price to the storyboard first, then to the first 10 seconds. Review that segment before the rest.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 09 --out work/review-09
```

Open `work/review-09/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-09).

## 中文

**09 · 旋盖杯不能一按就开**　剪辑练习 · 10 s · 24 fps

[改时间表](sheets/09.csv) · [看分镜被退回的原因](../examples/field-test/review.md#中文) · [自家图加参考片换品](../guides/product-swap.md#中文)

准备授权参考片、自家商品图和开盖动作证据。缺商品图就先补图，别猜结构。只有照片就先做单图。这份表以旋盖为例，按键杯参考片只能借节奏。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–47 | 展示新杯闭合的旋盖 | 核盖型与手的握持位置。 |
| B · 48–143 | 先旋转再提起杯盖 | 残留按键、咔嗒声或旧口播就退回。 |
| C · 144–191 | 看见杯口螺纹 | 机械结构需要实物佐证。 |
| D · 192–239 | 把盖子放在杯子旁边 | 只展示这款杯子，不增加未经验证的防漏结论。 |

准备改编时一次取镜头、剧情、资产。道具卡、节拍、分镜动作、口播里都要改掉旧开关。再搜“按”，听有没有旧咔嗒声。先算到分镜，再算到首段 10 秒。验过这一段再继续。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 09 --language zh --out work/zh-review-09
```

打开 `work/zh-review-09/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-09)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-09) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
