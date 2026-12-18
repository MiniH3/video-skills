# Which workflows need new footage?

[English home](../README.md) · [首页](../README.zh-CN.md) · [研究目录](README.md) · [项目索引](../catalog/README.md) · [数据](../catalog/projects.csv)

A creator cutting a podcast can use existing footage. A director with only a script and a character sheet may still need new shots. We chose one representative delivery path per public repository to make that difference easier to see.

**Sample.** On 15 December 2026 we reviewed a targeted selection from English and Chinese searches and named-project lookups. Across 706 successful queries we saw 19,361 distinct repository names. We selected six sets of 45 projects and added 17, for 287 in total. This favors discoverable repositories. We did not install every project.

**Window.** The [GitHub star history API](https://github.blog/changelog/2026-09-04-new-api-endpoint-provides-privacy-safe-star-history-data/) supplied four weekly buckets starting 15, 22 and 29 November and 6 December 2026. We used projects created before the first bucket. Of 287 repositories, 265 qualified. We left all four counts blank for the 22 others. A zero is an observed zero. Counts cover new stars for the whole repository, without subtracting removals.

| Scope | Selected deliverable | Repositories | Median new stars over four weeks |
| --- | --- | ---: | ---: |
| All formats | Timelines, editing and rendering | 7 | 2,075 |
| All formats | Excerpts from long recordings | 13 | 355 |
| Skills | Animated explainers and lessons | 10 | 92 |
| New footage | Episodes from scripts, characters and boards | 21 | 121 |
| New footage | Commerce videos from product photos or listings | 6 | 29 |
| New footage | Brand ads from photos, listings or briefs | 5 | 5 |

Of 66 repositories that primarily generate new footage and cover the full window, only these three delivery groups have at least five members each. The other rows are illustrative. Stars do not establish quality or user demand. The 66 distinct deliverables across the entire sample and the 66 full-window projects needing new footage are two different counts.

[Reproduce the comparison](README.md) · [Project data](../catalog/projects.csv) · [24 production briefs](../catalog/tasks.md)

## 选视频工具时，先看你还缺不缺画面

**287 repositories, 66 deliverables.** We reviewed one documented workflow per public repository. Of the 265 projects covering all four weeks, 66 primarily generated new shots. Stars measure repository attention. They cannot establish output quality or adoption.

## 从现有素材开始

- **有长访谈，想交两条精彩片段。** 先看[选段与字幕](../catalog/clips.md)。没有新镜头也能交片。
- **拿到参考片，想知道怎么拍。** 先做[镜头表](../guides/breakdown.md)。确认了切点、节奏和允许改编的内容后，再考虑下游工序。
- **有剧本和角色，需要新场景。** 看[短剧与漫剧](../catalog/drama.md)的生成和选片方式。已有接近完成的片子时，试试[只换一镜](../guides/retake.md)。

## 改一个筛选条件，答案就变了

2026-12-15 取样。按一个仓库能交付的代表结果分类，共 66 种。下表只比较样本内至少有 5 个完整仓的组别。指标为这些仓库在同四周内各自新增星标数的中位数，先按仓加总四周，再在组内取中位。

| 范围 | 组别 | 完整仓数 | 中位数 |
| --- | --- | ---: | ---: |
| 全部形式 | 时间线、编辑和渲染 | 7 | 2,075 |
| 全部形式 | 访谈、教程或长节目选段转短片 | 13 | 355 |
| 技能 | 知识、教程和数据动效 | 10 | 92 |
| 主要生成新镜头 | 由剧本、人物与分镜做一集 | 21 | 121 |
| 主要生成新镜头 | 商品图或商品页做销售视频 | 6 | 29 |
| 主要生成新镜头 | 产品照、商品页或创意做品牌广告 | 5 | 5 |

上半部分是选例。主要生成新镜头且达到门槛的只有表中三组。仓库整体关注可能来自别的功能。小组样本和人工标注都有限制，不能据此给视频质量、使用人数或行业需求排名。

## 如何复算

1. 围绕视频任务做中英文关键词检索并核对指定仓。706 条成功查询，去重 19,361 个名称。按交付路径定向取 6 组各 45 仓，再补 17 仓。这是有意选样，热门仓更容易被看到。
2. 每个项目保留原仓名和一个固定提交的说明链接。路径分为现有素材或绘制、生成新镜头、策划分析、混合、通用工具、人像驱动、未能判断。按主要示例归类，未声称所有项目都实际安装运行。
3. 用 [GitHub 匿名星标历史](https://github.blog/changelog/2026-09-04-new-api-endpoint-provides-privacy-safe-star-history-data/) 的 2026-11-15、11-22、11-29、12-06 四个周标签。只比较 11 月 15 日前已创建的 265 仓。另有 20 仓覆盖部分时间，2 仓期后创建，这 22 行的四周列留空。零表示该周没有记录到新增星标。没有扣除撤星。
4. 下载本仓库，在根目录运行下方命令。脚本仅用 Python 标准库读取两份 CSV。可以更改分组或门槛，检查结论如何变化。

```sh
python3 research/recount.py
```

[复算脚本](recount.py) · [287 项数据](../catalog/projects.csv) · [另一批 129 条产品视频标签](product-video.md)
