# What does one usable shot cost? · 一条能用的镜头花多少钱

[Choose a workflow](../README.md) · [中文首页](../README.zh-CN.md) · [中文说明](#中文) · [Calculator](../tools/h3_cost.py) · [Product data](#listing) · [商品查询费](#listing-zh) · [Editing and checks](#finish) · [后期与检查](#finish-zh) · [Updates / 更新](updates.md)

**Ask your agent for a quote**　[The first drop $0.060](../examples/make.md#pour) · [Two products, one setup $0.180](../examples/make.md#splash) · [Change the first 3s $0.060](../examples/make.md#opening) · [Compare MiniH3, MiniMax and Seedance](price-check.md)

[Quote a video with your actual inputs](api.md#quote) · [What one limit covers](updates.md#pricefirst) · [Budget listing images separately](updates.md#listing)

[用实际素材问视频价](api.md#quote) · [一次限价管什么](updates.md#pricefirst-zh) · [上架图另算](updates.md#listing-zh)

Public estimates do not send your image or set a limit on a future order. The quote API receives the request you supply. The case skill has its own submission path. Check which client is in use.

公开估价不会发送图片，也不会给下一笔订单设上限。正式问价会发送你的请求内容。案例技能有自己的提交流程，请先看实际使用的是哪个入口。

**Unexpected charge?** Check [your usage](https://minih3.dev/usage-logs) and ask [MiniH3 support](https://minih3.dev/support).

**扣费和预计不同？** 先看[用量记录](https://minih3.dev/usage-logs)，还有疑问可登录 [MiniH3 客服](https://minih3.dev/support) 提问。

**MiniH3** · [Check all 14 charges across four examples](../examples/showcase/README.md#time) · [核对四个案例的 14 笔实扣](../examples/showcase/README.zh-CN.md#time)

[MiniH3 prices](https://minih3.dev/prices?lang=en) · [What we actually paid for six attempts](../examples/field-test/README.md) · [Price the swap in stages](product-swap.md#budget)

**[Retest the cut point](../examples/comparisons/timing.md#en)** · $0.072 for the draft plus $0.090 for a second take. The edit point moved.

**One five-second Plus shot at 480p costs about US$0.060.** [Open an account](../START.md#account) · [Make one with a photo](product-shot.md) · [Check the actual charge](../START.md#recover).

If you make two billed attempts at that rate and keep one, the generation cost of that keeper is US$0.120. You decide whether a clip is usable. These are calculations using [public list prices](https://minih3.dev/api/pricing) checked on **22 December 2026**, with no account adjustment. Estimates alone never start a job.

| Your task | Per request at the listed tier |
| --- | --- |
| [Product photo](product-shot.md) | **US$0.060** · 480p · 5 s · ref2va-plus |
| [New opening](hook.md) | **US$0.036** · 480p · 3 s · ref2va-plus |
| [Bridge two frames](retake.md) | **US$0.075** · 768p · 5 s · fl2va |
| Silent photo shot at 1080p | **US$0.150** · 1080p · 5 s · r2v-1080p |

Rates apply to the specified generation step. Check your account and the [model limits](https://minih3.dev/api-docs/en/guides/models) before committing. A direct three-second request and a segment from a remake plan have different duration rules. A silent bridge needs two images. Product review, editing and final assembly are separate.

**Worked edit / 跟做**　[Diagram / 知识动画](../workflows/21-explain.md) · [Real charges / 实际扣费](../examples/field-test/takes.csv)

<a name="listing"></a>

## Is the product lookup included in a shot?

**Each step has its own price.** If you already have the exact product facts and an authorized photo, [go straight to one shot](product-shot.md). Otherwise, [ask for a card first](updates.md#shopping). These are [public prices](https://minih3.dev/api/pricing) in USD checked on 22 Dec 2026. Verify your account rate. Add the data fees manually to your video estimate.

| Site | [Card](https://minih3.dev/api-docs/en/tool_product_card_v1) | [Search page](https://minih3.dev/api-docs/en/tool_product_search_v1) |
| --- | ---: | ---: |
| `1688` | 0.006 | 0.020 |
| `aliexpress` | 0.004 | 0.004 |
| `jd` | 0.006 | 0.006 |
| `pinduoduo` | 0.013 | 0.013 |
| `shopee` | 0.005 | 0.015 |
| `taobao` | 0.011 | 0.032 |
| `temu` | 0.006 | 0.004 |

A separate [variant fill](https://minih3.dev/api-docs/en/tool_product_variants_v1) is listed for `aliexpress` (US$0.004) and `taobao` (US$0.011) only.

- **I have a 1688 link.** One delivered card costs US$0.006. With one five-second Plus 480p generation, the estimate is **US$0.066**. The card alone does not start a video.
- **I have keywords.** One nonempty 1688 page plus one selected card totals US$0.026. Including the same shot, **US$0.086**. A second nonempty page adds US$0.020. An empty page costs zero.
- **I want to find a matching item by photo.** One nonempty [1688 picture search](https://minih3.dev/api-docs/en/tool_product_image_search_v1#consent) costs US$0.013. Add one card and the same shot for **US$0.079**. Obtain permission to send the picture out.
- **I paid for a Taobao card.** Reuse its ID within 24 hours. If a fill adds data, add US$0.011. With a new URL lookup, the new card alone can cost US$0.011 before the fill.

Taobao covers Tmall. Temu cards cover the US store. JD has item prices only. Shopee lists MY, SG, ID, TH, PH, VN, BR and MX for both search and cards. Search defaults to MY. Check the target market before buying a page. These calculations assume delivery of each counted step and exclude retries, editing and account adjustments. [Check the original result](updates.md#collect) before deciding what to pay for next.

## Get the current price

Run from the repository root with Python 3.9+. Each command makes one anonymous GET to the [price catalog](https://minih3.dev/api/pricing). Input stays on your computer. No API key, media, account lookup or paid request is involved.

```sh
python3 tools/h3_cost.py photo
python3 tools/h3_cost.py video --model minimax-h3-ref2va-plus --resolution 480p --seconds 3 --takes 2
python3 tools/h3_cost.py bridge
python3 tools/h3_cost.py video --model minimax-h3-r2v-1080p --resolution 1080p --seconds 5 --json
```

Use the exact tier name. For the 1080p model, `1920x1080` can resolve to the unsupported 1088p tier in the [official client](https://minih3.dev/api-docs/en/create_video). If the catalog is unavailable or its rules change, the command stops. Add `--snapshot` to explicitly use the [dated price file](../skills/estimate-h3-cost/scripts/h3-rates.json) offline. Run `python3 -ISB tools/test_h3_cost.py` for [local checks](../tools/test_h3_cost.py).

<a name="one-dollar"></a>

### How many tries fit in a dollar?

At the 22 December list price, US$1 covers **16 attempts** at US$0.060 each with US$0.040 left. Each request here is 5 s at 480p. Actual video quality and the count of keepers still need review.

```sh
python3 tools/h3_cost.py photo --budget-usd 1
```

For an agent, keep the complete [estimate-h3-cost](../skills/estimate-h3-cost/SKILL.md) folder, including its scripts and data. The `photo` preset matches the [first clip](../START.md#run). The older `product` preset still estimates the silent r2v-1080p model at 480p. The [one-file API example](api.md) uses 768p, about US$0.075 for five seconds.

<a name="check-charge"></a>

### Check the charge after a run

1. Keep the task ID private. Match it in [List your videos](https://minih3.dev/api-docs/en/list_videos). Each entry has `metadata.charged_usd`, which reads zero after a refund. Check `metadata.billed_seconds` and `metadata.billed_resolution` when available. Missing details are unknown. [Look up a direct submission](api.md#lookup) or [use a recent video ID](api.md#bill).
2. If a submission times out, check the original request using its idempotency key. When its status is `unresolved`, wait and check again. A new request could create a second billable job.
3. Sum the final charges for **all** attempts, including discarded takes. Divide by the number of shots you kept. If none passed, report what you spent and zero usable shots. Keep analysis, additional assets and editing separate.

### Does a shot list include pictures?

[Quote two storyboard images](storyboard.md#stills). On Dec 24 the read-only quote was 2 × US$0.0274 = **US$0.0548** for images alone. Skip this step if your existing pictures work. Confirm a fresh quote before generating. Budget separately for adaptation and video. [Exporting a timeline](finish.md#handoff) from existing files adds no MiniH3 charge.

## Budget a remake one decision at a time

**Stop at a storyboard.** For a reference up to one minute long, the first complete shot, story and asset breakdown costs US$0.250 at the default rate. If the [adaptation checklist](adapt.md) shows that only the shot list will call a model, add US$0.020. That comes to **US$0.270 before video generation**. Estimate this second step with `adapt --stages shots`. If you already have a usable breakdown, count its cost once.

Suppose you own a 12-second reference, already have the required media, and your actual plan allocates two billable segments of 5 and 7 seconds. The following example assumes the default analysis model, first complete delivery and one standalone adaptation. Every listed stage uses a model.

| Step and calculation | Subtotal |
| --- | ---: |
| [Analyze](https://minih3.dev/api-docs/en/tool_breakdown_v1) the reference for adaptation<br>One started minute of shots, story and assets | US$0.250 |
| [Adapt](https://minih3.dev/api-docs/en/tool_adapt_v1) through storyboards<br>Three stages × US$0.020 | US$0.060 |
| [Generate](https://minih3.dev/api-docs/en/tool_remake_v1) both planned segments at 480p<br>(5 + 7) × US$0.012 | US$0.144 |
| **Total for these items**<br>One pass | **US$0.454** |
| Repeat just segment 2<br>Add 7 × US$0.012 | **US$0.538 including the repeat** |

```sh
python3 tools/h3_cost.py breakdown --seconds 12 --contents shot,story,asset
python3 tools/h3_cost.py adapt --stages outline,script,shots
python3 tools/h3_cost.py remake --model minimax-h3-ref2va-plus --resolution 480p --segments 5,7
python3 tools/h3_cost.py remake --model minimax-h3-ref2va-plus --resolution 480p --segments 5,7 --redo 2
```

The fourth command replaces the third estimate. Use the **billable integer seconds** in the real plan, 5–15 per segment. Segment 1 is the first one. The remake calculator covers the two listed 480p/768p video lines. Check account availability and use the service plan for other combinations.

If all you need is the shot list, a single started minute of `shot` is US$0.020. Requesting `asset` also selects `shot` and `story`. A `script` breakdown also needs `story`. The adaptation estimate counts only the stages you specify. Existing results, partial delivery, series, alternative models, link retrieval, new images, voice, editing, account rates and refunds may change your budget. Check the actual bill. A completed task may still be rejected at review.

A [duplicate in-progress breakdown](workflow.md#resume-analysis) costs nothing. Count the original delivery once. Use the actual duration. A mismatch that would add a billed minute is rejected with `stated_too_long`.

<a name="finish"></a>

## I already have the shots. What will the edit cost?

Assume every output is exactly **10 seconds**. At [22 Dec 2026 list prices](https://minih3.dev/api/pricing), one [join](finish.md#join) is US$0.002. Adding [your music](finish.md#music) costs US$0.005, [captions](finish.md#captions) US$0.015 and [basic QC](finish.md#checks) US$0.002. **All four together cost about US$0.024.** That total includes the join. At 10.1 seconds for every step, each is billed as 11 seconds and the estimate becomes US$0.0264.

If you also need two new five-second Plus shots at 480p, allow US$0.120 for the two generation requests. If both pass and the combined video is exactly ten seconds, the four editing steps bring the estimate to **US$0.144**. Check the actual duration before finishing. Any extra takes, images, voice recording or storage are additional. This is an estimate, with no assumed pass rate.

```sh
python3 tools/h3_cost.py finish --seconds 10 --steps join,music,subtitles,qc-basic
python3 tools/h3_cost.py finish --seconds 15 --steps qc-basic,product-check,text-check
python3 tools/h3_cost.py finish --frames 1 --kuaishou 1
```

Treat the lines as separate examples. One command applies the same duration to every listed step. For a trim use the **output** length. For different lengths, estimate separately. See [which sources work](finish.md) before ordering.

| Select what you need | What counts |
| --- | --- |
| `trim`, `join`, `voice` | Each edit costs US$0.0002 per started output second. Voice mixes an existing recording. |
| `music`, `subtitles` | Each uses the length of the video. Supply your own licensed music. |
| `qc-basic` or `qc-full` | Choose one tier. Use full for dialogue lines, a source comparison or reference checks. |
| `product-check`, `text-check` | Optional extras on a QC tier, up to 120 seconds. A 15-second basic check with both is US$0.048. [Check data sharing](finish.md#checks) before sending. |
| `store-7d`, `store-30d`, `store-90d` | Pick one term. [Storage](https://minih3.dev/api-docs/en/tool_store_v1) charges for the term up front. |
| `--frames`, `--kuaishou` | Count still images and successful [single video retrievals](workflow.md#kuaishou). A still and one retrieval together cost US$0.0022. |

## 中文

**把这一句交给 AI 智能体，先看总价**　[糖霜落下的瞬间 $0.060](../examples/make.zh-CN.md#pour) · [两款鞋，同一拍法 $0.180](../examples/make.zh-CN.md#splash) · [只换前三秒 $0.060](../examples/make.zh-CN.md#opening) · [MiniH3、MiniMax 和 Seedance 对比](price-check.zh-CN.md)

[MiniH3 价格](https://minih3.dev/prices?lang=zh) · [六次试拍实扣](../examples/field-test/README.zh-CN.md) · [换品各阶段累计](product-swap.md#budget-zh)

**一张商品图，先试 5 秒。** [快速开通](../START.zh-CN.md#account) · [提交一条](product-shot.md#中文) · [查实扣](../START.zh-CN.md#recover)。

**[试拍后核剪点](../examples/comparisons/timing.md#zh)** · 先花 $0.072 试拍，再花 $0.090 重拍，换装点也变了。

选 H3 `minimax-h3-ref2va-plus` 的 480p 档，按 2026 年 12 月 22 日[公开目录](https://minih3.dev/api/pricing)，一次生成约 **0.060 美元**。同价付费两次只采用一条，生成费就是每条 0.120 美元。估价操作本身不会下单。账号价格与真实扣退要看账单。

| 想交付什么 | 单次生成估价和条件 |
| --- | --- |
| [商品镜头](product-shot.md#中文) | **0.060 美元** · 480p 档 5 秒 · ref2va-plus |
| [广告新开头](hook.md#同一段实拍正文两种进入方式) | **0.036 美元** · 480p 档 3 秒 · ref2va-plus |
| [补中间一镜](retake.md#先看有没有可用备选) | **0.075 美元** · 768p 档 5 秒 · fl2va，需两帧，无声 |
| 1080p 无声商品镜头 | **0.150 美元** · 1080p 档 5 秒 · r2v-1080p |

从仓库根目录运行。需要 Python 3.9 或以上。每次只匿名读取一次价格，输入留在本机，无需登录，不提交任务。末尾加 `--snapshot` 才会用[历史价格](../skills/estimate-h3-cost/scripts/h3-rates.json)。取不到现价或遇到未知规则会停止。加 `--json` 可交给其他工具读取。

```sh
python3 tools/h3_cost.py photo --lang zh
python3 tools/h3_cost.py video --model minimax-h3-ref2va-plus --resolution 480p --seconds 3 --takes 2 --lang zh
python3 tools/h3_cost.py bridge --lang zh
python3 tools/h3_cost.py video --model minimax-h3-r2v-1080p --resolution 1080p --seconds 5 --lang zh
```

[按模型选档](https://minih3.dev/api-docs/zh/guides/models)。填档位名 `1080p`，写 `1920x1080` 可能会被[提交接口](https://minih3.dev/api-docs/zh/create_video)折算到此模型不支持的 1088p。

<a name="listing-zh"></a>

### 查商品资料算在出片费里吗？

**分开算。** 已有准确资料和授权图，直接[试拍单图](product-shot.md#中文)。只有商品页时，先[让 AI 智能体报一张商品卡的费用](updates.md#shopping-zh)。下表为 2026 年 12 月 22 日核对的[美元公开价](https://minih3.dev/api/pricing)，以账号实际费率为准。把查资料的费用手动加到视频估价上。

| 站点 | [商品卡](https://minih3.dev/api-docs/zh/tool_product_card_v1) | [搜索一页](https://minih3.dev/api-docs/zh/tool_product_search_v1) |
| --- | ---: | ---: |
| `1688` | 0.006 | 0.020 |
| 速卖通 | 0.004 | 0.004 |
| 京东 | 0.006 | 0.006 |
| 拼多多 | 0.013 | 0.013 |
| Shopee | 0.005 | 0.015 |
| 淘宝 | 0.011 | 0.032 |
| Temu | 0.006 | 0.004 |

[补款式](https://minih3.dev/api-docs/zh/tool_product_variants_v1)另计。速卖通 0.004 美元，淘宝 0.011 美元。其余站点未列单独补款式价格。

- **有 1688 链接。** 交付一张卡 0.006 美元，另做一次 Plus 480p 5 秒，共约 **0.066 美元**。取卡不会开始出片。
- **只有关键词。** 搜 1688 一页有结果再选一件取卡，共 0.026 美元。加同样一镜共约 **0.086 美元**。每多一页有结果，再加 0.020 美元。空页免费。
- **想用图找货。** [1688 图搜](https://minih3.dev/api-docs/zh/tool_product_image_search_v1#consent)一次有结果收 0.013 美元。加一张卡和同样一镜共约 **0.079 美元**。外发前先征得图片主人同意。
- **已经付过淘宝卡费。** 24 小时内凭原卡编号补查，补出内容才再收 0.011 美元。改用链接补，可能先多一张新卡的 0.011 美元，再收补查费。

淘宝含天猫，Temu 卡限美国站，京东只给整件商品价。Shopee 搜索和商品卡都列出 MY、SG、ID、TH、PH、VN、BR、MX，搜索默认 MY。付搜索费之前先看目标市场能查到哪一步。上面的估算按所列步骤均计费算，未加返工、后期或账户调整。先[核原任务](updates.md#collect-zh)，再决定下一笔。

<a name="one-dollar-zh"></a>

### 1 美元预算能试几次？

按 12 月 22 日 480p 档每次 5 秒估算，1 美元可覆盖 **16 次请求**，每次约 0.060 美元，余 0.040 美元。只计同规格视频生成，能采用几条要逐条看。

```sh
python3 tools/h3_cost.py photo --budget-usd 1 --lang zh
```

让 AI 智能体估价时，保留完整的[估价技能目录](../skills/estimate-h3-cost/SKILL.md)，包含脚本和数据。`photo` 与[首次出片](../START.zh-CN.md#run)的模型和档位一致。旧的 `product` 仍估算 r2v-1080p 的 480p 无声片。[单图直传例子](api.md#中文)选 768p，五秒约 0.075 美元。

<a name="check-charge-zh"></a>

### 生成后核对实扣

1. 保管好自己的任务编号，在[本人视频列表](https://minih3.dev/api-docs/zh/list_videos)中找到同一条记录。每条的 `metadata.charged_usd` 是实际扣费，退款后为零。可对照 `metadata.billed_seconds` 和 `metadata.billed_resolution`，字段缺失时标为待核。[按直传请求查原单](api.md#lookup)，也可用[最近的视频任务号](api.md#bill)。
2. 提交超时，先用原幂等键查询。返回 `unresolved` 时继续查原单。直接换键重发可能多扣一次。
3. 计入所有尝试的最终扣费，包括成功但没采用的镜头。总额除以实际采用数，得到一镜的生成成本。如一条也没采用，列出实际总开销，采用数填 0，单镜成本留空。拉片、素材和剪辑费用分开列。

<a name="finish-zh"></a>

### 已有镜头，后期还要花多少钱？

各步骤的片长恰好都是 **10 秒**，按 [2026 年 12 月 22 日公开价](https://minih3.dev/api/pricing)，一次[拼接](finish.md#join)约 0.002 美元，[配乐](finish.md#music)约 0.005 美元，[字幕](finish.md#captions)约 0.015 美元，[基础检查](finish.md#checks)约 0.002 美元。**四步合计约 0.024 美元**，已经包含拼接。各步如果都是 10.1 秒，每步要按 11 秒计费，合计约 0.0264 美元。

若还要生成两段 5 秒 Plus 480p 镜头，生成费约 0.120 美元。两段都能用且拼后恰好十秒，连同四项后期约 **0.144 美元**。这是有前提的估算。先看实际片长，重做、出图、录音、存储另计。

```sh
python3 tools/h3_cost.py finish --seconds 10 --steps join,music,subtitles,qc-basic --lang zh
python3 tools/h3_cost.py finish --seconds 15 --steps qc-basic,product-check,text-check --lang zh
python3 tools/h3_cost.py finish --frames 1 --kuaishou 1 --lang zh
```

三行各自独立。一次命令里所有按秒收费的步骤使用同一时长，截取按**截出部分**的长度算。各步片长不同就分开估。实际提交前先看[片源要求](finish.md#中文)。

| 选哪些步骤 | 怎么计 |
| --- | --- |
| `trim`、`join`、`voice` | 截段、拼接、加入已有录音，每个动作每开始一秒输出约 0.0002 美元。 |
| `music`、`subtitles` | 配乐和字幕分别按视频时长计算。配乐需自备且获授权。 |
| `qc-basic` 或 `qc-full` | 基础或完整选一个。带台词核查、原片对比或参考图比对时用完整档。 |
| `product-check`、`text-check` | 商品、文字各自加在主档上，视频最长 120 秒。15 秒基础检查加这两项合计约 0.048 美元。提交前先看[哪些素材会交给模型](finish.md#checks)。 |
| `store-7d`、`store-30d`、`store-90d` | [付费存储](https://minih3.dev/api-docs/zh/tool_store_v1)一次选一个期限，整段期限一次计费。 |
| `--frames`、`--kuaishou` | 按截帧张数和[快手单条成功取片数](workflow.md#kuaishou)计算。截一张、取一条合计 0.0022 美元。 |

### 分镜图和分镜文字分开算

[给两镜询价](storyboard.md#stills-zh)。12 月 24 日只读报价是 2 × 0.0274 = **0.0548 美元**。这是两张图片的钱。已有可用参考图可以跳过。确认新报价再出图，另算改编和视频。用本机已有的片子和字幕[导出时间线](finish.md#handoff-zh)没有新增 MiniH3 费用。

### 只交分镜

一分钟以内的参考视频，按默认费率首次完整交付镜头、剧情和资产，约 0.250 美元。若[改编清单](adapt.md#中文)显示只有分镜调用模型，加 0.020 美元，合计 **0.270 美元**。估价时，改编这一步选 `adapt --stages shots`。已有可复用的拉片结果，原拉片费只记一次。这里还没算视频生成。

### 复刻一条 12 秒参考片

假设你有权使用原片，已有所需素材。默认模型首次完整交付，单集改编三个阶段都调用模型。计划给出 5 秒、7 秒两段。

1. [拉片](https://minih3.dev/api-docs/zh/tool_breakdown_v1)按一个计费分钟算。只要镜头表约 0.020 美元。要继续改编，镜头、剧情、资产三项合计约 0.250 美元。单选资产也会补上前两项。单选台词本会补剧情。

[重复拉片 409](workflow.md#resume-analysis)不另收，原任务首次交付按实际账单记一次。时长填多到会多计分钟时，服务会返回 `stated_too_long`，这次不收。
2. [改编](https://minih3.dev/api-docs/zh/tool_adapt_v1)按需选择大纲、剧本、分镜。三个阶段都调用模型并完整交付，合计 0.060 美元。
3. [复刻](https://minih3.dev/api-docs/zh/tool_remake_v1)要看计划里的**计费整秒**，每段 5 至 15 秒。480p 档两段算 12 秒，约 0.144 美元。以上三项合计 **0.454 美元**。若只付费重做第 2 段，多 0.084 美元，合计 **0.538 美元**。

```sh
python3 tools/h3_cost.py breakdown --seconds 12 --contents shot,story,asset --lang zh
python3 tools/h3_cost.py adapt --stages outline,script,shots --lang zh
python3 tools/h3_cost.py remake --model minimax-h3-ref2va-plus --resolution 480p --segments 5,7 --lang zh
python3 tools/h3_cost.py remake --model minimax-h3-ref2va-plus --resolution 480p --segments 5,7 --redo 2 --lang zh
```

最后一行已包含两段第一次生成费。段号从 1 开始。本工具的复刻估价只覆盖 ref2va 与 ref2va-plus 两条线的 480p 和 768p 档。账号能用哪条、分几段，以实际计划为准。

另计链接抓取、额外出图、配音、剪辑等费用。整剧、其他分析模型、复用、部分交付和退款按实际账单处理。最终看采用成本时，把同批已扣款减去已收到的退款，再除以通过验收的成片数。**没有一条通过时，只报已花金额和未采用原因。**

[任务索引](../catalog/tasks.md) · [拉片](breakdown.md) · [改编](adapt.md) · [分镜](storyboard.md) · [复刻](remake.md)
