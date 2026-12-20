# 21 · Explain why one keeper costs two attempts

[中文](#中文) · [Edit the timing sheet](sheets/21.csv) · [Audit the recorded spend](../examples/field-test/README.md) · [Estimate your next try](../guides/cost.md)

**Worked story with recorded charges · 8 s · 24 fps**

Work from the [two lamp attempts](../examples/field-test/takes.csv). Their recorded generation charges were $0.060 each. Count one usable picture after review. Keep the original music issue in the caption and exclude unrelated tool charges from this narrowly defined example.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–47 | One attempt costs six cents in this example | Write the price source, date and tier beside the value. |
| B · 48–119 | Show both the rejected and retained attempt | Add both charges. Count only one retained picture. |
| C · 120–191 | Divide twelve cents by one retained picture | If none are usable, show spend only and omit the ratio. |

Reveal both attempts before dividing. The result is $0.120 per retained picture in this pair. If neither passes the brief, show $0.120 spent and zero kept. Do not divide by zero or present this observation as a forecast for the next job.

From the [repository root](../examples/README.md#local) with Python 3.10+, FFmpeg and ffprobe. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 21 --out work/review-21
python3 -ISB examples/field-test/verify.py
```

Open `work/review-21/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-21). The second command checks the six delivered files and the recorded amounts in the table.

## 中文

**21 · 讲清一次采用为什么要算两次尝试**　按真实扣费写的示例 · 8 s · 24 fps

[改时间表](sheets/21.csv) · [核案例费用](../examples/field-test/README.zh-CN.md) · [估下一次](../guides/cost.md#中文)

取[露营灯两次试片](../examples/field-test/takes.csv)，每次实际生成费 0.060 美元。审过后只留一条画面。字幕注明原有多余配乐。这次只讲这两笔生成费，不混入其他工具开销。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–47 | 本例一次试拍六美分 | 标明价格来源、日期和档位。 |
| B · 48–119 | 列出退回与留下的两次 | 两次扣费都加上，只数一次留下的画面。 |
| C · 120–191 | 十二美分除以一条留用画面 | 若一条也没留，只显示开支，不做除法。 |

先亮出两次尝试，再做除法。这一组每留用一条画面花 0.120 美元。若两条都没过，只写“支出 0.120 美元，留用 0 条”。不能除以零，也不能据此预言下一单成本。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本，备好 FFmpeg 和 ffprobe。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 21 --language zh --out work/zh-review-21
python3 -ISB examples/field-test/verify.py
```

打开 `work/zh-review-21/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-21)。第二条命令核对六个文件及表内费用。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-21) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
