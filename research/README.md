# Field notes · 实测与研究

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [Project index](../catalog/README.md)

**[Five opening comparisons](openings.md) · [五组高低播放对照](openings.zh-CN.md)**　[From one move to a MiniH3 shot](../examples/remixes/README.md#research) · [参考动作、实片、剪点与费用](../examples/remixes/README.zh-CN.md#research)

- [Choose a project by task · 24 个任务，先试哪个项目？](selection.md)<br>
  130 practical notes, with [322 source passages](sources.csv). 121 projects overlap with the original 287, and nine are additional. Use [the local selector](choose.py) or download [one HTML file](../catalog/explore.html) for all 24 comparisons. Enter `09` to try the product swap task.

  直接下载[离线目录](../catalog/explore.html) 后在浏览器打开，输入 `09` 试试换品。每个项目有一个检查点，点击项目名可联网核对当时的原文。
- [The storyboard got into the shot · 分镜图为什么自己出镜了](drama.md)<br>
  Five paired episode comparisons, their limits and a [two-take review sheet](drama-check.csv).
- [What makes a take worth keeping? · 真实试片与采用成本](../examples/field-test/README.md)<br>
  Six silent videos, billed costs and a [review that stopped before the next order](../examples/field-test/review.md).
- [What counts as a product video? · 商家与软件团队怎么选](product-video.md)<br>
  129 promo entries, recategorized by their main input and example.
- [Product photos and listings · 商品图和商品页](../catalog/product.md#photos-and-listings)<br>
  Compare nine projects by their starting material. The last section of the recount lists their weekly figures.
- [Which tasks need new footage? · 哪些交付需要新镜头](survey.md)<br>
  A snapshot of 287 projects, with a reproducible comparison of selected workflows.
- [Can you catch a one-frame slip? · 多改一帧如何发现](../examples/one-shot/README.md)<br>
  A local test with synthetic footage, an expected edit and an intentional error.

## Choose a project · 找项目

```sh
python3 -ISB research/choose.py --task 09
python3 -ISB research/choose.py --task 09 --all --zh
python3 -ISB research/choose.py --check
```

Run from a checkout. The first two commands use the same product-swap task. The second includes every match, in Chinese. [Compare the project roles with the worked edit](../workflows/09-swap.md).

在仓库根目录运行。前两条按换品任务选项目，第二条列出全部中文匹配。最后一条核对选型表的关联关系。再看[旋盖杯的动作拆解](../workflows/09-swap.md#中文)。项目文档、我们本地运行过的工具与 MiniH3 实测各自标注。

## Reproduce the counts · 复算

With Python 3, run the following command from the repository root. The script uses the standard library and the two included CSVs. No network access is needed.

```sh
python3 research/recount.py
```

[Source](recount.py) · [Project data](../catalog/projects.csv) · [Promo data](data/product-video.csv) · [Corrections](../CONTRIBUTING.md)

两张表取样条件不同，有重叠。脚本只用本仓库数据，逐仓加总四周新增星标后再按具体交付计算中位数。已纳入类别的项目仍需自行评估许可、费用与适用性。

### Keep the offline notes in sync · 同步离线笔记

After changing the reading list, run `python3 -ISB research/choose.py --browser-data`. Replace the single line beginning with `const taskReading=` in [explore.html](../catalog/explore.html) with its output. Run `python3 -ISB research/choose.py --check` to compare the two copies.

更新项目表后，运行 `python3 -ISB research/choose.py --browser-data`，用输出替换 [explore.html](../catalog/explore.html) 里以 `const taskReading=` 开头的整行。再用 `python3 -ISB research/choose.py --check` 核对。
