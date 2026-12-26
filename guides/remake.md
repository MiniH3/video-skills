# Remake a scene, an episode or a series · 复刻一个动作、改一集或做整剧

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [Restaging projects](../catalog/remake.md) · [Estimate](cost.md) · [Check Plus access](../START.md#check-plus) · [免费核对 Plus 权限](../START.zh-CN.md#check-plus)

**Ask your agent for a quote**　[A rover crests a dune $0.072](../examples/make.md#race) This starts from a photo. Follow the steps below to work from footage.

**Worked edit / 跟做**　[Restage / 复刻节奏](../workflows/07-restage.md) · [Cut points / 核剪点](../workflows/02-breakdown.md) · [Submit and retrieve one segment / 首段下单到取片](first-segment.md)

[One episode](#episode) · [Multiple episodes](#series) · [One replacement shot](retake.md) · [中文](#中文)

**Start with a clip** · [Set up MiniH3](../START.md#account) → [Analyze an authorized reference](workflow.md#breakdown) → [Prepare the first segment](workflow.md#remake).

**Choose what to keep.** Write down the event and its timing. Record what must change and what you have permission to use. A public link alone does not establish permission.

| Decision | Original planning exercise | Your new version |
| --- | --- | --- |
| Keep the order | [Search, turn, reveal](../examples/mitten/README.md) | Search, unfold, reveal |
| Replace the setting and action | Laundry basket, mitten, paper star | A florist uncurls a leaf. A droplet rolls onto a receipt. |
| Check the result | Star stays hidden until the turn | No droplet on the receipt until the leaf opens |

The [reelbench-skills timing example](https://github.com/eternityspring/reelbench-skills/blob/8d8444894524c9beedbf8815dab517afb3ce3cbe/skills/video-shots/references/schema.md#L37-L41) shows adjacent shot boundaries. Use the reference to discuss pacing. Label any rights to use the images and audio separately.

<a name="episode"></a>

## Adapt one episode

[Open the segment workflow](workflow.md#remake) · [Check the model before planning](../START.md#check-plus) · [Set up MiniH3](../START.md#account)

Use the [MiniH3 episode workflow](https://minih3.dev/api-docs/en/guides/remake-flow) with a video you have permission to adapt. Approve the outline, script and shots as you go. An agent makes the individual calls. You can stop at the storyboard.

1. [Break it down](breakdown.md), [adapt the story](adapt.md) and [confirm the boards](storyboard.md). For an authorized product video, see the [MiniH3 product replacement guide](https://minih3.dev/api-docs/en/guides/ecommerce-tiktok).
2. Review the [remake plan](https://minih3.dev/api-docs/en/tool_remake_v1). Choose references deliberately. Check segment lengths, model, required media and expected charges. Preserve each new run state privately. Only pay after confirming the scope.
3. Submit only segment 1. Watch it and record your approval if it works. Submit the rest in order. A continuation of the same shot needs the preceding segment accepted and its last frame retrieved first. For other segments you can proceed once the previous submission is recorded. Check the joins and sound before assembly.

A long section can split into more segments. Each split can add up to one billed second, already included in the quote. Check the current plan and the framing of close-ups. [Recover an edit](workflow.md#recover) before ordering a redo.

**What counts as a second?** For the 480p example, a planned five-second segment is about US$0.060. A three-second action inside a five-second segment still uses the five billable seconds. Each segment uses 5–15 integer seconds. See [the worked budget](cost.md) for analysis, adaptation and repeats. Keeping one beat is an editorial choice you check yourself.

<a name="pause"></a>

**Continuing tomorrow?** Keep your private `run.json`, approved script, asset bindings, receipts and original files. Download completed clips within 24 hours. Keep an [export of records](https://minih3.dev/api-docs/en/tool_records) separately from temporary links. On return, check which jobs finished and which files open. Quote only missing work and get approval before another generation. [Video 36](versions.md#v36) also protects the progress file on errors.

**Need a correction?** If segment 2 has the wrong line, check the speaker and script first. Review the cost of generating that segment again, then join the accepted segments and check the dialogue at both cuts. For an existing edit with one bad shot, [keep the surrounding footage](retake.md).

**Save each take as you go.** [Accepted copies](https://minih3.dev/api-docs/en/guides/remake-flow#storage) are kept for at least 24 hours after acceptance. Assemble during that window. Download the final video and any subtitled version within 24 hours of each file finishing. If [`segment_copy_expired`](https://minih3.dev/api-docs/en/tool_remake_v1) appears, check which segments assembly could recover. A `redo` creates a newly billed take. Quote just the missing segments and get approval first.

<a name="series"></a>

## Keep a series consistent

Suppose the courier is called “the rider” in episode 1 and “Sam” in episode 3. Confirm whether they are the same person before choosing a face or voice.

1. [Break down the episodes](https://minih3.dev/api-docs/en/tool_breakdown_series_v1) and [merge the cast lists](https://minih3.dev/api-docs/en/tool_breakdown_merge_v1). Check uncertain matches against the footage.
2. Approve the [shared series bible](https://minih3.dev/api-docs/en/tool_adapt_series_v1) with character looks, locations, props, reference images and voices. Use it when adapting each episode.
3. If Sam’s jacket changes, review the flagged episodes. Changing a shared detail does not start a paid rerun. Check each new quote before requesting one. Series pricing differs from the one-episode example.

## 中文

**把这一句交给 AI 智能体，先看总价**　[纸板车冲上沙丘 $0.072](../examples/make.zh-CN.md#race) 此处用照片重新设计一个动作。要从原片复刻，按下文操作。

**从授权片源开始**　[开通 MiniH3](../START.zh-CN.md#account) → [拉出镜头、剧情和资产](workflow.md#breakdown) → [准备第一段复刻](workflow.md#remake)。

[改一集](#episode-zh) · [多集共用设定](#series-zh) · [剪好后只补一镜](retake.md#先看有没有可用备选)

**先写清保留什么。** [纸星星练习](../examples/mitten/README.md)里，手套翻过来，星星才出现。换成花店，卷叶打开，水滴才滚到收据上。可以保留「寻找、翻开、发现」的顺序。人物、场景、画面和声音使用自己有权用的素材，逐项核对。只借一个节拍需要人工把关。

<a name="episode-zh"></a>

### 改一集并拼成片

[直接开始分段](workflow.md#remake) · [计划前先核对模型](../START.zh-CN.md#check-plus) · [快速开通 MiniH3](../START.zh-CN.md#account)

从有权改编的片源开始。按 [MiniH3 单集流程](https://minih3.dev/api-docs/zh/guides/remake-flow)，让 AI 智能体逐步调用接口，你依次确认大纲、剧本和分镜。只要分镜时，可以在这里停下。

1. 先看[拉片](breakdown.md#中文)中的人物、剧情和镜头，再做[改编](adapt.md#中文)并核对[分镜](storyboard.md#中文)。做带货片换品，直接看[换品指南](product-swap.md#中文)。
2. 看 [MiniH3 复刻计划](https://minih3.dev/api-docs/zh/tool_remake_v1)，核实选中的参考、还缺的图片和声音、模型、段数和费用。保留最新进度。没确认前不发付费任务。
3. 先只交第一段。看完且满意才记为接受，再按顺序提交其余段。接拍同一个镜头要先验收前段并取尾帧，其他段在前段登记提交后即可继续。拼接前后检查接缝和声音。

长段可能拆开，每拆一次最多多计 1 秒，已包含在报价里。核对新段数、近景远近和特写位置。中断先[找回改稿](workflow.md#recover-zh)，需要重做时另核费用。

按 2026 年 12 月 20 日的 480p [估算例](cost.md#中文)，复刻计划每段 5 至 15 整秒。三秒动作落在五秒段里，视频生成部分按五秒算，约 0.060 美元。拉片、改编、素材和重做另列。

<a name="pause-zh"></a>

**明天接着做？** 私下保留 `run.json`、确认过的剧本、素材对应表、回执和原文件。成片在完成后 24 小时内下载，另存[导出的记录](https://minih3.dev/api-docs/zh/tool_records)，不要只留临时链接。回来先对原单和能打开的文件，缺什么才给什么报价，确认后再生成。[视频包 36](versions.zh-CN.md#v36) 还会保护报错时的进度文件。

**第二段说错了台词怎么办？** 先查说话人和剧本，再确认重做这一段的报价。把验收过的分段拼起来，复查两侧接缝有没有截断对白。已有剪辑只需改一镜时，看[保留前后画面的补镜方法](retake.md#先看有没有可用备选)。

**每验完一段就留一份。** [已接受的分段副本](https://minih3.dev/api-docs/zh/guides/remake-flow#storage)从接受后起至少保留 24 小时，尽量在这段时间内合成。成片和字幕版分别在各自完成后 24 小时内下载。若出现 [`segment_copy_expired`](https://minih3.dev/api-docs/zh/tool_remake_v1)，先查合成时找回了哪几段。`redo` 会重新生成并计费，只给找不回的分段报价，等确认再做。

<a name="series-zh"></a>

### 多集共用角色和设定

例如，第一集叫「骑手」，第三集叫「小林」。先对照片源确认是不是同一人，再定造型和音色。

1. [分集拉片](https://minih3.dev/api-docs/zh/tool_breakdown_series_v1)后[合并角色名册](https://minih3.dev/api-docs/zh/tool_breakdown_merge_v1)，核实姓名不同或身份存疑的角色。
2. 确认[整剧设定](https://minih3.dev/api-docs/zh/tool_adapt_series_v1)，各集共用角色造型、场景、道具、定稿图和声音，再逐集改编。
3. 若改了小林的外套，先看哪些集被标记为待复核。修改设定不会自动付费重跑。整剧有独立计费规则，重做前逐项看报价。

[Product photo / 单张商品图](product-shot.md) · [Change an opening / 只换开头](hook.md) · [Change one shot / 只补一镜](retake.md)
