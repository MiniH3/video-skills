# 03 · Change the hook, protect the proof

[中文](#中文) · [Edit the timing sheet](sheets/03.csv) · [Protect the body](../skills/ad-hook-swap/SKILL.md) · [Try two openings](../guides/hook.md)

**[Related shoot · Change the first 3s](../examples/make.md#opening)** · **[实拍参考 · 只换前三秒](../examples/make.zh-CN.md#opening)** · $0.060 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。

**Worked plan · 11 s · 24 fps**

Compare two three-second openings for the same bag demonstration. A starts on a zipper that won't close. B starts on the folded pouch. Use two pieces of cleared footage with identical duration. The demonstration and final offer are fixed.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–71 | A packed bag fails to close | For B use the same length and start on the folded pouch. |
| B · 72–215 | A hand folds the pouch and closes the bag | Both cuts return to the same source frame 360. |
| C · 216–263 | Read the item name | Keep the same offer, disclosures, voice and final frame. |

Both versions have to reach the same source frame with the same soundtrack. Compare from frame 72 to the end. Do not shorten a pause in one version just to make it feel faster. If you also change the CTA, you have a different experiment.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 03 --out work/review-03
```

Open `work/review-03/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-03).

## 中文

**03 · 换开头，正文一帧不动**　剪辑练习 · 11 s · 24 fps

[改时间表](sheets/03.csv) · [保护正文](../skills/ad-hook-swap/references/guide.zh.md) · [做两版开头](../guides/hook.md)

同一条收纳袋演示做两个三秒开头。A 从拉不上拉链开始，B 从折好的小袋开始。只用有权剪辑的片段。两版同长，演示和结尾优惠都固定。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–71 | 装满的包拉不上拉链 | B 版同样时长，从折好的小袋开始。 |
| B · 72–215 | 手把小袋折好，再拉好包 | 两版都从源片第 360 帧接入正文。 |
| C · 216–263 | 看清商品名称 | 保留同一优惠说明、披露、口播和尾帧。 |

第 72 帧起，两版接同一个原片画面和同一条声轨。一直比到最后。不能为追节奏只给一版剪掉口播空档。若连行动提示也换了，就另记一组实验。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 03 --language zh --out work/zh-review-03
```

打开 `work/zh-review-03/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-03)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-03) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
