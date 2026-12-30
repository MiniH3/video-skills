# 从一张商品图到一条能用的镜头

[English](CHANGELOG.md) · [中文首页](README.zh-CN.md) · [直接试拍](guides/product-shot.md#中文) · [MiniH3 技能包版本说明](guides/versions.zh-CN.md)

## 12 月 30 日 · 做上架图、复用品牌资料、确认视频费用

[快速上手](START.zh-CN.md)已对齐[视频包 41 与电商包 20](guides/versions.zh-CN.md#v41)。从[商品照片](guides/updates.md#listing-zh)开始，复用[品牌或人物资料](guides/updates.md#brand-zh)，或者[对照广告结果](guides/updates.md#ads-report-zh)。

[直接调 API](guides/api.md#quote)分两步。先同意发送照片来问价，再决定是否设置上限并提交视频。断线保留回执查原单。历史案例保留当时实扣。

<a name="studies"></a>

## 12 月 27 日 · 看片，选一个动作，再用自己的图问价

[17 条英中教程](examples/remixes/lessons/README.zh-CN.md)把用图、要求、实片和实扣放在一起。保留去声原镜，方便找剪点。

[26 条去声实片](examples/remixes/README.zh-CN.md)覆盖 20 个商品方向和 5 种短剧情境。[逐单视频实扣](examples/remixes/receipts.csv)合计 $2.550，含不合预期的镜头。每个案例有参考出处、关键帧、建议剪点和一句可交给 AI 智能体的要求。[五组播放量对照](research/openings.zh-CN.md)说明哪些东西不能据此下结论。

[案例目录](skills/minih3-case/references/recipes.md#studies)现在有 50 个编号。服务端模型和客户端版本是两回事。客户端仍为 0.3.0。用 `list` 查实际加载的版本里有没有 `tide-port`。没有就先征得同意，更新完整的 `minih3-case` 文件夹，再报价。旧任务保留原目录，仍可按原单号取片。

<a name="budget"></a>

## 12 月 27 日 · 同图两种预算，选一侧就能问价

[七组对照](examples/budgets/README.zh-CN.md)分别列出每一版的实扣与两版合计。[拍法目录](skills/minih3-case/references/recipes.md#budget)当时扩充到 24 项，新增 8 个单镜选择。用 `list` 查本机目录。客户端仍为 0.3.0，原来的 16 项编号和行为保持不变。只要 768p 换装选 `jacket-768`，原 `outfit` 仍会拍两版。

<a name="cases"></a>

## 12 月 26 日 · 看中案例，先把每一笔算清楚

[16 个案例](examples/make.zh-CN.md)都有一句可以交给 AI 智能体的请求。[GitHub 案例技能 0.3.0](skills/README.md#case-zh)先查公开价，得到同意后提交 MiniH3 Plus，保留原单、取片并核对实扣。新增[四条实片和逐单对账](examples/first-takes/README.zh-CN.md)、[官方 API 价格对照](guides/price-check.zh-CN.md)。已有的七个本地技能和估价工具可继续单独使用，已有任务仍用原版本取片。视频包和电商包的版本另看[产品说明](guides/versions.zh-CN.md)。

## 12 月 24 日 · 取回原片，保住已有文件

[视频包 40](guides/versions.zh-CN.md#v40) 先检查下载的内容。新增[按原单取片](guides/updates.md#single-file-zh)的说明，告诉你同名时打开哪份文件、断线后先备份什么，以及怎样核对整批成片。

## 12 月 24 日 · 先看一镜要花多少钱，再把成片交给剪辑师

新增[两张分镜图的报价练习](guides/storyboard.md#stills-zh)、[八秒刺猬的剪辑交接](guides/finish.md#handoff-zh)和[取回原片的检查步骤](guides/updates.md#single-file-zh)。这些步骤使用单独安装的[官方视频包 39](guides/versions.zh-CN.md#v39)。

## 12 月 23 日 · 只有 Plus 的密钥也能先查能拍什么

[视频包 38](guides/versions.zh-CN.md#v38) 会列出可用型号、输入要求和 5 秒参考价。[第一条商品片](START.zh-CN.md#check-plus)仍单独确认 Plus。更新了[拉片失败后的处理](guides/workflow.md#resume-analysis)和[成片来源检查](guides/finish.md#中文)。电商包仍为 19，仓库客户端仍为 0.2.1。

## 12 月 23 日 · 提交前核对型号，下载时核对同名文件

[视频包 37、电商包 19](guides/versions.zh-CN.md#v37)更新了第一次使用的步骤。先[查看这把密钥能否使用 Plus](START.zh-CN.md#check-plus)。如果整批取片遇到同名文件，[先看另存路径和退出码](guides/updates.md#fetch-batch-zh)。需要账号或账单帮助时，登录[客服](https://minih3.dev/support)即可，无需把信息贴在公开 Issue。旧单沿用原编号。GitHub 客户端仍为 0.2.1，已有接口的公开单价不变。

## 12 月 23 日 · 单条续取，整批下载

[视频包 36 和电商包 18](guides/versions.zh-CN.md#v36)补了[整批取片](guides/updates.md#fetch-batch-zh)、商品画错时的处理和重做费用。已有接口公开单价不变。

**GitHub 客户端 0.2.1** 在下载中断时保留可核验的片段。在同一目录按原路径重跑[下载命令](tools/README.md)。两笔原单实测都找回了完整影片，没有新增扣费。私有临时文件请勿提交到 Git。用此客户端付费提交时默认附上来源和版本。[关闭方法](START.zh-CN.md#source)

## 12 月 23 日 · 找回没领的镜表

[拉片示例](examples/minih3/README.md#resume)先读已保存的回执。服务返回 `409 breakdown_in_progress` 和原异步任务号时，保留这个编号，由你决定何时领取。仅有发送记录、没有可用编号就停下核账。[看片源限制和费用](guides/updates.md#analysis-zh) · [工具重启后取结果](guides/updates.md#tool-status-zh)。

## 12 月 23 日 · 只算最后一次，会少算多少？

用同一张商品图做[滚筒演示](examples/showcase/README.zh-CN.md#shop)和[广告开头](examples/showcase/README.zh-CN.md#ad)。演示每次实扣 0.06 美元，四次试拍共 0.24 美元。想让观众晚一点看到星星，可以[对照短剧两版的同一帧](examples/showcase/cuts.zh-CN.md)。已有旁白的片子可以[查看加字幕前后](examples/showcase/README.zh-CN.md#creator)。

[九次生成和五笔工具](examples/showcase/takes.csv)共 1.037 美元，另制参考图与人工不在内。案例沿用之前的生成命令。旧试片仍可在[原记录](examples/field-test/README.zh-CN.md)核对。

### 早期的颜色检查

最初的指南提醒大家对照原图检查颜色和标签。后来拿一盏橙色露营灯试了两次。型号两次都能读清，第一条却把外壳拍成了深红。**如果只报一次生成的价钱，你就不知道留下这条画面花了多少。**

[看两次试拍](examples/field-test/README.zh-CN.md) · [核对逐条费用](examples/field-test/takes.csv) · [看每次发布](https://github.com/MiniH3/video-skills/releases)

## 12 月 22 日 · 任务完成了，片子在哪？

本地没看到文件，先按任务号[找原片和已有副本](guides/updates.md#file-zh)，避免重付一笔。批量提交的数字对不上时，[先查哪些行已受理](guides/updates.md#batch-zh)。[视频包 34 和电商包 16](guides/versions.zh-CN.md#v34)还会让 AI 智能体先核对实际加载的包。这次更新的接口和单价都没变。

## 12 月 22 日 · 只有商品链接，要花多少才能试拍？

同一件 1688 商品，有链接就能少搜一页。按公开价，查一张卡再试拍一条 5 秒 Plus 480p 约 0.066 美元。从关键词多搜一页有结果，共约 0.086 美元。已有资料和授权图可只付试拍费。先[核到具体款式](guides/updates.md#shopping-zh)，再[核对每步费用](guides/cost.md#listing-zh)。

[电商包 15 和视频包 31 至 33](guides/versions.zh-CN.md)还补了按国家找参考、[超时查原单](guides/updates.md#retry-zh)和分清商品领取与视频扣款的步骤。这里核过安装、正式文档和公开报价，未逐站付费验收。

## 12 月 20 日 · 我装的版本要不要换？

这次汇总把仓库历史和 [MiniH3 各版变化](guides/versions.zh-CN.md)放在一起。仓库标签 `notes-2026-12-20.2` 标记这份资料的版本。要查 AI 智能体实际用的技能包，请[读它加载的 `VERSION`](START.zh-CN.md#refresh)。如果手里已经有任务号，先[找到原任务](START.zh-CN.md#recover)。

下面按公开提交倒序回看。时间为 2026 年，UTC+8。旧版链接留作对照，今天动手请用[当前指南](guides/README.md)。

## 12 月 20 日 20:41 · 哪条能留？

**同一张灯图，两次各 0.06 美元，留下第二条的画面，生成费合计 0.12 美元。** 第二次写清了背景和正面柔光，颜色更接近原图。两次没有固定随机种子，无法把变化全归给光线。两条原片都有没要的配乐，公开版均已去声。

[当时的实测记录](https://github.com/MiniH3/video-skills/blob/e2bf4b0ec53326367b01e80f10e832759a80f768/examples/field-test/README.zh-CN.md)里有六条试片。下载后用[练习 08](workflows/08-product-photo.md#中文)核对第二次试拍的文件。计划 5 秒、每秒 24 帧，应有 120 帧，文件却有 124 帧。**整条放进时间线，下一镜就会晚 4 帧开始。** 先看报告，再决定剪在哪里。

这一版还把[七个制作技能](skills/README.md#中文)、[九个工具](tools/README.md#中文)和 [24 个练习](workflows/README.md)接到具体镜头上。想借用现有项目，先看[选型依据和限制](research/selection.md)。[查看这次提交](https://github.com/MiniH3/video-skills/commit/e2bf4b0ec53326367b01e80f10e832759a80f768)

## 12 月 20 日 09:42 · 命令在哪儿？

从搜索直接进到商品图指南的人，已经选好了任务。我们把[实际提交命令](https://github.com/MiniH3/video-skills/blob/91dedec02cc361a69a7e81a3d89454cee4821584/guides/product-shot.md)写在这一步，旁边给出开通、限额、估价、下载和断线后查原单的入口。今天可以选[让 AI 智能体做](START.zh-CN.md#agent)、[终端调用](START.zh-CN.md#terminal)或[直接调 API](guides/api.md#中文)。

[查看这次提交](https://github.com/MiniH3/video-skills/commit/91dedec02cc361a69a7e81a3d89454cee4821584) · [当时的发布说明](https://github.com/MiniH3/video-skills/releases/tag/notes-2026-12-20)

## 12 月 20 日 08:49 · 再试一次要多少钱？

[这一版商品图指南](https://github.com/MiniH3/video-skills/blob/5b0541e8d3eb64ee2fbc48b654580ba9fd3ecda5/guides/product-shot.md)开始把一次和两次尝试分开算。我们加了[只读估价](guides/cost.md#中文)，方便在提交前做预算。另一条路线从原创短场景出发，用[四个镜头](examples/mitten/README.md)检查一个动作该在哪一镜揭晓。

[查看这次提交](https://github.com/MiniH3/video-skills/commit/5b0541e8d3eb64ee2fbc48b654580ba9fd3ecda5)

## 12 月 18 日 21:44 · 手里有张图，先用什么？

最早的[商品图指南](https://github.com/MiniH3/video-skills/blob/f00c69518475121221c52f594c51e7167067ca5e/guides/product-shot.md)讲了怎么守住把手、颜色和标签，还没告诉你怎样用 MiniH3 拍这一镜。当时我们整理了 [287 个项目](https://github.com/MiniH3/video-skills/blob/f00c69518475121221c52f594c51e7167067ca5e/catalog/README.md)和六篇指南。第一个[换镜练习](examples/one-shot/README.md)问的是，两个版本等长，你能看出有一个多动了下一镜的一帧吗？

[查看首次提交](https://github.com/MiniH3/video-skills/commit/f00c69518475121221c52f594c51e7167067ca5e) · [查看完整提交记录](https://github.com/MiniH3/video-skills/commits/main/)

## 留下一次有用的改动

[写几行就行](CONTRIBUTING.md#中文)。你想拍什么，第一条错在哪里，下一次改了什么，最后还差什么？如果试了几次才留下一条，请把退回的尝试也算进去。别贴密钥、任务号、私有链接或未经许可的素材。
