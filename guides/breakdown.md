# Turn a clip into an editable shot list · 拉片与校正剪点

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [Projects](../catalog/breakdown.md) · [Estimate](cost.md)

**Run it** · [MiniH3 account](../START.md#account) → [Send a finished video and fetch the table](workflow.md#breakdown). Want to cut it yourself? Mark the first frame after each cut.

**Start with** a video you can analyze. **Take away** a shot table, the timebase, and the cuts that still need review. You can stop here without making a new video.

| Need | Where to start | One check |
| --- | --- | --- |
| Find changes locally | [PySceneDetect](https://github.com/Breakthrough/PySceneDetect/blob/30337dd07c3ae399def2d685e3bff3c5c26518b8/README.md#L62-L66) | Review the end of each shot and the start of the next one. A flash can look like a cut. |
| Exchange a timeline | [VIDEO.md schema](https://github.com/ReaVideoLab/videomd/blob/083722191572ec00710c6eb69a9351809ed443ce/schema/videomd-1.schema.json#L3-L7) or [OpenTimelineIO](https://opentimelineio.readthedocs.io/en/latest/tutorials/time-ranges.html) | Keep frame numbers and the original timebase alongside decimal seconds. |
| Analyze content with MiniH3 | [Breakdown v1](https://minih3.dev/api-docs/en/tool_breakdown_v1) | Check the source, the file’s actual duration and which contents your next step needs. |

**Choose one source.** The API accepts exactly one of `task_id` and `video_url`. Set `seconds` to the actual file length, including any fraction. Use `async: true` and keep the returned analysis job ID private.

- **Your own completed MiniH3 video, under 24 hours old.** Supply the video task ID as `task_id`. This skips paid storage. Request any missing analysis within the same window.
- **An authorized video link.** Put a direct, accessible HTTPS link in `video_url`. If your task has expired, use an authorized link to the same saved file.
- **Only a local file.** Start with the local checks below. Confirm permission and a supported transfer method before sending footage. Keep credentials out of links.

1. Make a copy of the [example shot table](../examples/mitten/shots.csv). Give each span an ID. Record the opening frame and the first frame of the following shot. Keep observations separate from guesses about lenses, prompts or how an effect was created.
2. For the [mitten exercise](../examples/mitten/README.md), check B at frame 119 and C at 120. If a cut moves to 122, B ends at 122 and C starts at 122. Keep their old revisions for comparison. Inspect both shots before reusing a downstream plan.
3. If the source has variable frame durations, use the presentation timestamps. A nominal frame rate alone can drift. Mark dissolves or uncertain transitions for review.

**Price check.** A first, fully delivered shot list for up to one minute is US$0.020 at the default analysis rate. To continue into adaptation, price `shot,story,asset` together, US$0.250 for that first minute. [List prices, 20 December 2026](cost.md). The manual edits here live in your own shot table. An uploaded table is not a MiniH3 breakdown ID.

## 中文

**直接开始**　[开通 MiniH3](../START.zh-CN.md#account) → [提交成片，取回镜表](workflow.md#breakdown)。想手工剪辑，就先标出每次切换后出现的第一帧。

**有授权参考片，想交一张能改的镜表。** 先记源片时间基准、镜号、入点和下一镜首帧。画面可见的事实、声音、推测和待查项分栏。只交镜表就可以结束。

**选一种片源。** `task_id` 和 `video_url` 二选一。`seconds` 填文件实际秒数，保留小数。使用 `async: true`，私下保存返回的拉片作业编号。

- **本人在 MiniH3 生成、已完成且还在 24 小时内**　把视频任务编号填入 `task_id`，省去付费存储。补拉缺失内容也要在这 24 小时内完成。
- **有授权直链**　用 `video_url` 填服务可读取的 HTTPS 视频直链。任务过期后，可使用已保存的同一文件的授权直链。
- **只有本地文件**　先做下方的本地检查。发送前确认授权与传递方式。不要把凭据拼进链接。

1. 本地找切点可看 [PySceneDetect](https://github.com/Breakthrough/PySceneDetect/blob/30337dd07c3ae399def2d685e3bff3c5c26518b8/README.md#L62-L66)。闪光可能被当作换镜，转场也可能跨好几帧，先看切点前后。可变帧率片要核实际显示时间。
2. 打开[纸星星例表](../examples/mitten/README.md)。B 的最后一帧是 119，C 从 120 开始。把切点移到 122 时，同改 B 的结束边界和 C 的起点，保留旧版，复查受影响的镜头和后续计划。
3. 如用 [MiniH3 拉片](https://minih3.dev/api-docs/zh/tool_breakdown_v1)，默认分析模型首次完整交付，一个计费分钟的镜头表约 0.020 美元。准备继续改编视频，镜头、剧情、资产三项约 0.250 美元。保留拉片记录编号和本地修订的镜表。只有原文时可以直接走[文字改编](adapt.md#中文)。

```sh
python3 tools/h3_cost.py breakdown --seconds 12 --contents shot
python3 tools/h3_cost.py breakdown --seconds 12 --contents shot,story,asset --lang zh
```

[Adapt the story / 改编](adapt.md) · [Restage one action / 复刻](remake.md) · [Check the edit / 一帧测试](../examples/one-shot/README.md)
