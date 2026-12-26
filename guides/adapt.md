# Adapt a story for the screen · 把故事改成一场能拍的戏

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [Adaptation projects](../catalog/adaptation.md) · [Estimate](cost.md)

**Ask your agent for a quote**　[Delay the reveal $0.180](../examples/make.md#star) For one visual take. Adaptation and analysis are separate.

[MiniH3 · From three lines to a filmed scene](../examples/showcase/README.md#drama) · [三行剧本拍成一场戏](../examples/showcase/README.zh-CN.md#drama)

**Worked edit / 跟做**　[Adapt / 改编](../workflows/05-adapt.md) · [Four-shot example / 试改四镜](../examples/mitten/README.md)

**Choose a route** · [Set up MiniH3](../START.md#account) · [Use your text](workflow.md#text) · [Start with a video breakdown](workflow.md#adapt) · [Recover an edit](workflow.md#recover).

**Pick the input you actually have.** A chapter you can adapt and a MiniH3 breakdown are different starting points.

| Start with | First step | Result |
| --- | --- | --- |
| Authorized prose | Mark source passages, then write a beat and a visible action for each. Use the [original scene](../examples/mitten/README.md) as a worksheet. | A scene you can read with someone else. No service required. |
| An idea, novel excerpt or script for MiniH3 | Confirm permission and use the `text` input below. | Start with an outline. Review the script before moving to shots. |
| An authorized video | Make a [breakdown](breakdown.md) with shot, story and asset data. Use its ID for [adaptation](https://minih3.dev/api-docs/en/tool_adapt_v1). | Review the intent, outline, script and shots. |

**From text.** Use 20–20,000 characters, a target of 10–300 seconds and `portrait` or `landscape` for the orientation. Set `text.language` for English and other languages outside Chinese, Japanese, Korean and Thai. Reserve `dialogue_language` for translating speech. Only confirm rights after checking them. Send `text` with `stage: "outline"` and `async: true`, omitting `source`. Review invented details, inferred speakers and omitted lines. You will need your own references if you want to make a video.

## Does the line give away the ending?

In the [mitten scene](../examples/mitten/README.md), S2 only needs “Found it?” A longer line naming the missing star changes what viewers learn before the reveal. Read both versions out loud. Record who speaks, where the voice comes from, and when the visual answer arrives. An offscreen speaker in the room differs from a narrator.

Keep a short record of what you kept, removed and added. If you change a beat, mark affected dialogue and boards for review. The [shuohao-skills script schema](https://github.com/eternityspring/shuohao-skills/blob/d40251d278d60b0e88c812685fb005e835334125/skills/novel-script/references/schema.md#L34-L38) offers a useful example of scene and cast fields. A cast list alone cannot tell you who appears in a particular image.

**Price by input.** A standalone outline, script and shot list cost US$0.020 each when the model runs and the stage is fully delivered. All three cost US$0.060 at [20 December 2026 list prices](cost.md). Text skips breakdown. For video, add the source breakdown separately. The video intake checklist is free. Review outdated stages before continuing. Video generation costs extra.

**If the story stays the same**, check `billable_stages` after completing the video checklist. When only `shots` has `calls: true`, estimate US$0.020 for adaptation. Check `billed` and `not_billed` on delivery. For a finished standalone shot, an edit to the action can replace its timed events. Include the whole action you want to keep. Compare the result with the product card before generating a video.

## 中文

**把这一句交给 AI 智能体，先看总价**　[藏好手套里的星星 $0.180](../examples/make.zh-CN.md#star) 只计一条新画面，改编和拉片另算。

**从已有进度接着做**　[开通 MiniH3](../START.zh-CN.md#account) · [有文字，出大纲](workflow.md#text) · [有拉片，选改动](workflow.md#adapt) · [改完没收到，找回最新版](workflow.md#recover-zh)。

**只有原文**，先用[原创短场景](../examples/mitten/README.md)练一次。给原文标段号，写下必须保留的事件、能拍到的动作和新增信息。S2 的阿禾在帘子后面问「找到了吗」。改成「找到纸星星了吗」就提前揭了谜底。把两版读出来，分清说话者、画外对白和旁白，再定每句时长。交一场戏时同时交删改理由。

**想用 [MiniH3 改编](https://minih3.dev/api-docs/zh/tool_adapt_v1)自己的文字**，想法、小说片段和剧本都可以。确认原创或已获授权后，填 `text`，包含 20 至 20,000 字、目标时长 10 至 300 秒、横竖屏方向和权利确认。原文是英语等中、日、韩、泰以外的语言时填写 `text.language`。只有要翻译台词时才写 `dialogue_language`。第一次用 `stage: "outline"` 和 `async: true`，省略 `source`。逐步检查新增细节、推断的说话人和遗漏的台词。后续出片另备参考图。

**已有授权视频**，先[拉片](breakdown.md#中文)，取含镜头、剧情和资产的结果。通过意图清单逐项确认，再依次看大纲、剧本和分镜。改过故事节拍后，复查已过期的阶段。

按单集估算，大纲、剧本、分镜各自调用模型并完整交付时，每阶段约 0.020 美元，三阶段合计约 0.060 美元。文字起步省去拉片费。视频起步的意图清单免费，拉片另计。两条路线都要单独算出片费。

**沿用故事时**，填完视频改编清单后看 `billable_stages`。如果只有 `shots` 标为 `calls: true`，改编先按 0.020 美元估，交付后核 `billed` 和 `not_billed`。单集分镜已完成时，改写动作会替换原先按时间排列的动作。把要保留的过程也写全，出片前再对照商品卡逐项检查。

```sh
python3 tools/h3_cost.py adapt --stages outline,script,shots
```

[Plan the shots / 进入分镜](storyboard.md) · [Break down a reference / 回到拉片](breakdown.md)
