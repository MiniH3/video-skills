# What changed for MiniH3 users · MiniH3 使用变化

[中文](#中文) · [Start here](../START.md) · [By pack version](versions.md) · [Repository history](../CHANGELOG.md) · [Official changelog](https://minih3.dev/api-docs/en/guides/agents#changelog) · [Public prices](https://minih3.dev/api/pricing)

**Checked 22 Dec 2026 · Video pack 34 · Commerce pack 16.** These are the versions reviewed for this page. [Check the active version](../START.md#refresh) before a project. Ask before installing an update. The links below always point to the official downloads. The project index has a separate [survey date](../research/survey.md).

[Video in English](https://minih3.dev/skill/minih3-video-en.tar.gz) · [Video in Chinese](https://minih3.dev/skill/minih3-video.tar.gz) · [Commerce in Chinese](https://minih3.dev/skill/minih3-ecommerce.tar.gz)

[Find a finished clip](#file) · [Check a batch](#batch) · [Choose a variant](#shopping) · [Get my product result](#collect) · [Check my video order](#retry) · [Country charts](#country)

<a name="file"></a>

### Completed, but I have no file

**Keep the job ID.** Check the [original job and charge](../START.md#recover) in the account you used. A missing download can still be a paid, completed video.

| What you see | What to do next |
| --- | --- |
| `completed` and still within `expires_at` | Check your output folder for the same ID. If the file is missing, [download that job](api.md#download). The original is kept for 24 hours after completion. |
| HTTP 409 with `artifact_not_ready` on download | Wait for `Retry-After` only if the wait ends before expiry. Retry the download only. If you cannot check the expiry, check the job first. |
| HTTP 410 or the original has expired | Stop retrying. The original charge stands. Look for an existing copy below. |

**Already requested a transfer?** Find the same video in [your exports](https://minih3.dev/api-docs/en/exports_list), then [check its `export_id`](https://minih3.dev/api-docs/en/export_get) and open the destination file. For an earlier `store-v1` copy, [list saved assets](https://minih3.dev/api-docs/en/assets_list) and [get a fresh link](https://minih3.dev/api-docs/en/asset_get) for an active asset. Check other local project folders too. Keep private links out of shared logs. A new generation needs a new spending decision.

<a name="batch"></a>

### My batch exited with code 4

Video 34 reports an inconsistent receipt if a row lacks `attempt` or the `accepted` and `refused` counts are missing or inconsistent. **Some rows may already have been charged.** Keep the input list and all `.tasks*.json` receipts. Ask your agent to look up [the original batch](https://minih3.dev/api-docs/en/create_video_batch) with `GET /v1/videos?batch=…`, substituting the original name. Follow [all pages](https://minih3.dev/api-docs/en/list_videos) and match each row and attempt to its job and charge. Leave anything you cannot match open. Do not rerun the whole batch.

We checked both official clients with controlled download and batch responses, without submitting paid jobs. [Video 34 release notes](https://minih3.dev/api-docs/en/guides/agents#v34)

<a name="shopping"></a>

### I have a listing, no product photo yet

**Start with one product page.** A [product card](https://minih3.dev/api-docs/en/tool_product_card_v1#from-a-link) can tell you which colors have a photo and which prices are missing. If you already have verified facts and your own photo, [make the shot](product-shot.md) without buying product data.

1. [Create a limited key](../START.md#account) with access to the selected tool. Keep it on your machine. [Load the Chinese commerce pack with either video pack](../START.md#agent). Check that the agent actually sees Commerce 16 and Video 34, or review [what has changed since](https://minih3.dev/skill/latest.json). Ask before updating a working project.
2. [Check the price for your site](cost.md#listing). Use a full, public product page for one item. Remove tracking and private information. Short links, search results and store pages do not qualify. The link goes to an outside data service.
3. Give your agent the request below. Send the cleaned link only after deciding it may leave your device. If you prefer writing code, follow the [API example](https://minih3.dev/api-docs/en/tool_product_card_v1). Pick one route.

> Quote one product card for my listing. Wait for permission before sending anything. If I approve, request only that card asynchronously. Save the job ID privately and retrieve the same result. Show the returned market, currency, time and minimum order. For each variant, show its own photo availability, price type and missing fields. Stop there. Ask me which variant I want. No search, extra lookup, image download, upload or video yet.

**Check the card.** Match the market and currency before writing the script. Use `strict_market: true` to reject a mismatched market. Compare single, group, quantity tiers, original, discounted and shipping amounts separately. A missing price stays blank. A delivered card can cost money even when a variant lacks a price. Check image rights separately. Confirm permission and use a verified local image for [one photo](product-shot.md) or [a swap](product-swap.md).

**A variant is missing.** Only Taobao and AliExpress offer [a fill](https://minih3.dev/api-docs/en/tool_product_variants_v1). Use your delivered `card_id` within 24 hours, with `async: true`. Omit the URL and market settings. Taobao requires asynchronous requests even for an existing card. You pay the extra fee only if `added` lists new data. Sending a URL instead can buy a new card. On `nothing_more_to_fetch`, review the gaps with the seller.

**Still looking?** A [keyword search](https://minih3.dev/api-docs/en/tool_product_search_v1#then-card) sends the terms outside MiniH3. Each page with candidates costs extra. Only 1688, Pinduoduo, JD and Taobao offer another page. Use the returned `next_cursor` only after approving its cost. Check a listing only after picking one. [Picture search](https://minih3.dev/api-docs/en/tool_product_image_search_v1#consent) is limited to 1688, up to five candidates. It sends the image to an outside service. Get the picture owner's explicit permission first. Candidates and their listed prices need verification.

<a name="collect"></a>

#### I sent a request. Should I send it again?

**Keep the original ID.** For all four tools use `"async": true`. Save the `pd_` job ID from HTTP 202. [Check that same ID](https://minih3.dev/api-docs/en/tool_job) with `GET /v1/tools/jobs/{job_id}`, at least ten seconds apart. Follow a longer `Retry-After`. The first delivery of a billable result can charge the account. Use a key that may incur that charge. Keep the result privately and [check actual usage](https://minih3.dev/usage-logs). Results are kept for 24 hours. Collect finished jobs promptly. Uncollected results still count toward the three-job limit.

- `no_candidates` means an empty, unbilled page. `job_not_found` can mean expiry. Check usage before another order.
- `unknown tool` means stop and check availability. Ask the seller for the exact variant, a cleared photo, verified claims and price conditions. Enter only facts they can confirm.
- No ID after a timeout? Check the original request and usage. Do not submit again automatically.

We checked the official docs and prices and tested installing Commerce 16 with each Video 34 pack in a temporary project. The examples here do not claim a live order on every site.

<a name="retry"></a>

### Did my submission go through?

For `h3.py submit` keep `.h3-submits.json` in the original working directory. [Find the original job](../START.md#recover) before a retry. `list --idempotency-key` takes the original request key, never your API key. Keep command arguments private. With `unresolved`, wait. `not_found` can mean an expired key.

Video 33 and 34 stop for a damaged record, a failed initial save or a matching recorded request at least 24 hours old. **A missing file, another directory or `--new` can start a separate paid job.** Follow `--after` for every page of charges. Leave the total open if any page or receipt is missing. [Versions 32 and 33](versions.md#v33)

<a name="country"></a>

### Video 31 and Commerce 12 · Find a reference by country

The [TikTok list](https://minih3.dev/api-docs/en/tool_trending) is free. Check whether you got the weekly video chart or a hashtag list. Example videos under a hashtag can come from other countries. [Retrieving a clip](https://minih3.dev/api-docs/en/tool_fetch_tiktok_v1) is a separate charge and requires rights. Skip this if you already have a reference.

<a name="hosted"></a>

### Video 30 and Commerce 11 · Hand off a remake or send a finished file

**Have a plan already?** Ask your agent for an offer first. “Use my approved plan. Show the remaining segments, their total cost and where I'll review each one. Stop at the offer.” If you have only a photo, [start with a single shot](product-shot.md).

1. Use the `run` from `remake-v1` at `plan`. For [a free offer](https://minih3.dev/api-docs/en/guides/hosted-remake#offer), provide the spending cap `limit_usd` and omit `confirm`. Compare `quote.usd` for the remaining segments with that cap. Keep earlier costs separate. If you have approval for one segment only, stay at the offer.
2. **Choose where to review.** Use `approve_each` to check a product, face or line yourself after every segment. The default `approve_first` can continue without a second review once the first segment is accepted. Explicit `auto` skips even the first stop and can trigger a paid retry on a technical failure. [Compare review modes](https://minih3.dev/api-docs/en/guides/hosted-remake#modes).
3. **Start only with approval.** A confirmed `start` can submit paid videos. Each segment and redo counts toward the cap. The included technical checks do not verify product identity or likeness. Save `hosted_id` privately, use `get` to inspect progress and accept only the take you watched. If the start reply is lost, follow the [same-run recovery instructions](https://minih3.dev/api-docs/en/tool_remake_hosted_v1). Don't create a second run.

**Just need the file in your own storage?** You can use [transfer](https://minih3.dev/api-docs/en/exports_create) independently. Make one private, time-limited upload link locally for one file. Keep storage credentials on your machine. [Send one video first](https://minih3.dev/api-docs/en/guides/own-storage#first) and [check delivery](https://minih3.dev/api-docs/en/export_get). Open it in your storage before sending a batch. A length check confirms byte count only. MiniH3 lists transfer as free. Your storage provider may charge for requests and space.

[Official version 30 notes](https://minih3.dev/api-docs/en/guides/agents#v30) · [Who can see transfers](https://minih3.dev/api-docs/en/guides/start-and-billing#read-only-key) · [Check your active version](../START.md#refresh)

We verified the pack files and public API instructions. We haven't started a paid hosted run or sent files to a storage provider for this guide.

### Video 29 and Commerce 10 · Finish the shots you already have

- **A video on your computer.** [Upload a permitted MP4 or MOV privately](workflow.md#local) and pass its `upload_id` to breakdown. For a permitted public Kuaishou video, [retrieve a single clip](workflow.md#kuaishou) first. Retrieval and analysis have separate prices.
- **A few good shots.** [Join the shots and mix your own audio](finish.md). Each tool needs a compatible input. Claim the video result before reusing its ID. A local upload for analysis cannot go straight into the editor.
- **A label that has to match.** [Estimate the optional product and text checks](finish.md#checks) separately. Review the footage yourself even if the tool flags nothing.
- **Checking a bill.** [Look up billed seconds and resolution](api.md#lookup) when available. A [read-only key](https://minih3.dev/api-docs/en/guides/start-and-billing#read-only-key) can see account-wide media and usage. It cannot upload, run tools or collect their results.

**What we checked.** Both video pack installers, the read-only client estimate and billing fields on past video requests were checked separately. The editing, retrieval and optional checks here follow the official API documentation. They have not been tested as a paid end-to-end edit for this guide.

[Official version 29 notes](https://minih3.dev/api-docs/en/guides/agents#v29) · [See a complete workflow](https://minih3.dev/api-docs/en/guides/product-line) · [Choose a scene](../catalog/scenes.md)

### Get update checks on your next project

If you have Video 27 or earlier, or Commerce 8 or earlier, [upgrade manually once](../START.md#refresh). Starting with [Video 28 and Commerce 9](https://minih3.dev/api-docs/en/guides/agents#v28), the agent checks at first use in a session and asks before installing. An old copy stays on your machine. Compare `VERSION` with [the live manifest](https://minih3.dev/skill/latest.json) without a key. This change leaves API pricing unchanged. If a job is already running, keep its ID and [resume with status or fetch](../START.md#recover). There is no need to order a second clip to update the pack.

<a name="features"></a>

### Video 27 and Commerce 8 · Do I need to change anything?

- **Re-upload older audio first.** If you uploaded an MP3 or M4A before 20 Dec 2026, upload it again from your original file. Those uploads could be incomplete. WAV files and pictures are unaffected. The upload limit is now 2 GB per account.
- **Using a local photo?** The [single-file API example](api.md) sends one image in the video request. The [480p terminal example](../START.md#terminal) still takes a local file and handles uploads for you. [Check settings](https://minih3.dev/api-docs/en/guides/openai-tools#settings) before trying a third-party client.
- **Lost an edit response?** [Look up the latest adaptation](workflow.md#recover) with the adaptation ID. A saved record ID retrieves that particular version. Check which fields actually changed before generating.
- **Remaking several segments?** [Review and accept the first segment](remake.md#episode) before submitting the rest in order. If the next segment continues the same shot, accept the preceding segment and retrieve its last frame first. A long segment can split. Check the new quote, which includes up to one extra billed second per split. Compare close-ups to the reference yourself.
- **Need room sound without music?** [Choose the right sound check](product-shot.md#sound) and listen to the flagged interval. An optional paid check can miss a cue. The commerce pack now explains how to verify the result.

The feature list follows [the documented changes in video pack 27](https://minih3.dev/api-docs/en/guides/agents#v27). An API request format alone cannot establish compatibility with every app. The [live changelog](https://minih3.dev/api-docs/en/guides/agents#changelog) covers releases after this review.

## 中文

[快速开通和使用](../START.zh-CN.md) · [按技能包版本查](versions.zh-CN.md) · [仓库历史](../CHANGELOG.zh-CN.md) · [官方更新记录](https://minih3.dev/api-docs/zh/guides/agents#changelog) · [公开价](https://minih3.dev/api/pricing)

**2026 年 12 月 22 日核对 · 视频包第 34 版 · 电商包第 16 版。** 这里标的是本页核对过的版本。开新项目前请[核对实际加载的版本](../START.zh-CN.md#refresh)，安装更新前先征求同意。以下入口始终指向官网提供的包。[项目索引的调研日期](../research/survey.md)另计。

[中文视频包](https://minih3.dev/skill/minih3-video.tar.gz) · [英文视频包](https://minih3.dev/skill/minih3-video-en.tar.gz) · [中文电商包](https://minih3.dev/skill/minih3-ecommerce.tar.gz)

[找已完成的片子](#file-zh) · [核对批量回执](#batch-zh) · [看款式](#shopping-zh) · [取商品结果](#collect-zh) · [查视频原单](#retry-zh) · [地区榜单](#country-zh)

<a name="file-zh"></a>

### 已经完成，为什么没拿到文件？

**先保留任务号。** 用原账号[查原单和实扣](../START.zh-CN.md#recover)。本地没文件，也可能已经生成并扣费。

| 看到的状态 | 下一步 |
| --- | --- |
| `completed` 且没到 `expires_at` | 先在下载目录按任务号找。没找到就[只下载原单](api.md#download)。原片从生成完成起保留 24 小时。 |
| 下载返回 HTTP 409 和 `artifact_not_ready` | 看 `Retry-After`。等完仍早于到期时间，才等待并只重试下载。有效期不明就先查任务。 |
| HTTP 410 或原片已经到期 | 停止重试。原费用照常保留。按下方步骤找副本。 |

**申请过转存？** 在[转存列表](https://minih3.dev/api-docs/zh/exports_list)里按同一个任务号找，拿 `export_id` [查转存状态](https://minih3.dev/api-docs/zh/export_get)，再到自己的存储里打开文件。以前用 `store-v1` 存过的，在[资产列表](https://minih3.dev/api-docs/zh/assets_list)里找到仍有效的副本，再[取新下载链接](https://minih3.dev/api-docs/zh/asset_get)。也检查本机其他项目目录。私有链接别贴进共享日志。实在找不到，再决定是否付费重做。

<a name="batch-zh"></a>

### 批量提交退出码为 4

视频包 34 发现某行缺少 `attempt`、缺少 `accepted` 或 `refused`，或计数与明细对不上，会提示回执有问题。**部分行可能已经扣费。** 保留原清单和所有 `.tasks*.json` 回执。请助手用[原批次名](https://minih3.dev/api-docs/zh/create_video_batch)替换省略号，只查 `GET /v1/videos?batch=…`，[翻完所有页](https://minih3.dev/api-docs/zh/list_videos)。逐行核对尝试次数、任务号和实扣。对不上就留作待核，别重交整批。

我们用受控的下载和批量回包复核了中英文正式客户端，没有提交付费任务。[视频包 34 官方说明](https://minih3.dev/api-docs/zh/guides/agents#v34)

<a name="shopping-zh"></a>

### 只有商品链接，还没有商品图

**先查一张[商品卡](https://minih3.dev/api-docs/zh/tool_product_card_v1#from-a-link)。** 看哪款有图，哪款缺价。已有可靠资料和自家授权图，直接[试拍一镜](product-shot.md#中文)，可以省掉这笔查询费。

1. [创建限额密钥](../START.zh-CN.md#account)，只开所需工具的权限，密钥留在本机。[中文电商包搭配一个视频包](../START.zh-CN.md#agent)，让助手读实际加载的版本。这里核的是电商 16、视频 34。版本不同时先[查变化](https://minih3.dev/skill/latest.json)，旧项目升级前先征求同意。
2. [按站点看单价](cost.md#listing-zh)。只取一件商品的公开详情页，移除跟踪参数及个人信息。短链、搜索页、店铺页都不行。商品链接会发给外部数据服务。
3. 把下方要求交给助手。确认链接可以外发后再提供。自己写代码可直接看[接口调用示例](https://minih3.dev/api-docs/zh/tool_product_card_v1)，两条路选一条。

> 先报查一张商品卡的费用，等我批准再发。批准后只异步请求这张卡，私下留好任务号，查同一笔结果。列出实际市场、币种、读取时间和起订量。逐款告诉我有没有自己的图片、属于哪种价格、缺哪些值。到这里停下，让我挑款。先不搜索、不补查、不下载或上传图片、不出片。

**拿到卡先对市场和币种。** 希望市场不符时就停下，可加 `strict_market: true`。把单买价、拼单价、阶梯价、原价、促销价和运费分开。款式缺价就留空，部分缺价的卡也可能收费。图片链接不代表已获使用权。确认授权，拿到同一款的本地图，再[试拍单图](product-shot.md#中文)或[换进参考片](product-swap.md#中文)。

**少了款式怎么办？** 只有淘宝和速卖通可[另补一次](https://minih3.dev/api-docs/zh/tool_product_variants_v1)。在 24 小时内使用已交付的 `card_id`，带 `async: true`，不用链接或市场参数。淘宝用原卡补查也必须异步。`added` 有新增才收补查费。改传链接可能另买一张卡。遇到 `nothing_more_to_fetch`，让商家逐项核缺口。

**还在选货。** [关键词搜索](https://minih3.dev/api-docs/zh/tool_product_search_v1#then-card)会把关键词发给外部服务。每个有候选的页面单独计费。只有 1688、拼多多、京东、淘宝可翻页，确认费用后再用返回的 `next_cursor` 查下一页。先选一件，再决定是否查卡。[以图找货](https://minih3.dev/api-docs/zh/tool_product_image_search_v1#consent)只支持 1688，最多五条候选。图片会发给外部服务，必须先征得图片主人明确同意。候选与标价仍要核实。

<a name="collect-zh"></a>

#### 请求发出去了，要再发一次吗？

**先留好原编号。** 四种工具都建议带 `"async": true`。HTTP 202 时保存 `pd_` 任务号。用 `GET /v1/tools/jobs/{job_id}` [查同一笔](https://minih3.dev/api-docs/zh/tool_job)，间隔至少 10 秒。`Retry-After` 更长就按它等。第一次拿到应付费的结果时可能扣款，需要有相应扣费权限的密钥。结果保留 24 小时。完成后尽快领取并私下保存，按[用量记录](https://minih3.dev/usage-logs)核对实扣。最多同时占用三个任务名额，完成未领也占用。

- `no_candidates` 是空页，免费。`job_not_found` 可能是过期，先查历史扣款。
- `unknown tool` 时停下核可用范围。请商家提供确切款式、授权图、能证实的卖点和价格条件，只填能确认的内容。
- 超时没拿到编号，先追原请求和用量，别自动重发。

我们核对了正式文档、公开价和两个视频包 34 分别搭配电商包 16 在临时项目中的安装。尚未逐站验证实际交付。

<a name="retry-zh"></a>

### 提交超时，原单受理了吗？

用 `h3.py submit` 时保留原运行目录里的 `.h3-submits.json`。重试前先[找原单](../START.zh-CN.md#recover)。`list --idempotency-key` 填原请求键，切勿填 API 密钥。不要公开进程参数。`unresolved` 先等。`not_found` 也可能是请求键过期。

视频包 33 和 34 遇到记录损坏、首次保存失败，或同一笔记录满 24 小时，会停止。**记录丢失、换目录或使用 `--new` 可能另开付费单。** 按 `--after` 翻完所有页，缺页或缺回执时总额待核。[第 32 和 33 版说明](versions.zh-CN.md#v33)

<a name="country-zh"></a>

### 视频包 31 和电商包 12 · 按国家找参考片

[查看 TikTok 榜单](https://minih3.dev/api-docs/zh/tool_trending)免费。先看拿到的是视频周榜还是标签榜，标签里的例子可能来自别国。[取回一条片](https://minih3.dev/api-docs/zh/tool_fetch_tiktok_v1)需要授权，另算费用。已有参考片就跳过。

<a name="hosted-zh"></a>

### 视频包 30 和电商包 11 · 让 MiniH3 接着复刻，或把成片送到自己的存储

**已有复刻计划**　先让助手报价。可以直接说「用我确认过的计划，列出剩下几段、总价以及每段在哪儿等我验片。给我方案后停下。」只有商品图就[先试一镜](product-shot.md#中文)。

1. 用 `remake-v1` 做到 `plan` 返回的 `run`，给定费用上限 `limit_usd`，省略 `confirm`，[只取方案不收费](https://minih3.dev/api-docs/zh/guides/hosted-remake#offer)。`quote.usd` 是剩余段落的预计费用，已经花过的钱另计。只获准试一段时就停在报价处。
2. **挑选验片时机。** 商品、人物或台词不能错就用 `approve_each`，每段都先看。默认 `approve_first` 在首段通过后可以连续做完其余各段。明确选 `auto` 连首段也不会等你看，遇到技术问题还可能自动付费重做一次。[比较三种方式](https://minih3.dev/api-docs/zh/guides/hosted-remake#modes)
3. **同意后才启动。** 确认 `start` 后就可能开始付费生成，每段和重做都计入上限。附带的技术检查不核商品和人脸。私下保存 `hosted_id`，用 `get` 查进度，验过哪条就确认哪条。如果启动后断线，按[托管接口说明](https://minih3.dev/api-docs/zh/tool_remake_hosted_v1)用原请求找回同一次托管，别另开一单。

**只想转存成片**　可以单独[发起转存](https://minih3.dev/api-docs/zh/exports_create)。在本机为每个文件生成专用、限时的上传链接，存储密钥留在本机，链接也要保密。[先送一条](https://minih3.dev/api-docs/zh/guides/own-storage#first)，[查交付状态](https://minih3.dev/api-docs/zh/export_get)，去自己的存储里打开确认后再送整批。回执只写长度一致时，仅代表字节数相同。MiniH3 转存免费，存储服务商可能收请求费和空间费。

[官方第 30 版说明](https://minih3.dev/api-docs/zh/guides/agents#v30) · [谁能看转存记录](https://minih3.dev/api-docs/zh/guides/start-and-billing#read-only-key) · [查实际加载的版本](../START.zh-CN.md#refresh)

本页核对了技能包文件和公开接口说明。未为此页实际启动付费托管或向外部存储传送文件。

### 视频包 29 和电商包 10 · 手上的镜头可以接着做什么

- **本地有参考片**　有权使用的 MP4、MOV 可[私下上传](workflow.md#local)，用 `upload_id` 拉片。快手可先[取有授权的单条](workflow.md#kuaishou)，抓取和拉片分开计费。
- **已有几段好镜头**　[拼接镜头、放入自己的人声和配乐](finish.md#中文)。每步确认片源要求，先领到视频结果，再把编号交给下一步。本地视频的拉片上传编号不能直接拿去剪拼。
- **商品或文字不能错**　两项[可选检查](finish.md#checks)各自计费。即使没有标出问题，也要亲自对片。
- **想核账**　[查任务](api.md#lookup)时能看到有记录的计费档位和秒数。[只读密钥](https://minih3.dev/api-docs/zh/guides/start-and-billing#read-only-key)能看全账号的素材和用量，不能上传、调用工具或领取工具结果。

**核对范围**　中英文视频包均已安装验证，另核了客户端只读估价和已有视频任务的计费字段。剪辑、抓取和商品文字检查按正式文档整理，本指南尚未付费跑完整后期流程。

[官方第 29 版变动](https://minih3.dev/api-docs/zh/guides/agents#v29) · [从一批镜头到一条成片](https://minih3.dev/api-docs/zh/guides/product-line) · [按场景开始](../catalog/scenes.md#中文)

### 新项目先查版本

视频包第 27 版及以下、电商包第 8 版及以下，需要[先手动更新一次](../START.zh-CN.md#refresh)。从[视频包 28 和电商包 9](https://minih3.dev/api-docs/zh/guides/agents#v28)开始，助手在每个会话首次使用前检查新版，经你同意才更新，并在本地保留旧包。也可用[免密钥版本清单](https://minih3.dev/skill/latest.json)核对实际使用的 `VERSION`。此次更新没有改变 API 单价。手里有进行中的任务，保留原编号[查状态或取片](../START.zh-CN.md#recover)，升级技能包无需重做视频。

<a name="features-zh"></a>

### 视频包 27、电商包 8 · 哪一步有变化？

- **先处理旧音频。** 2026 年 12 月 20 日以前上传的 MP3 或 M4A 可能保存不完整，请从原文件重新上传。WAV 和图片不受影响。每个账号的上传总量上限现为 2 GB。
- **只有本地商品图。** [单图直传 API 示例](api.md#中文)可以随视频请求提交一张图。[480p 终端示例](../START.zh-CN.md#terminal)仍可直接填本地路径，脚本代办上传。接第三方客户端先[核对设置](https://minih3.dev/api-docs/zh/guides/openai-tools#settings)。
- **改编超时。** 直接用改编编号[找回最新版](workflow.md#recover-zh)。旧记录号只会取回对应版本。核对实际改动后再出片。
- **复刻多段。** [先看并接受第一段](remake.md#episode-zh)，余下逐段按顺序提交。接拍同一镜头时先验收前段并取尾帧。长段可能拆开，每拆一次最多多计 1 秒，已含在新报价里。近景和特写仍要对照原片。
- **保留环境声、去掉配乐。** [选择声音要求](product-shot.md#sound-zh)后听一遍提示的时间段。可选付费质检可能听错，电商包也补充了这一步的验收方法。

上述功能依据[视频包第 27 版说明](https://minih3.dev/api-docs/zh/guides/agents#v27)整理。接口支持一种请求格式，仍需逐个验证第三方应用。核对日之后的变化见[官方最新说明](https://minih3.dev/api-docs/zh/guides/agents#changelog)。
