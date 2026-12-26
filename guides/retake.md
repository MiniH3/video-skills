# Replace one shot · 短剧只换一镜

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [Drama projects](../catalog/drama.md)

**Ask your agent for a quote**　[Replace one shot $0.075](../examples/make.md#retake)

**Worked edit / 跟做**　[Retake / 补一镜](../workflows/01-retake.md) · [Voice gap / 补口播画面](../workflows/04-voice-gap.md) · [Check both joins / 核接点](../tools/README.md#edit)

**Start with the missing second.** [Test a replacement locally](../examples/one-shot/README.md). For a planned MiniH3 remake, [recover the approved version](workflow.md#recover) and check the saved run before paying for a redo. [Give your agent](../START.md#agent) the following request.

**[Retake one shot](../examples/comparisons/retake.md#en)** · The colored interval marks the 72 frames we replaced.

> Check existing takes first. Show the old shot, the replacement boundaries and the cost of changing only this segment. Wait for my approval. Preserve the original audio, subtitles and both neighbors.

A cup is in the actor's left hand, switches hands in the middle shot and returns to the left. You want to preserve the approved cut on either side.

**H3 option** · [A 5 s bridge at 768p](cost.md) costs about US$0.075 to generate. [`minimax-h3-fl2va`](https://minih3.dev/api-docs/en/create_video) needs both the first and last frame and produces a silent clip. Assemble the replacement in your editor and preserve the approved audio.

1. Mark the exact in and out points. Record which audio and subtitle tracks stay fixed. Look for a usable alternate take before generating anything.
2. If you are working in [drama-skills](https://github.com/zenstory-ai/drama-skills/blob/main/skills/short-drama-produce/SKILL.md), review the selected shot and references before running it. Confirm the actual duration, service and charge. The requested duration can exceed the time used in the edit.
3. Keep the old version. Play all three shots together and check both joins for hand position, eye line, sound and timing. Then decide whether to use the replacement.

An interrupted job can be different from a failed job. The project's [adapter contract](https://github.com/zenstory-ai/drama-skills/blob/main/skills/short-drama-produce/references/adapter-contract.md) separates retrieving a previous result from making a new request. Check the selected service's recovery behavior before retrying.

## 先看有没有可用备选

**把这一句交给 AI 智能体，先看总价**　[只补中间一镜 $0.075](../examples/make.zh-CN.md#retake)

**先确定哪几帧能换**　[本地复现一次越界检查](../examples/one-shot/README.md)。已有 MiniH3 复刻项目，先[找回确认稿](workflow.md#recover-zh)，再查现有流程的分段计划，确认重做范围和费用。可把以下任务交给[已配置的 AI 智能体](../START.zh-CN.md#agent)。

**[只补中间一镜](../examples/comparisons/retake.md#zh)** · 亮色时间段标出换掉的 72 帧。

> 先查可用备选。列出旧镜头、替换起止帧和只重做这一段的费用。等我确认再做，保留原声、字幕和前后两镜。

人物一直左手拿杯，中景却换到右手。标出中镜入点、出点，保留两侧画面和原声。确需补拍时，先核对素材、请求时长和费用。断线后先查原任务。交付时三镜连放，检查动作、视线、字幕和两处接点。

H3 [首尾帧模型](https://minih3.dev/api-docs/zh/create_video)需要两张图，生成无声候选。768p 档 5 秒[约 0.075 美元](cost.md#中文)。在剪辑软件里对齐两侧接缝，保留并复查原声。

[Run the one-frame test · 复现一帧越界](../examples/one-shot/README.md) · [Build a shot list](breakdown.md)
