# 找到值得学的开头，拍自己的版本

[English](find-a-video.md) · [开通和建密钥](../START.zh-CN.md#account) · [连接 AI 智能体](../START.zh-CN.md#agent) · [更新](updates.md#中文)

**[去 MiniH3 看热门视频](https://minih3.dev/?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=trending)**

在首页找到 **「寻找参考」**，按类型选一条视频，记下吸引你的那一秒。有权改编时，复制原视频链接，[交给自己的智能体](#link)。已有链接可以跳过找片。

[找片](#find) · [地区](#country) · [更多榜单](#more) · [商品](#shop) · [短剧](#drama) · [预算](#price)

<a name="find"></a>

## 我只有一个品类

把下句里的背包换成你的商品，交给能调用 MiniH3 的 AI 智能体。要找短剧就用[短剧那一句](#drama)。

```text
用 MiniH3 免费查商品
广告参考。我的商品是通勤背包，
想展示它的容量。
请从日更列表给我最多 5 条，
附标题、原链接、可用时长和列表
更新时间。按标题说哪条值得先看，
没依据就留空。只看列表，
不取片、不上传、不付费。等我选。
https://minih3.dev/api-docs/zh/tool_trending/md
```

**看结果。** 每日参考来自 TikTok，可选商品广告、短剧、真人口播、播客访谈或盘点讲解。商品词是智能体初筛的线索。接口按类别列参考，不支持搜“背包”，也不提供这份列表的播放排名。没有合适的就换类别或自己贴原链接。

**自己调免费接口。** 给限额密钥开通 `minih3-tool-trending`，在运行环境里[安全配置](../START.zh-CN.md#key) `MINIH3_API_KEY`。在 macOS 或 Linux 运行下面的命令。只列链接，零余额也能用。密钥留在本机。

```bash
curl -q -sS --max-time 60 \
  'https://api.minih3.dev/v1/tools/trending' \
  -H 'Content-Type: application/json' \
  --data '{"category":"product_ad","limit":5}' \
  -H @- <<AUTH
Authorization: Bearer ${MINIH3_API_KEY:?Set MINIH3_API_KEY}
AUTH
```

从 `items` 选一条视频的 `url`，`updated_at` 是读榜时间。换短剧，把 `product_ad` 改成 `short_drama`。有下一页时，保留原条件，把 `next_cursor` 填进 `cursor`。如遇 403 `permission_denied`，先核对当前项目加载的密钥是否允许查榜，也可以[手动看片](https://minih3.dev/?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=trending)。

<a name="country"></a>

## 我想看当地观众在看什么

把上面 `--data` 后引号内的整段换成以下一行。地区与类别分开查。

| 想知道什么 | 请求内容 |
| --- | --- |
| 美国最近一期视频周榜前五 | `{"country":"US","kind":"videos","limit":5}` |
| 菲律宾近七天热门标签 | `{"country":"PH","kind":"hashtags","limit":5}` |

- **视频周榜**覆盖美国、印尼、泰国、越南，按播放量排，排除付费推广。认准 `week_end`，通常晚约一周。时长空缺，先核对片长再估拉片费。
- **热门标签**另外覆盖菲律宾、马来西亚、新加坡。发布数和播放量属于标签。示例视频可能来自别国，也可能没有。打开标签后另选具体视频，取片工具只收视频链接。
- 查 `available`、`notes` 和日期。旧榜最多保留 14 天。缺榜就注明缺失。400 先核国家、类别和类型组合，503 等一分钟再查。[查看正式说明](https://minih3.dev/api-docs/zh/tool_trending/md)

<a name="more"></a>

## 更多榜单和选片参考

**[回到 MiniH3 寻找参考](https://minih3.dev/?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=trending)** · [免费查片单](#find) · [用已有链接](#link)

下面的榜单由各平台自己发布。挑一个想学的动作或转折，先写成一句话。它们的热度、推荐位和播放量各有含义，别把数字放在一起排名。

**电商和广告**

- [抖音热点榜](https://www.douyin.com/share/billboard)看大家正在讨论的题目。想找和商品有关的演示，先在平台上选到具体作品，确认有权使用，再[交单条链接](#link)。话题的热度不能用来给单条视频标播放量。
- [哔哩哔哩分区榜](https://www.bilibili.com/v/popular/rank)能按内容领域找示范。比如看一段数码测评，记下第一次展示产品功能的时点。榜位综合多种信号。
- [TikTok Top Ads](https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en)按地区、行业和广告目标找创意。先看广告开头展示商品还是先给使用结果。与 [MiniH3 视频周榜](#country)分开看。

**短剧**

- 红果热播榜可选[全部](https://hongguoduanju.com/rank/hot-drama)、[真人剧](https://hongguoduanju.com/rank/hot-real-drama)、[漫剧](https://hongguoduanju.com/rank/hot-comic-drama)或 [AI 剧](https://hongguoduanju.com/rank/hot-ai-drama)。综合热度含观看和互动。找两部同题材的剧，比较它们在什么时候让观众知道秘密。
- [DramaBox Trending](https://www.dramabox.com/more/trending)看海外短剧怎样用一句话交代冲突。用自己的角色写一个不同的结局，再[排第一场](#drama)。

**我们从 YouTube 挑了哪些开头？** [迷你包](../research/openings.zh-CN.md#bag) · [装箱](../research/openings.zh-CN.md#case) · [马克笔](../research/openings.zh-CN.md#color) · [冰咖啡](../research/openings.zh-CN.md#drink) · [首饰](../research/openings.zh-CN.md#ring)。这 [84 条 Shorts](../research/openings.zh-CN.md)是 2026 年 12 月 27 日的检索样本。比如迷你包原片先拍手中的小物品，14.82 秒才递包。我们把动作改成[先对准包口，停一下再装进去](shot-ideas.zh-CN.md#zip-in)。

**下一步**　榜单页、广告详情页和剧集页只供选题，部分入口会受地区或登录限制。拍自己的版本可用[获准的图片](product-shot.md#中文)、[视频文件](workflow.md#local)或[原创剧本](workflow.md#text)。MiniH3 支持取片的链接类型和费用见下表。

<a name="link"></a>

## 我有一条参考视频

只有灵感、没有原片使用权时，写下你观察到的动作，用[自己的照片](product-shot.md#中文)或[原创剧本](workflow.md#text)重拍。需要把参考交给 MiniH3 时，先确认有权使用和改编。链接私下交给自己的智能体，别贴进公开讨论。

```text
我有权改编这个视频。
请先按 MiniH3 当前价报单条取片、
只拆镜头和完整改编各多少钱，
列清未知项和要发给哪些服务的材
料。等我确认再取这一条，
下一步单独问我。
https://minih3.dev/api-docs/zh/guides/remake-flow/md
```

| 单条来源 | 成功取片费（美元）及要求 |
| --- | --- |
| [TikTok](https://minih3.dev/api-docs/zh/tool_fetch_tiktok_v1/md) | **$0.001** · 普通视频链接。短剧频道的 `/shortdrama/episode/` 链接暂不支持 |
| [抖音](https://minih3.dev/api-docs/zh/tool_fetch_douyin_v1/md) | **$0.002** · 单条分享。播放量返回 0 表示该数据未公开 |
| [快手](https://minih3.dev/api-docs/zh/tool_fetch_kuaishou_v1/md) | **$0.002** · 国内版单条公开视频 |
| [小红书](https://minih3.dev/api-docs/zh/tool_fetch_xhs_v1/md) | **$0.020** · 完整的视频笔记分享链接，保留原参数 |
| [微信视频号](https://minih3.dev/api-docs/zh/tool_fetch_wechat_channels_v1/md) | **$0.020** · 微信内的单条分享链接，或频道列表返回的编号 |

**想看某个视频号最近发了什么？** [频道列表](https://minih3.dev/api-docs/zh/tool_wechat_channel_list_v1/md)接收该号一条视频的分享链接，按时间从新到旧返回最多 30 条，有结果收 $0.10。拿到编号后，取指定视频另计。已有单条链接可省掉查列表这一步。

**取到视频以后。** 按表中对应接口，只在同意后将单条链接作为 `url` 提交。收到的 `media_url` 24 小时有效，私下保存，交给[拉片](workflow.md#breakdown)的 `video_url`，填真实时长。已有获准的 MP4 或 MOV，直接走[本地文件上传](workflow.md#local)，先确认上传范围。其他平台可用自己有权使用的源文件。

<a name="shop"></a>

## 把看中的拍法换成自家商品

```text
请用 MiniH3 帮我做自
己的商品版。我会交一个有权改编
的参考片和商品图。
先问我展示哪款、要证明什么。
保留开场节奏，
换掉品牌、包装和文案。
报第一段和全片总价，
等我确认再取资料、上传或付费。
https://minih3.dev/api-docs/zh/guides/ecommerce-tiktok/md
```

- 有商品图就跳过付费查询。只有链接可读[商品卡](https://minih3.dev/api-docs/zh/tool_product_card_v1/md)，只有品类可[按词找商品](https://minih3.dev/api-docs/zh/tool_product_search_v1/md)。支持 1688、拼多多、速卖通、Temu、淘宝/天猫、Shopee、京东。站点和市场有限制，[查看每页和每张卡的费用](cost.md#listing-zh)。
- 先选对款式和销售地区，核产品信息与图片使用权，再[换商品](product-swap.md#中文)。例如展示容量，先看到卡套和包口，再看到它装进去。别用夸张的视觉效果冒充实测。[看 15 个拍法](shot-ideas.zh-CN.md#tide-port)

<a name="drama"></a>

## 把反转写进自己的短剧

```text
用 MiniH3 免费查
 short_drama，
给我最多5 条视频的标题和原链接，
带列表日期。我想写一场两人送礼
戏。我看完选一条，
告诉你哪里发生了反转，
再换成我的人物和道具。
先别取片、上传或花钱。
https://minih3.dev/api-docs/zh/tool_trending/md
```

[看五种剧情转折](shot-ideas.zh-CN.md#garden-gift)。只有故事就从[文字改编](workflow.md#text)开始。有改编权时，[拆一集](remake.md#episode-zh)，先确认谁在看谁、哪一秒变了、下个镜头要接住什么。续集再查[人物一致性](remake.md#series-zh)。

<a name="price"></a>

## 先问整条预算，再决定拍几秒

一条不超过一分钟的 TikTok 参考，默认拉片，改编一轮，自备所需的图，Plus 768p 拍三段各 10 秒。下表是按 [2026 年 12 月 27 日公开价](https://minih3.dev/api/pricing)估算的**累计美元金额**，每行包含前面各步。

| 停在哪一步 | 到这里共计 |
| --- | ---: |
| 列出参考链接 | $0 |
| 取一条视频 | $0.001 |
| 四项拉片全部交付 | $0.301 |
| 大纲、剧本、分镜各一次 | $0.361 |
| 拍完第一段 10 秒 | **$0.511** |
| 三段共 30 秒 | **$0.811** |

只要镜头表，可以取片后只做 `shot`，合计 $0.021。两个方案分开算。复刻编排免费。商品查询、额外制图、配音、剪辑、返工另算。先按账户实际单价和素材核预算。

1. 确认取片与拉片的费用后，检查[镜头和剧情](workflow.md#breakdown)，再确认[改编内容](workflow.md#adapt)和[分镜](workflow.md#shots)。
2. [登记方案](first-segment.md#plan)，核对参考图、清晰度和金额。示例代码默认 480p，本表按 768p 算。复刻流程先要[确认所有计划段的生成预算](first-segment.md#approve)，这里是 $0.450。确认预算不会提交视频。若只批准了首段预算，请停在报价处。总预算获批后，另行确认首段 $0.150，再[只提交第一段、查进度和取片](first-segment.md#send)。
3. 看商品、动作和人物是否对得上，[查实扣](cost.md#check-charge-zh)，再决定是否继续。中断时[找原工具任务](workflow.md#recover-tool)或[找原视频单](first-segment.md#recover)，未判明是否受理时不要重发。

[20 段实片](../README.zh-CN.md#watch) · [分段预算](product-swap.md#budget-zh) · [官方复刻步骤](https://minih3.dev/api-docs/zh/guides/remake-flow/md)

<sub>2026 年 12 月 27 日依据官方文档、视频包 40、电商包 19 核对。受限密钥实测遇到 403，查榜到出片的整条流程尚未实测。首页案例是分开生成的 MiniH3 实片。</sub>
