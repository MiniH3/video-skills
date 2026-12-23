# Before you buy another take · 再花一次钱之前

[中文](#中文) · [Watch the tests](../examples/field-test/README.md) · [First clip](../START.md) · [Updates](updates.md) · [Report a problem](https://github.com/MiniH3/video-skills/issues/new?template=shot.md)

**MiniH3** · [Lost the product at the edge? Check the final frame](../examples/showcase/README.md#shop) · [商品出了画？对照两次末帧](../examples/showcase/README.zh-CN.md#shop)

**What went wrong in the footage?** Check the file first. Save the original, mark the bad interval and change one thing you can judge on the next try. If the file never arrived, [find your first request](#order) before trying again.

| What I see or hear | What I would check first | Next move |
| --- | --- | --- |
| The label is right but the color changed | Read the label and compare the same patch under comparable light. | [Our orange lamp turned red.](../examples/field-test/README.md) Keep the object still, simplify the light and preselect a patch to check. Keep the old take. |
| The item grows or changes shape | Do two fixed landmarks get larger together? | [Compare label and slider.](../examples/field-test/review.md) Describe camera motion separately from object motion. Verify the actual mechanism with real footage. |
| The shot drifts even at higher resolution | Compare the start, midpoint and end at each tier. | [Check the hooks.](../examples/field-test/README.md#hooks) Try a crop of the source photo for a locked product view. A resolution change alone did not fix these takes. |
| My “silent” shot has music | Play the downloaded original without looking. Check for speech and effects you need to keep. | If the whole track is dispensable, [make a silent copy](#mute). Otherwise work from a clean recording or separate stems. |
| The storyboard is in the shot | Look for borders, paper, lettering and panels even when everyone is in position. | [Choose one panel](storyboard.md) and compare position and leakage separately. |
| A character reads a stage direction | Write down the exact unwanted words. Mark what was meant to be heard. | [Compare dialogue and direction language.](../research/drama.md) Keep the cast and scene fixed. Only one of five episode pairs showed this problem. |
| The silent actor speaks | Compare visible actors with the speaker list at the line’s start and end. | [See shot B.](../examples/mitten/README.md) Correct the offscreen role before asking for another take. |
| A new product still acts like the old one | Look for the original verb, button sound or claim in the story and dialogue. | [Twist or press?](../workflows/09-swap.md) Stop until the action agrees with the item. |
| The edit changed a neighboring frame | Compare decoded frames before and after the approved interval, then listen to the join. | [Local one-frame test](../examples/one-shot/README.md). Recut the existing take before ordering another. |
| A five-second order has 124 frames at 24 fps | Compare the file clock with the requested and billed duration. | [Check the four extra frames.](../workflows/08-product-photo.md) Resolve the edit separately from [the bill](api.md#bill). |

<a name="order"></a>

## I lost the response

- **Video submission.** Look up the [original request](api.md#lookup) with the same account. If status is `unresolved` or `not_found`, keep the receipt and check usage. A new request may spend again.
- **Analysis or script.** Check the [existing job](workflow.md#breakdown). Keep the last approved version privately. If a change may already have been saved, [read it back](workflow.md#recover).
- **Download.** Once the job is complete, [fetch just the file](api.md#download). Confirm it decodes. A download failure does not require a new video order.

<a name="mute"></a>

## Keep a silent copy

Only for a file you may edit. With FFmpeg and ffprobe on your path, in a private directory, keep the original as `original.mp4`. This keeps the first video stream and removes **all audio**, subtitles, chapters and global metadata from the copy. It does not blur or remove anything visible in the picture. Check the decoded result before sharing.

```sh
ffmpeg -nostdin -n -i original.mp4 -map 0:v:0 -c:v copy -an -map_metadata -1 -map_chapters -1 silent.mp4
ffprobe -v error -show_entries stream=codec_type,nb_frames,avg_frame_rate -of json silent.mp4
```

## 中文

[快速开通](../START.zh-CN.md#account) · [试看六条](../examples/field-test/README.zh-CN.md) · [更新](updates.md#中文) · [说说你卡在哪](https://github.com/MiniH3/video-skills/issues/new?template=shot.md)

**先保留原片，标出哪一段出了问题。** 再试一次之前，先定一个下次能检查的改动。连原片都没拿到时，跳到下面的查单方法。

| 遇到的事 | 先核什么 | 下一步 |
| --- | --- | --- |
| 型号没变，颜色跑了 | 同一部位、相近光线下对原图，单独读字 | [橙灯变红](../examples/field-test/README.zh-CN.md)。固定物体，简化光线，重试前定好测色位置。 |
| 商品好像变形了 | 两个固定部位是否一起变大 | [对照铭牌和滑块](../examples/field-test/review.md#中文)，分开写相机和商品的运动，机械动作拿实拍核。 |
| 升分辨率仍在漂 | 同时看各档的开头、中间和末尾 | [四条挂钩试片](../examples/field-test/README.zh-CN.md#hooks)里，升档没解决问题。要固定视角可以先试静图裁切。 |
| 写了静音还是有音乐 | 闭眼听原片，有没有要保留的台词和音效 | 整轨都不要才[另存去声副本](#mute)，否则找原录音或分轨。 |
| 分镜图自己出镜了 | 站位对了也要找边框、纸、字和格线 | [单独选出一格](storyboard.md#中文)，分别记录站位与穿帮。 |
| 动作描述被念出来 | 记下实际念出的字，圈出本来该说的台词 | [分开对照画面语言与对白语言](../research/drama.md#中文)，场景演员固定。五组整集对照只有一组出现这个问题。 |
| 没台词的人开口 | 逐句核出镜人和说话人 | [看 B 镜](../examples/mitten/README.md#中文)，先改画外说话人。 |
| 换了型号，动作仍像旧商品 | 查原动词、按钮声和口播承诺 | [旋开还是按开](../workflows/09-swap.md#中文)。道具和动作没对上之前，先不出下一条。 |
| 补一镜伤到邻镜 | 比允许修改区间外的解码帧，再听接点 | [复现多改一帧](../examples/one-shot/README.md)，先挪现有素材的入点。 |
| 下单五秒，文件有 124 帧 | 对照实际帧率、请求秒数和计费秒数 | [核多出的四帧](../workflows/08-product-photo.md#中文)，剪辑取舍和[实扣](api.md#bill)分开核。 |

**提交中断**　视频先[找回原请求](api.md#lookup)。状态不明或未找到就保留收据，核实际用量。拉片或改编先[查同一作业](workflow.md#breakdown)。改稿响应丢了先[找回新版](workflow.md#recover)。任务完成后只有下载失败就[重新取片](api.md#download)。

**去声副本**　只对有编辑权的文件操作。在私人目录把原片命名为 `original.mp4`，运行[上面的命令](#mute)。保留第一路视频，去掉所有音轨、字幕、章节与全局元数据。画面里拍到的内容仍在，分享前请看完副本。
