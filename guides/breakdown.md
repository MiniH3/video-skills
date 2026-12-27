# Turn a clip into an editable shot list · 拉片与校正剪点

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [Projects](../catalog/breakdown.md) · [Estimate](cost.md)

Only have a public link? [Study the timing and action](../research/openings.md) and [try one new scene with your own still](../examples/remixes/README.md#research). The analysis below needs a clip you may process.

**Ask your agent for a quote**　[Time a wardrobe change $0.162](../examples/make.md#outfit) Go straight to the breakdown below for existing clips. The quote only applies to making two new takes.

[MiniH3 · Verify four cuts against the frames](../examples/showcase/cuts.md) · [逐帧核对四个剪点](../examples/showcase/cuts.zh-CN.md)

**Worked edit / 跟做**　[Cut points / 核剪点](../workflows/02-breakdown.md) · [From upload to CSV / 上传到导表](../examples/minih3/README.md)

**Run it** · [MiniH3 account](../START.md#account) → [Send a finished video and fetch the table](workflow.md#breakdown). Want to cut it yourself? Mark the first frame after each cut.

**[Retake one shot](../examples/comparisons/retake.md#en)** · The brief said 4 and 8 s. We found 6.50 and 9.50 s.

**Start with** a video you can analyze. **Take away** a shot table, the timebase, and the cuts that still need review. You can stop here without making a new video.

- **Find changes locally.** Use [PySceneDetect](https://github.com/Breakthrough/PySceneDetect/blob/30337dd07c3ae399def2d685e3bff3c5c26518b8/README.md#L62-L66). Review the end of each shot and the start of the next one. A flash can look like a cut.
- **Exchange a timeline.** Try [VIDEO.md schema](https://github.com/ReaVideoLab/videomd/blob/083722191572ec00710c6eb69a9351809ed443ce/schema/videomd-1.schema.json#L3-L7) or [OpenTimelineIO](https://opentimelineio.readthedocs.io/en/latest/tutorials/time-ranges.html). Keep frame numbers and the original timebase alongside decimal seconds.
- **Analyze content with MiniH3.** Use [Breakdown v1](https://minih3.dev/api-docs/en/tool_breakdown_v1). Check the source, the file’s actual duration and which contents your next step needs.

**Want a written report?** In [Breakdown v1](https://minih3.dev/api-docs/en/tool_breakdown_v1), `audio_language` describes the speech. Set `report_language` to `en` for English or `zh` for Chinese. For another language, ask your agent to translate the saved report and keep the shot numbers and timecodes.

**Choose one source.** The API accepts exactly one of `task_id`, `video_url` and `upload_id`. Set `seconds` to the actual file length, including any fraction. Use `async: true` and keep the returned analysis job ID private.

Before sending, [check frame count and size](workflow.md#video-limits). Already waiting or seeing `409 breakdown_in_progress`? [Resume that job](workflow.md#resume-analysis). The first collection can still charge you.

If a Grok breakdown ends with `breakdown_failed`, check usage and [review the default analyzer](https://minih3.dev/api-docs/en/guides/agents#v38) with the user. The failed attempt is free. A different analyzer needs a fresh quote and consent. A timeout alone gives no final status.

Already collected? [Read the local file](../examples/minih3/README.md#resume) even if the job is no longer available.

- **Your own completed MiniH3 video, under 24 hours old.** Supply the video task ID as `task_id`. This skips paid storage. Request any missing analysis within the same window. A collected video from [editing, music or captions](finish.md) can also supply a `task_id` within its 24-hour window.
- **An authorized video link.** Put a direct, accessible HTTPS link in `video_url`. If your task has expired, use an authorized link to the same saved file. For Kuaishou, [fetch one eligible video](workflow.md#kuaishou) and use the returned media URL.
- **Only a local file.** [Upload a permitted MP4 or MOV](workflow.md#local) up to 64 MB. Pass its `id` as `upload_id` within 24 hours. Uploading is free and analysis is paid. To keep footage offline, use the local checks below.

1. Make a copy of the [example shot table](../examples/mitten/shots.csv). Give each span an ID. Record the opening frame and the first frame of the following shot. Keep observations separate from guesses about lenses, prompts or how an effect was created.
2. For the [mitten exercise](../examples/mitten/README.md), check B at frame 119 and C at 120. If a cut moves to 122, B ends at 122 and C starts at 122. Keep their old revisions for comparison. Inspect both shots before reusing a downstream plan.
3. If the source has variable frame durations, use the presentation timestamps. A nominal frame rate alone can drift. Mark dissolves or uncertain transitions for review.

**Price check.** A first, fully delivered shot list for up to one minute is US$0.020 at the default analysis rate. To continue into adaptation, price `shot,story,asset` together, US$0.250 for that first minute. [List prices, 20 December 2026](cost.md). The manual edits here live in your own shot table. An uploaded table is not a MiniH3 breakdown ID.

## 中文

手里只有公开链接，可以先[看动作和时点的对照](../research/openings.zh-CN.md)，再[换自有图片试拍一个新场景](../examples/remixes/README.zh-CN.md#research)。下面的拉片流程要用有权处理的视频。

**把这一句交给 AI 智能体，先看总价**　[两档换装，找剪点 $0.162](../examples/make.zh-CN.md#outfit) 已有成片可直接往下拉片。示例价格只在需要新拍两条时适用。

**直接开始**　[开通 MiniH3](../START.zh-CN.md#account) → [提交成片，取回镜表](workflow.md#breakdown)。想手工剪辑，就先标出每次切换后出现的第一帧。

**[只补中间一镜](../examples/comparisons/retake.md#zh)** · 原来写 4 秒和 8 秒，实际切在 6.50 秒和 9.50 秒。

**有授权参考片，想交一张能改的镜表。** 先记源片时间基准、镜号、入点和下一镜首帧。画面可见的事实、声音、推测和待查项分栏。只交镜表就可以结束。

**想读一份报告？** [拉片接口](https://minih3.dev/api-docs/zh/tool_breakdown_v1)用 `audio_language` 标注片中说的语言。另要中文或英文报告，分别设 `report_language` 为 `zh` 或 `en`。需要其他语言时，取回报告后请 AI 智能体翻译，保留原镜号和时间码。

**选一种片源。** `task_id`、`video_url`、`upload_id` 三选一。`seconds` 填文件实际秒数，保留小数。使用 `async: true`，私下保存返回的拉片作业编号。

提交前先[核帧数和尺寸](workflow.md#video-limits)。还在等，或看到 `409 breakdown_in_progress`，直接[查原单](workflow.md#resume-analysis)。首次成功领取可能扣费。

用 Grok 拉片收到终态 `breakdown_failed`，先核对本次未扣费。要换[默认分析方式](https://minih3.dev/api-docs/zh/guides/agents#v38)，重新报价，征得同意再提交。仅仅等得久或断线，先查原单。

已经领过？优先[读本机文件](../examples/minih3/README.md#resume)，原单过期也能看自己保存的镜表。

- **本人在 MiniH3 生成、已完成且还在 24 小时内**　把视频任务编号填入 `task_id`，省去付费存储。补拉缺失内容也要在这 24 小时内完成。[剪拼、配乐或压字幕](finish.md#中文)领到的视频结果编号也可在 24 小时内填入 `task_id`。
- **有授权直链**　用 `video_url` 填服务可读取的 HTTPS 视频直链。任务过期后，可使用已保存的同一文件的授权直链。快手可先[抓取有授权的单条](workflow.md#kuaishou)，使用返回的视频直链。
- **只有本地文件**　有权分享且不超过 64 MB，可[私下上传 MP4 或 MOV](workflow.md#local)，24 小时内把 `id` 填进 `upload_id`。上传免费，拉片收费。要让视频留在本地，可以只做下方离线检查。

1. 本地找切点可看 [PySceneDetect](https://github.com/Breakthrough/PySceneDetect/blob/30337dd07c3ae399def2d685e3bff3c5c26518b8/README.md#L62-L66)。闪光可能被当作换镜，转场也可能跨好几帧，先看切点前后。可变帧率片要核实际显示时间。
2. 打开[纸星星例表](../examples/mitten/README.md)。B 的最后一帧是 119，C 从 120 开始。把切点移到 122 时，同改 B 的结束边界和 C 的起点，保留旧版，复查受影响的镜头和后续计划。
3. 如用 [MiniH3 拉片](https://minih3.dev/api-docs/zh/tool_breakdown_v1)，默认分析模型首次完整交付，一个计费分钟的镜头表约 0.020 美元。准备继续改编视频，镜头、剧情、资产三项约 0.250 美元。保留拉片记录编号和本地修订的镜表。只有原文时可以直接走[文字改编](adapt.md#中文)。

```sh
python3 tools/h3_cost.py breakdown --seconds 12 --contents shot
python3 tools/h3_cost.py breakdown --seconds 12 --contents shot,story,asset --lang zh
```

[Adapt the story / 改编](adapt.md) · [Restage one action / 复刻](remake.md) · [Check the edit / 一帧测试](../examples/one-shot/README.md)
