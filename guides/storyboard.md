# Turn a board into individual shots · 分镜与单镜交接

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [Storyboard projects](../catalog/storyboard.md) · [Estimate](cost.md)

Try [these three frames from a toy car shot](../examples/remixes/README.md#wheel-reveal). Plan the launch, the airborne beat and the scale reveal. The last still shows why a real take can need a different cut.

**Ask your agent for a quote**　[Two people from frame one $0.150](../examples/make.md#dialogue) · [A tiny animal lights up $0.120](../examples/make.md#glow) · [Dress an empty room $0.105](../examples/make.md#room)

[MiniH3 · Five planned shots and the finished film](../examples/showcase/README.md#drama) · [五镜计划与成片](../examples/showcase/README.zh-CN.md#drama)

**Worked edit / 跟做**　[Storyboard / 分镜](../workflows/06-storyboard.md) · [Check episode failures / 看整集穿帮](../research/drama.md)

[Price two storyboard images](#stills) · [两张分镜图先问价](#stills-zh)

**Already approved a script?** [Run the shots stage](workflow.md#shots) with your confirmed version or [fill in the editable template](../examples/mitten/shots.csv) locally. [Open a MiniH3 account](../START.md#account).

**[A two-shot teaser](../examples/comparisons/trailer.md#en)** · Watch for the first pencil at the edge of the track.

**Take away** a shot list that says who is visible, who is speaking, which picture belongs to the shot and how much time the edit needs. Start with a script, a board you can use, or the shots stage of an [adaptation](adapt.md).

| In the [mitten exercise](../examples/mitten/README.md) | What belongs in the shot | What would spoil it |
| --- | --- | --- |
| B, 2–5 s | Nell holding one red mitten. Ivo speaks from behind the curtain. | Putting Ivo on camera because his name appears in the dialogue. |
| C, 5–8 s | Nell turns the same mitten inside out. | Using the full four-panel page as the single image reference. |
| D, 8–12 s | The paper star drops. Leave a moment for the viewer to see it. | Showing the star before the turn or cutting before it lands. |

1. If you have a grid, separate and label each panel. Check borders, lettering and speech bubbles. If a drawing crosses two cells, ask for the original panel before cropping it.
2. Read the dialogue with pauses. Allocate time to actions that must follow the line. Record the frames needed for the edit plus any extra frames needed at both ends.
3. Select one authorized reference for each intended use. Preserve the board for context. Check the [shot-list schema](https://github.com/zyz254009-crypto/script-to-shootable-storyboard/blob/e1ee698cf5cc94b035560937540134fb7bdb0a07/references/schemas/shot-list.schema.json#L537-L547) for duration fields, then verify the footage can cover the actual cut.

**H3 scope.** The [shots stage](https://minih3.dev/api-docs/en/tool_adapt_v1) can turn a current adaptation into a shot list. It is one of the three stages already counted in the [US$0.060 example](cost.md). A user-supplied grid needs separate preparation. The plan does not order any video.

<a name="stills"></a>

### Price two storyboard images

[Check the active pack](../START.md#refresh) or [install the English video pack](../START.md#terminal). This exercise uses Video 41. Save these two lines as `shots.txt` in a new folder. Each line gives the seconds and the action. The mitten CSV uses frame numbers and different columns, so convert those rows first.

```text
5 | Two people share a frame.
5 | A paper butterfly rises.
```

Run this from that folder. It reads the public price and saves a local quote without a key.

```sh
share="$HOME/.local/share"
pack="$share/minih3"
pack="$pack/minih3-video-en"
cli="$pack/scripts"
python3 "$cli/stills.py" \
  shots.txt --out board-check
```

The Dec 24 quote was **US$0.0548** for two images at US$0.0274 each. Adaptation, images and video have separate prices. Stop here for a quote. To make the images, [set up a limited key](../START.md#key), verify image access and confirm permission to send the content and pay the current quote. Only then add `--yes` after `board-check` on the last line. This sends the content and can incur a charge. Review any new quote first.

Keep `board-check/stills.json`. Video 41 retries a short image download. If the image is missing, check the original record before ordering again. After generation, open `board-check/stills.html`. Look for both people in the first frame and the butterfly lifting off in the next. If a reply is missing, check the record and usage. For video, select one suitable image and [price a separate shot](../START.md#terminal).

## 中文

看[模型车飞出峡谷的三个时点](../examples/remixes/README.zh-CN.md#wheel-reveal)。分镜先安排起跳、腾空和揭晓大小。成片末尾多了一辆车，剪点要根据实际画面重新定。

**把这一句交给 AI 智能体，先看总价**　[开场两人同框 $0.150](../examples/make.zh-CN.md#dialogue) · [刺猬的背亮起来 $0.120](../examples/make.zh-CN.md#glow) · [空房铺地毯 $0.105](../examples/make.zh-CN.md#room)

**剧本已确认**　[用已确认版本调用分镜阶段](workflow.md#shots)，或下载[可编辑镜表](../examples/mitten/shots.csv)自己填。[开通 MiniH3](../START.zh-CN.md#account) · [找回改稿](workflow.md#recover-zh)。

**[两镜剪出预告](../examples/comparisons/trailer.md#zh)** · 找一找赛道旁什么时候出现铅笔。

**要交一张可以分开执行的镜表。** 一镜一行，填写原文段号、画内人物、说话人、动作、参考图、入片时长和两端预留。已有剧本或四格图，可从[纸星星镜表](../examples/mitten/shots.csv)开始。

- B 镜只有小宁拿着一只手套。阿禾在帘后说话，别因为他有台词就把他放入画面。
- C 镜翻手套。若只有四格板，先分格查边框、文字和跨格物体。跨格无法切清就补单图。交这一镜时明确哪张图能用。
- D 镜才掉出纸星星。先把动作和对白读一遍，看清落下的时间，再查剪辑需要的两端余量。

已有有效改编结果可走 [MiniH3 分镜阶段](https://minih3.dev/api-docs/zh/tool_adapt_v1)。它已包含在[三阶段 0.060 美元算例](cost.md)中，别重复计费。外部镜表和四格图需自行整理。生成视频另行确认。

<a name="stills-zh"></a>

### 先给两镜估个图价

[核对视频包](../START.zh-CN.md#refresh)或[第一次安装](../START.zh-CN.md#terminal)。以下用官方 41 中文包。新建空目录，在里面把这两行存为 `shots.txt`。每行是秒数和画面。上面的手套 CSV 用的是帧号和动作列，先转成这种格式。

```text
5 | 放映员与观众一起入画。
5 | 一只纸蝴蝶从桌面飞起。
```

在该目录运行。下面只读公开价并保存本地报价记录，无需密钥。

```sh
share="$HOME/.local/share"
pack="$share/minih3"
pack="$pack/minih3-video"
cli="$pack/scripts"
python3 "$cli/stills.py" \
  shots.txt --out board-check
```

12 月 24 日两张图共报 **0.0548 美元**，每张 0.0274。改编、图片、视频分别计费。只想估价就停在这里。真正出图前，先[配置限额密钥](../START.zh-CN.md#key)，确认有出图权限、内容可提交、数量与新报价都认可。再给最后一行的 `board-check` 后面加 `--yes`，这一步会发出内容并可能扣费。旧报价失效时停下重新确认。

保留 `board-check/stills.json`。视频包 41 遇到图片没下完整会再取。缺图时先查原记录，避免重复出图。出图后打开 `board-check/stills.html`，先查两人是否同时出现，再查纸蝴蝶起飞的顺序。没收到回复先查记录和用量。图稿只能帮你选构图。要做视频，先挑一张合适的图，[另估单镜费用](../START.zh-CN.md#terminal)。

[Restage / 复刻](remake.md) · [Replace one shot / 短剧补一镜](retake.md) · [Revise the script / 调整剧本](adapt.md)
