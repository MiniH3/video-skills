# Field notes · 实测与研究

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [Project index](../catalog/README.md)

- [What counts as a product video? · 商家与软件团队怎么选](product-video.md)<br>
  129 promo entries, recategorized by their main input and example.
- [Product photos and listings · 商品图和商品页](../catalog/product.md#photos-and-listings)<br>
  Compare nine projects by their starting material. The last section of the recount lists their weekly figures.
- [Which tasks need new footage? · 哪些交付需要新镜头](survey.md)<br>
  A snapshot of 287 projects, with a reproducible comparison of selected workflows.
- [Can you catch a one-frame slip? · 多改一帧如何发现](../examples/one-shot/README.md)<br>
  A local test with synthetic footage, an expected edit and an intentional error.

## Reproduce the counts · 复算

With Python 3, run the following command from the repository root. The script uses the standard library and the two included CSVs. No network access is needed.

```sh
python3 research/recount.py
```

[Source](recount.py) · [Project data](../catalog/projects.csv) · [Promo data](data/product-video.csv) · [Corrections](../CONTRIBUTING.md)

两张表取样条件不同，有重叠。脚本只用本仓库数据，逐仓加总四周新增星标后再按具体交付计算中位数。已纳入类别的项目仍需自行评估许可、费用与适用性。
