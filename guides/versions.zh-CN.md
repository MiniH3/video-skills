# MiniH3 技能包版本说明

[English](versions.md) · [中文首页](../README.zh-CN.md) · [第一次使用](../START.zh-CN.md) · [最近变化](updates.md#中文) · [仓库历史](../CHANGELOG.zh-CN.md)

**2026 年 12 月 30 日核对 · 视频包 41 · 电商包 20** 先让 AI 智能体读出实际加载目录的 `VERSION`，再与[官方版本清单](https://minih3.dev/skill/latest.json)对照。中英文视频包用同一套版号，中文电商包单独编号。这里的版号只指技能包，和 MiniMax H3 模型、GitHub 仓库标签分开。

## 我现在该做什么？

- **视频包 27 及以下，或电商包 8 及以下**　[备份并手动升级一次](../START.zh-CN.md#refresh)，重新加载后核对版本。视频包 28 和电商包 9 起，智能体在每次会话首次使用技能前检查更新，安装前先征求同意。
- **沿用旧声音样本**　2026 年 12 月 20 日以前上传的 MP3、M4A 请从原文件重新上传。WAV 和图片不受影响。[查看第 27 版](#v27)
- **已有任务在跑**　保留原编号[查进度和取片](../START.zh-CN.md#recover)。升级技能包无需重新提交。新请求可能再扣费。
- **已有几段好镜头**　从[剪拼与配乐](finish.md#中文)开始，先核对可接收的素材和每一步费用。只想先看效果，可[下载六条去声试片](../examples/field-test/README.zh-CN.md)。

[41 三个用法](#v41) · [电商 20](#commerce20) · [40 找原片](#v40) · [39 分镜图与交接](#v39) · [38 只有 Plus](#v38) · [37 查权限与文件](#v37) · [电商 19 备图](#commerce19) · [36 取回整批](#v36) · [电商 18 纠正商品](#commerce18) · [35 看懂报错](#v35) · [34 找成片](#v34) · [电商 16 核对安装](#commerce16) · [电商 15 选款](#commerce15) · [33–32 查单与核账](#v33) · [31 地区榜单](#v31) · [30 托管与转存](#v30) · [29–26 后期与检查](#v29) · [25–21 交付与排队](#v25) · [20–15 剧本与请求](#v20) · [14–10 文档与拉片](#v14) · [9–3 改编与参考图](#v9)

以下按[官方更新记录](https://minih3.dev/api-docs/zh/guides/agents#changelog)逐版选出会影响实际操作的变化。每版下方都能点开完整说明。记录从第 3 版开始。电商包另按[官方清单](https://minih3.dev/skill/latest.json)和包内版本核对。旧版行为可能已经改变，执行前以[当前说明](updates.md#中文)和[实时公开价](https://minih3.dev/api/pricing)为准。后期全流程按文档整理，[生成实测](../examples/field-test/README.zh-CN.md)另列。

<a name="v41"></a>

## 视频包 41 · 上架图、常用资料和投放结果

- **有商品照片。** 先看[一套五张图怎么做](updates.md#listing-zh)，确认两个场景背景的总价。
- **做系列。** 在[本机目录](updates.md#brand-zh)里挑出这次要复用的资料。
- **广告已经投放。** 用同一时段、同一目标看[导出表](updates.md#ads-report-zh)。

[官方说明](https://minih3.dev/api-docs/zh/guides/agents#v41) · [核对实际加载的文件](../START.zh-CN.md#refresh) · [视频先问价](api.md#quote)

<a name="commerce20"></a>

## 电商包 20 · 只有中文

有商品链接、想选款或换品时，把中文电商包 20 和一个视频包 41 装在同一层。视频包可选中文或英文，实际调用由它发出。已有商品照片、只做上架图时，直接用视频包的[上架图流程](updates.md#listing-zh)。

先核对两个目录的 `VERSION` 和[官方清单](https://minih3.dev/skill/latest.json)。查商品、做场景图、拍视频[分步计价](cost.md#listing-zh)，先确认需要哪几步。

<a name="v40"></a>

## 视频包 40 · 同一个镜头有两份，打开哪份？

在有效期内[按原单取片](updates.md#single-file-zh)，看命令最后打印的路径。已有的非空文件会保留，不同的成片可以另存到旁边。零字节占位文件可能会被完整成片替换。

视频包 40 会在保存前检查下载内容。收到空视频或残缺内容时，会免费再取一次，不会重新生成。本次更新没有改价。

- **下载中断**，先备份临时文件。文件名带 `.unchecked` 的副本也要备份，使用或删除前先打开检查。有 FFmpeg 时会尝试解码整条视频。没有时只核长度和结构。
- **多个镜头**，按原来的清单[检查整批下载](updates.md#fetch-batch-zh)。退出码为 5 时，正确副本可能已另存，先看路径。
- **分镜图没收全**，脚本会再取。缺图先[查原记录](storyboard.md#stills-zh)，避免重复付费出图。

我们用两笔旧单验过。一条在同名文件旁另存，另一条在下载到 128 KiB 时中断，续取只传剩余部分。两条都和原片逐字节一致。

[官方第 40 版说明](https://minih3.dev/api-docs/zh/guides/agents#v40) · [核对智能体实际加载的包](../START.zh-CN.md#refresh)

<a name="v39"></a>

## 视频包 39 · 拍之前能先看构图吗？

- 用 `stills.py` [按镜头看图价](storyboard.md#stills-zh)。12 月 24 日两张图报价共 0.0548 美元，图片单独计费。这次只查到报价。开场要两人同框，第一张参考图先用两人都在场的版本，出片后再查第 0 帧。
- 用 `draft.py` [拿刺猬片段试交接](finish.md#handoff-zh)。时间线、素材与清单一起交。传入 SRT 时，字幕是单独的文件。我们核了文件与时间点，尚未在具体剪辑软件里导入。
- [找回做好的视频](updates.md#single-file-zh)。取回较慢且持续收到数据时能看到进度。新版 curl 提交示例加了 `Idempotency-Key`，断线后仍应[先查原单](updates.md#retry-zh)。升级无需重交旧任务。

[官方第 39 版说明](https://minih3.dev/api-docs/zh/guides/agents#v39) · [核对智能体实际加载的包](../START.zh-CN.md#refresh)

<a name="v38"></a>

## 视频包 38 · 只有 Plus，为什么上次检查没通过？

37 版省略型号时会查标准版。只开了 Plus 的密钥可能因此停下。38 版的 `h3.py check` 会列出可用型号和 5 秒参考价，只有 Plus 也可以通过。要拍商品示例，请[单独核对 Plus](../START.zh-CN.md#check-plus)。指定型号未开通，仍返回退出码 1。检查免费，不上传图片。

提交返回 `permission_denied` 时，让 AI 智能体列出可用型号、输入要求和价格，等你同意再换。若已用 Grok 拉片，先[区分处理中和明确失败](workflow.md#resume-analysis)。[官方变更](https://minih3.dev/api-docs/zh/guides/agents#v38)

我们用真实只读接口取得可用型号和公开价，再让两种语言的 38 版客户端在断网环境读取这些结果。默认检查、指定 Plus 都通过，指定未开通的标准版会停下。没有为此提交新片。

<a name="v37"></a>

## 视频包 37 · 开拍前能用哪种模型？

让 AI 智能体先[免费查 Plus](../START.zh-CN.md#check-plus)。在技能包外单独建工作目录。只有 Plus 时，每段都要图，选 480p 或 768p。价格目录包含多款模型，实际可用范围看本机密钥。卡在配置时可直接登录[客服](https://minih3.dev/support)提问，别附密钥。

[批量下载](updates.md#fetch-batch-zh)会在成片目录保留 `.h3-films.json`。如果出现退出码 5，先看脚本指出的文件及另存路径，保留原件。只有确定有误才把文件移走。旧任务继续用原编号，取片不用另付生成费。[官方说明](https://minih3.dev/api-docs/zh/guides/agents#v37)

<a name="commerce19"></a>

## 电商包 19 · 从款式到每段参考图

配一个 37 版或更新的视频包。核准款式后，按[每个镜头](product-shot.md#中文)准备有权使用的图。多款商品分别估价。已有图片时可跳过付费查商品。[选款与费用](updates.md#shopping-zh)

<a name="v36"></a>

## 视频包 36 · 一次取回做好的镜头

[按原批次名下载](updates.md#fetch-batch-zh)。每条成片从完成起各保留 24 小时。每批单独用一个目录，按任务号验片。单条下载中断时，先备份临时文件，再在同一目录按原号运行 `fetch`。我们对两条已付费的原单做了中断续取，结果与原片逐字节一致。

开工前先报总价，需要重做时单独确认。跨天项目先[保存复刻进度](remake.md#pause-zh)。要 VTT 字幕就[第一次一起选](finish.md#captions)。[官方记录](https://minih3.dev/api-docs/zh/guides/agents#v36)还补了 Windows 密钥设置和复刻进度保护。已有接口的公开单价不变。

<a name="commerce18"></a>

## 电商包 18 · 视频里商品画错了

[先对照原图和结果](product-shot.md#product-fix-zh)，请 AI 智能体分别报出每种改法的费用。重新查商品、再拍一条、付费质检是不同订单。中文电商包搭配任一语言的视频包 36。[本次说明](https://minih3.dev/api-docs/zh/guides/agents#v36)

<a name="v35"></a>
<a name="commerce17"></a>

## 视频包 35 和电商包 17 · 看懂报错，保留原单

[视频包 35](https://minih3.dev/api-docs/zh/guides/agents#v35)改用简短错误摘要。提交后读不到编号时保留原目录和幂等键，[先查原单](updates.md#retry-zh)。状态读不出或取消未确认，都按结果待核处理。确有支持需要才用 `--save-raw` 存到新的私密文件里，切勿贴到公开讨论。电商包 17 更新了安装脚本。

<a name="v34"></a>

## 视频包 34 · 找已完成的片子

[找原片或已有副本](updates.md#file-zh)。[批量回执对不上](updates.md#batch-zh)时先核对已受理的行。包内 `references/tools.md` 也补上了[四类商品查询](updates.md#shopping-zh)。[官方记录](https://minih3.dev/api-docs/zh/guides/agents#v34)确认本次接口和单价不变。

<a name="commerce16"></a>

## 电商包 16 · 看 AI 智能体在用哪份包

配合视频包 34，智能体先[在本机核对实际目录](../START.zh-CN.md#refresh)。原来的任务回原目录查，回执留在原处。另建项目只做新任务。[同次更新的视频包](#v34)

<a name="commerce15"></a>

## 电商包 15 · 先看要拍的是哪一款

[从一件商品开始](updates.md#shopping-zh)。用公开链接查商品卡，有需要再补款式。也可以先用关键词找候选，或经图片主人同意后在 1688 以图找货。[按站点分别计费](cost.md#listing-zh)。已经拿到商品任务号，按[原编号取结果](updates.md#collect-zh)。有自己核准的商品资料和图片，原流程仍能用。

[官方商品卡说明](https://minih3.dev/api-docs/zh/tool_product_card_v1) · [核对实际安装](../START.zh-CN.md#agent)

<a name="v33"></a>

## 视频包 33 · 超时后只查原单

[从原目录查单](updates.md#retry-zh)。新请求键存不进去，或旧记录损坏、读不了，脚本会在上传前停下。保留记录时，相同请求满 24 小时会以 3 退出。删掉文件或换目录仍可能发起新任务。

`list --idempotency-key` 可以只读查单。后续页缺失或重复，合计标待核。批量返回空任务号，或没有任务也没有报错，都会停止验收。电商包 14 补上[英文视频客户端的装法](../START.zh-CN.md#agent)。

[官方第 33 版说明](https://minih3.dev/api-docs/zh/guides/agents#v33)

<a name="v32"></a>

## 视频包 32 · 提交中断怎么查，费用怎么算

先[找回原单](updates.md#retry-zh)。私下保留提交记录，查完每页金额，批量回执每次单独保存。本地图片会在上传前检查尺寸。本版说明写明接口和单价未变。

核对视频包 32 时，[下载清单](https://minih3.dev/skill/latest.json)与电商包内的版本都写 13。电商说明仍用中文，可[配中文或英文视频客户端](../START.zh-CN.md#agent)。

[官方第 32 版说明](https://minih3.dev/api-docs/zh/guides/agents#v32)

<a name="v31"></a>

## 视频包 31 · 按国家找参考

电商包同步到第 12 版。[请 AI 智能体查一份地区榜单](updates.md#country-zh)，先分辨返回的是哪种。研究当地的热门视频可以看周榜。找选题可以看热门标签，其中的示例片可能来自任何国家。手上已经有授权片，可以[从换品开始](product-swap.md#中文)。

查询免费。[抓取一条 TikTok 视频](https://minih3.dev/api-docs/zh/tool_fetch_tiktok_v1)单独收费。本版没有调单价。

[官方第 31 版说明](https://minih3.dev/api-docs/zh/guides/agents#v31)

<a name="v30"></a>

## 视频包 30 · 计划交给 MiniH3 跑，成片可以送到自己的存储

电商包同步到第 11 版。托管复刻请[先看方案和费用上限](updates.md#hosted-zh)。托管流程和附带的技术检查不另收费，视频段和重做都计费。商品细节不能错时选 `approve_each`，逐段自己验。

转存先送一条，确认在自己的存储里能打开。存储密钥和上传链接都要保密。只读密钥也能看到哪些视频已转存。

[官方第 30 版说明](https://minih3.dev/api-docs/zh/guides/agents#v30)

<a name="v29"></a>

## 视频包 29 · 把几条好镜头剪成片

电商包 10 增加了后期指南。可以[剪片、拼接 2 到 30 段、加人声和自备配乐](finish.md#中文)。领取上一步的结果后，可以把结果编号交给支持它的下一个工具。自己的 MP4 或 MOV 能[上传拉片](workflow.md#local)，这个上传编号不能直接交给剪辑。快手支持[单条抓取](workflow.md#kuaishou)。

商品和文字[检查](finish.md#checks)各自加收费用，仍要自己看片。[查任务](api.md#lookup)时，如果有 `billed_resolution` 和 `billed_seconds`，按这两项核账。只读密钥能看全账号的媒体和用量，仍须保密。

[官方第 29 版说明](https://minih3.dev/api-docs/zh/guides/agents#v29)

<a name="v28"></a>

## 视频包 28 · 让 AI 智能体先查版本

电商包 9 同步加入版本检查。每个会话第一次使用前，智能体先查新版，经你同意才安装，旧包保存在本机。若仍在用视频包 27 或电商包 8 及更早的版本，先[手动更新一次](../START.zh-CN.md#refresh)。

[官方第 28 版说明](https://minih3.dev/api-docs/zh/guides/agents#v28)

<a name="v27"></a>

## 视频包 27 · 旧声音样本需要处理

**2026 年 12 月 20 日以前上传的 MP3、M4A 声音样本请用原文件重新上传。** WAV 和图片不受影响。电商包 8 说明了怎么[核对配乐](product-shot.md#sound-zh)。`no_music` 允许有对白和环境声，`silent` 才要求无声。

新增[表单传图](api.md#中文)，改编掉线可[按编号找回最新版](workflow.md#recover)。复刻先[只交首段](first-segment.md#中文)，验收后再按序交其余各段。需要接同一镜头尾帧的段落先等上一段通过。长段拆分可能增加计费秒数，先看新报价。

[官方第 27 版说明](https://minih3.dev/api-docs/zh/guides/agents#v27)

<a name="v26"></a>

## 视频包 26 · 拉错一刀，可以自己改

手动改切点会生成新的拉片编号，保留前后两个编号。可从[自己的文字开始改编](workflow.md#text)，也可用已有视频任务号拉片。电商包 7 开始说明片段检查的范围。基础检查能提示黑屏、冻结等问题。商品和文字另见[第 29 版](#v29)。

[官方第 26 版说明](https://minih3.dev/api-docs/zh/guides/agents#v26)

<a name="v25"></a>

## 视频包 25 · 到期前留好原片

存视频可选 7、30 或 90 天，按片长收费。需要时先查已存列表和到期时间。收到 `already_stored` 或 `already_extended` 先核对记录，`again` 可能再付一次。

[官方第 25 版说明](https://minih3.dev/api-docs/zh/guides/agents#v25)

<a name="v24"></a>

## 视频包 24 · 字幕也可以单独交付

[加字幕](finish.md#captions)可拿到带字幕的视频及 SRT、VTT。手里有定稿台词就用它对时间，再检查名字和第一句的入点。

[官方第 24 版说明](https://minih3.dev/api-docs/zh/guides/agents#v24)

<a name="v23"></a>

## 视频包 23 · 先选定要取的那一条

视频号新增单条抓取和频道最近 30 条列表。先从列表选对片子，再核对使用权限。能取到视频不等于拿到了改编许可。

[官方第 23 版说明](https://minih3.dev/api-docs/zh/guides/agents#v23)

<a name="v22"></a>

## 视频包 22 · 批量提交以后断线了

一次最多可提交 100 个镜头，支持单条重做和带签名的完成通知。网络中断先按原 `Idempotency-Key` [查有没有受理](api.md#lookup)，再决定是否补交。

[官方第 22 版说明](https://minih3.dev/api-docs/zh/guides/agents#v22)

<a name="v21"></a>

## 视频包 21 · 等得久，先看排队位置

Plus 增加排队和生成开始前取消任务的功能。用原任务号看 `metadata.queue_position`。先核对模型和任务状态，别把排队当失败，也别假定所有模型都能取消。

[官方第 21 版说明](https://minih3.dev/api-docs/zh/guides/agents#v21)

<a name="v20"></a>

## 视频包 20 · 一句台词，到底谁来说？

复刻会提示说话人不确定、台词偏离剧本和段落过挤。遇到 `line_speaker_unsure`，先对照剧本确认谁在镜头里，再改归属。检查 `crowded_segment` 提示的片段有没有漏词。

[官方第 20 版说明](https://minih3.dev/api-docs/zh/guides/agents#v20)

<a name="v19"></a>

## 视频包 19 · 改了人，旧招牌还在吗？

`edits` 能一次改多个已有内容。读返回的 `notices`，看哪些镜头还留着旧角色、原地点或招牌。报价里的 `film_seconds` 是预计成片长度，拼好后用 `final.cuts` 看各段实际留了多久。

[官方第 19 版说明](https://minih3.dev/api-docs/zh/guides/agents#v19)

<a name="v18"></a>

## 视频包 18 · 照片只在电脑上

官方脚本加入了本地文件上传和更长的等待时间。对照[终端示例](../START.zh-CN.md#terminal)，上传前核对图片和授权范围。提交后保存任务号，文件准备中就继续查同一单。

[官方第 18 版说明](https://minih3.dev/api-docs/zh/guides/agents#v18)

<a name="v17"></a>

## 视频包 17 · 改了剧本，怎么还在拍旧版？

复刻沿用改编中指定的说话人。看到 `adapt_newer_version`，先[找回最新版](workflow.md#recover)，对照已批准的编号和版本号。`edits_not_in_prompt` 表示这次改动不会写进提示词。

[官方第 17 版说明](https://minih3.dev/api-docs/zh/guides/agents#v17)

<a name="v16"></a>

## 视频包 16 · 台词塞不进镜头

中英文台词在报价确认前会有时长提示。`speech_over_length` 会指出差几秒。先删词或延长镜头，再看报价。另有一处文档更正，视频提交成功时从 `id` 读任务号。

[官方第 16 版说明](https://minih3.dev/api-docs/zh/guides/agents#v16)

<a name="v15"></a>

## 视频包 15 · 参考图没用上，先查字段

提交时会拒绝一批容易误写的参考图和音频字段。对照[当前请求示例](api.md#中文)。取片遇到 `artifact_not_ready` 要先看过期时间，`artifact_expired` 表示原文件已过期。复刻只有续拍同一长镜头才考虑用尾帧。

[官方第 15 版说明](https://minih3.dev/api-docs/zh/guides/agents#v15)

<a name="v14"></a>

## 视频包 14 · 先查文档，无需密钥

知识库内容并入公开 API 文档。AI 智能体通过 MCP 的 `search` 和 `read_article` 查文档无需密钥。运行生成或其他需要授权的操作前，另行核对权限和价格。

[官方第 14 版说明](https://minih3.dev/api-docs/zh/guides/agents#v14)

<a name="v13"></a>

## 视频包 13 · 第一段发出前定横竖屏

复刻默认跟参考片方向走。要换横竖屏就在 `start` 或 `plan` 里设 `orientation`，清晰度档位用 `quality`。首段发出后方向就锁定了。

[官方第 13 版说明](https://minih3.dev/api-docs/zh/guides/agents#v13)

<a name="v12"></a>

## 视频包 12 · 别替原片猜名字

拉片更谨慎地标记原始拼法，找不到唯一出处时可留空。涉及骑乘动物时先核对它是需要跟踪的资产还是背景。只写了名字的短句也要看片确认语境。

[官方第 12 版说明](https://minih3.dev/api-docs/zh/guides/agents#v12)

<a name="v11"></a>

## 视频包 11 · 听不清的词先留空

拉片把不确定的听写放进 `candidate_text`。交付检查还会提示帧率不均、画外音归属等疑点。先听原片再定稿。重新拉旧片前先核费用，已有改编不会跟着自动更新。

[官方第 11 版说明](https://minih3.dev/api-docs/zh/guides/agents#v11)

<a name="v10"></a>

## 视频包 10 · 先理清结构，再看角色

拉片加入分幕、反复出现的意象和台词判断依据。用 `delivery_basis` 分辨看见嘴在动还是推断。改编若把两个人并成一个，可用 `split_cast` 拆开。

[官方第 10 版说明](https://minih3.dev/api-docs/zh/guides/agents#v10)

<a name="v9"></a>

## 视频包 9 · 先看建议，再决定用什么配方

拉片后可以先看配方推荐及预期效果，再决定要不要在改编清单里确认。没有确认就不要替用户选。

[官方第 9 版说明](https://minih3.dev/api-docs/zh/guides/agents#v9)

<a name="v8"></a>

## 视频包 8 · 删角色前查引用

改编可以合并或移除角色、改场景、补台词和拆台词。遇到 `cast_in_use`，按返回的引用找到涉及的镜头，再决定改归属还是合并。

[官方第 8 版说明](https://minih3.dev/api-docs/zh/guides/agents#v8)

<a name="v7"></a>

## 视频包 7 · 一部剧，多集共用设定

整剧改编可让各集共用一份[角色和设定](remake.md#series-zh)。拉片明细开始列出各项费用。只完成一部分时，先查交付记录，再判断能否用 `fill_missing` 补缺。

[官方第 7 版说明](https://minih3.dev/api-docs/zh/guides/agents#v7)

<a name="v6"></a>

## 视频包 6 · 下一镜里，道具变过了吗？

拉片可以记录视线、姿势、动作原因和道具状态。比如苹果被咬了一口，下一段的参考图就要保留那个缺口。复刻可能要求提供 `prop_state` 参考图。

[官方第 6 版说明](https://minih3.dev/api-docs/zh/guides/agents#v6)

<a name="v5"></a>

## 视频包 5 · Plus 需要参考图

视频包加入 `minimax-h3-ref2va-plus` 的用法。直接生成至少要一张参考图，复刻时每段都要准备。先看[单图实测](../examples/field-test/README.zh-CN.md)，再用自己的图片[估价](cost.md#中文)。

[官方第 5 版说明](https://minih3.dev/api-docs/zh/guides/agents#v5)

<a name="v4"></a>

## 视频包 4 · 先把改编意图问清楚

改编清单把角色、地点、语言、时长和画风等选择放到制作前。先[写清哪些能改、哪些要保留](workflow.md#adapt)。拉片也增加了模型选择，选择前要核对应的费用。

[官方第 4 版说明](https://minih3.dev/api-docs/zh/guides/agents#v4)

<a name="v3"></a>

## 视频包 3 · 动物也是角色

拉片和改编开始区分人、动物和拟人动物。长镜头拆段时先看报价里多出的秒数。准备分镜时，标好同一只动物在前后两段的动作和位置。

[官方第 3 版说明](https://minih3.dev/api-docs/zh/guides/agents#v3)

---

[核对与升级](../START.zh-CN.md#refresh) · [实际调用](product-shot.md#中文) · [拍错了怎么改](problems.md#中文) · [仓库历史](../CHANGELOG.zh-CN.md)
