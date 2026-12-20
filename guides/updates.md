# What changed for MiniH3 users · MiniH3 使用变化

[中文](#中文) · [Start here](../START.md) · [Official changelog](https://minih3.dev/api-docs/en/guides/agents#changelog) · [Public prices](https://minih3.dev/api/pricing)

**Checked 20 Dec 2026 · Video pack 28 · Commerce pack 9.** These are the versions reviewed for this page. [Refresh your installation](../START.md#refresh) before starting a project. The links below always point to the official downloads. The project index has a separate [survey date](../research/survey.md).

[Video in English](https://minih3.dev/skill/minih3-video-en.tar.gz) · [Video in Chinese](https://minih3.dev/skill/minih3-video.tar.gz) · [Commerce in Chinese](https://minih3.dev/skill/minih3-ecommerce.tar.gz)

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

[快速开通和使用](../START.zh-CN.md) · [官方更新记录](https://minih3.dev/api-docs/zh/guides/agents#changelog) · [公开价](https://minih3.dev/api/pricing)

**2026 年 12 月 20 日核对 · 视频包第 28 版 · 电商包第 9 版。** 这里标的是本页核对过的版本。开新项目前请[更新并核对实际加载的版本](../START.zh-CN.md#refresh)。以下入口始终指向官网提供的包。[项目索引的调研日期](../research/survey.md)另计。

[中文视频包](https://minih3.dev/skill/minih3-video.tar.gz) · [英文视频包](https://minih3.dev/skill/minih3-video-en.tar.gz) · [中文电商包](https://minih3.dev/skill/minih3-ecommerce.tar.gz)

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
