# Finish a video from approved shots · 从已验收镜头到成片

[中文](#中文) · [Get a limited key](../START.md#account) · [Estimate first](cost.md#finish) · [Use an agent](../START.md#agent) · [Updates](updates.md)

**Ask your agent for a quote**　[Two shots, one teaser $0.210](../examples/make.md#trailer) With both clips in hand, edit directly. This example prices two new takes.

[MiniH3 · Watch the hedgehog short](../examples/showcase/README.md#creator) · [看刺猬片段](../examples/showcase/README.zh-CN.md#creator)

[Try one cut with the clip and SRT](#handoff) · [用去声片段和字幕试交接](#handoff-zh)

**Worked edit / 跟做**　[Interview / 拆访谈](../workflows/19-interview.md) · [Narration / 讲解](../workflows/22-narration.md) · [Replace a line / 补一句](../workflows/23-voice-repair.md) · [Local cut / 本机剪辑](../tools/README.md#edit)

**If you already have two shots, start with [one join](#join).** For a ten-second cut, joining them once is about US$0.002. Adding your own music, captions and basic QC brings those four steps together to about **US$0.024** at [20 Dec 2026 list prices](https://minih3.dev/api/pricing). Generation, a separate voice mix and repeat edits cost extra. Skip any steps you do not need.

> Use my two approved shots in order. Check the files and duration, then quote a single join. Stop so I can check the cut and sound. Quote the remaining steps separately. Ask before each upload or paid action.

**Choose the right source.** For [editing](https://minih3.dev/api-docs/en/tool_clip_v1), use a completed video in your own account within 24 hours, a collected video result from an earlier tool, or a stored `asset_id`. An uploaded local MP4 is for [breakdown](workflow.md#local) only. Use [local editing](../catalog/clips.md) to cut that file by timecode. Start with an existing video format. Joining does not turn a horizontal interview into a vertical one.

**`source_not_found`** means the clip ID was unavailable in this account. Check the ID and account before any new generation. The [finishing guide](https://minih3.dev/api-docs/en/guides/product-line) also covers music and subtitles for an existing public HTTPS video URL. Use this only for material already cleared for public access. Keep private footage private.

[Prepare a Python session](workflow.md#setup) → [join](#join) or [trim](#trim) → [add voice](#voice) → [mix music](#music) → [caption](#captions) → [check](#checks) → [download](#download)

## 中文

**把这一句交给 AI 智能体，先看总价**　[两镜剪一条预告 $0.210](../examples/make.zh-CN.md#trailer) 素材已齐就直接剪。示例价格含新拍两镜。

[快速开通和设置限额](../START.zh-CN.md#account) · [免密钥估价](cost.md#finish-zh) · [让 AI 智能体做](../START.zh-CN.md#agent) · [版本变化](updates.md#中文)

**已有两段满意的镜头，先试一次[拼接](#join)。** 十秒成片只拼一次约 0.002 美元。再加入自己的配乐、字幕和基础检查，四步合计约 **0.024 美元**。按 [2026 年 12 月 20 日公开价](https://minih3.dev/api/pricing)估算，另加人声、生成视频和重做各自计费。只需要哪一步就做哪一步。

> 按顺序用我验过的两段镜头。先核对来源和时长，只报一次拼接费。拼完停下来，我要看接点、听声音。其他步骤分别报价，每次上传或付费都先问我。

**先看片源。** [剪辑](https://minih3.dev/api-docs/zh/tool_clip_v1)可用本账号 24 小时内已完成的视频、已经领取的工具视频结果，或存过的视频编号 `asset_id`。本地 MP4 上传只供[拉片](workflow.md#local)，可以按时间码[在本地剪](../catalog/clips.md)。横版访谈要另做构图，单纯拼接不会自动变成竖屏。

**收到 `source_not_found`** 时先核对账号和镜头编号，先别重拍。按[成片流程](https://minih3.dev/api-docs/zh/guides/product-line)，只想加音乐或字幕时，还可使用已获准公开的 HTTPS 视频直链。私有素材请留在本地。

[准备 Python 会话](workflow.md#setup) → [拼接](#join)或[截段](#trim) → [加录音](#voice) → [配乐](#music) → [字幕](#captions) → [检查](#checks) → [下载](#download)

<a name="begin"></a>

## Start one step at a time · 一次只做一步

Run the [session setup](workflow.md#setup) once. Define this helper in that session. It asks before submitting. Each `start` call below is a separate order. You supply the real media IDs, rights, durations and budget. [Check prices](cost.md#finish) first. Keep IDs and links private.

先按[接口准备](workflow.md#setup)启动会话，再在同一会话定义下面的函数。每次执行 `start` 都是单独一单。自己确认素材编号、授权、时长和[费用](cost.md#finish-zh)，确认后才发。不要公开编号或下载链接。

```python
import math

def start(route, body, edit_key=None):
    if route not in ("clip-v1", "bgm-v1", "subtitle-v1", "qc-v1"):
        raise ValueError("Check the tool")
    if (route == "clip-v1") != (edit_key is not None):
        raise ValueError("Only clip-v1 takes an edit key")
    if not 0 < body["seconds"] <= 600:
        raise ValueError("Check duration")
    print(route, body.get("action", ""), body["seconds"], "s")
    if input("Confirm rights and cost? / 同意授权范围和本次费用？ [yes] ") != "yes":
        raise ValueError("Cancelled")
    code, reply = tool(route, {**body, "async": True}, edit_key)
    print(code, reply["job_id"])
    return reply["job_id"]

def recent():
    video_id = input("Completed task or collected result ID / 已完成的视频编号 ").strip()
    if not re.fullmatch(r"(?:task|cl|bg|st)_[A-Za-z0-9_-]+", video_id):
        raise ValueError("Check the video ID")
    return video_id
```

**After every order** save the job ID, wait at least ten seconds, then use `result = check(job_id)`. On HTTP 202 repeat only that check, observing `Retry-After`. The first collection can charge you. Continue only after HTTP 200 and a usable result. For a lost response, look up the original job first. Only `clip-v1` supports the edit key here. Save that key before sending. An identical clip request with the same key is protected for 24 hours. Do not rerun a block that generates a fresh key.

**每次提交后**记下作业编号，至少等十秒再用 `result = check(job_id)`。HTTP 202 时按 `Retry-After` 等待，只重复查询。第一次取到结果可能扣费。拿到 HTTP 200 并确认结果可用再继续。断线先查原单，这里的工具只有 `clip-v1` 支持幂等键。提交前私下保存本次键，同键同内容在 24 小时内受保护。不要重跑生成新键的代码。

[Recover an async result · 重启后查原任务](workflow.md#recover-tool) · `503 job_lookup_failed` means wait and check the same ID. / 遇到这个错误码就等一等，再查原编号。

<a name="join"></a>

## Join two shots · 拼两段

After running [the helper](#begin), enter two video IDs and the measured total length. For a stored asset, replace the corresponding `{"task_id": first}` with `{"asset_id": your_asset_id}`. Use 2–30 clips, up to 200 MB each and 800 MB combined. Check sizes and the 600-second output limit before sending.

[定义函数](#begin)后填两段视频编号和实际总秒数。用已存视频时把对应的 `{"task_id": first}` 换成 `{"asset_id": your_asset_id}`。可拼 2 至 30 段，每段最多 200 MB，合计最多 800 MB，输出不超过 600 秒。

```python
first = recent()
second = recent()
length = float(input("Actual combined seconds / 实际总秒数 "))
clips = [{"task_id": first}, {"task_id": second}]
join = {"action": "join", "clips": clips, "seconds": math.ceil(length)}
join_key = uuid.uuid4().hex
```

Save `join_key` privately. Check the order and price. Submit **once**. / 私下保存 `join_key`，核对顺序与费用后只提交一次。

```python
join_id = start("clip-v1", join, join_key)
```

After the wait, run the following check. Repeat it while pending. / 等待后执行下方查询。未完成时只重复查询。

```python
joined = check(join_id)
```

On HTTP 200 check the cut and audio. Inspect the returned timecodes and warnings. Use actual seconds for subsequent tools. / HTTP 200 后看接点、听音量，核对时间码和提醒。后续按实测秒数计算。

```python
print(joined["clips"], joined.get("warnings"))
source_id = join_id
seconds = joined["video"]["seconds"]
```

Mixed shapes can create black bars. The cut lands on a frame at 24 fps. Check `files.video` before continuing. A tool video over 200 MB cannot be passed straight to the next tool.

画幅不同可能出现黑边。剪口按 24 帧每秒落在实际帧上。先看 `files.video`，工具视频超过 200 MB 时不能直接传给下一个工具。

<a name="trim"></a>

### Only want one answer? · 只截一问一答

Instead of joining, mark the question and the end of the answer on one eligible video. The charge is based on the output length. / 只截一段可以跳过拼接。先在符合要求的访谈里标出问题开头和回答结尾，按截出部分的长度计费。

```python
original = recent()
t0 = float(input("Start / 入点 "))
t1 = float(input("End / 出点 "))
if not 0 <= t0 < t1:
    raise ValueError("Check the time range")

trim = {"action": "trim", "task_id": original, "start": t0,
        "end": t1, "seconds": math.ceil(t1 - t0)}
trim_key = uuid.uuid4().hex
```

Save `trim_key`. Check that the range fits. Submit once. / 保存 `trim_key`，确认范围在片内，再提交一次。

```python
trim_id = start("clip-v1", trim, trim_key)
```

Wait and run `cut = check(trim_id)`. On success use `source_id = trim_id` and `seconds = cut["video"]["seconds"]`. Recheck the first and last words. / 等待后运行 `cut = check(trim_id)`，成功后用 `source_id = trim_id` 和 `seconds = cut["video"]["seconds"]`，再听开头与末尾是否完整。

<a name="voice"></a>

### Add recorded speech · 放入已有录音

For an existing eligible clip, use `source_id = recent()` and `seconds = float(input("Actual seconds "))` in the [same session](#begin). For a join or trim keep the variables above. A remake assembly ID (`ra_…`) needs [storage](https://minih3.dev/api-docs/en/tool_store_v1) and then `asset_id` for editing. Voice mixing leaves lip movements unchanged.

手里已有合格镜头时，在[同一个会话](#begin)先执行 `source_id = recent()` 和 `seconds = float(input("实际秒数 "))`。刚拼完或截完就沿用上一步。复刻拼片的 `ra_…` 要先[存视频](https://minih3.dev/api-docs/zh/tool_store_v1)，再用 `asset_id` 加人声。放入录音不会改嘴型。

**Upload and check** an authorized MP3 of up to 15 seconds and 20 MB. For a longer recording up to ten minutes, use `upload("voice.mp3", music=True)`. Confirm the whole recording fits after the chosen offset. / **先确认再上传**有授权的 MP3，普通上传最多 15 秒、20 MB。更长的录音可用 `upload("voice.mp3", music=True)`，最长十分钟。确认从放入点到片尾能装下整段声音。

```python
voice = upload("voice.mp3")
mix = {"action": "voice", "task_id": source_id, "seconds": math.ceil(seconds),
       "voices": [{"voice": voice, "at": 0}], "original_sound": "lower"}
voice_key = uuid.uuid4().hex
```

Save `voice_key` and confirm the mix. / 保存 `voice_key` 并确认混音安排。

```python
voice_id = start("clip-v1", mix, voice_key)
```

Wait, then use `voiced = check(voice_id)`. Inspect `voiced["voices"]` and listen. If accepted, set `source_id = voice_id` and confirm the current duration. / 等待后查 `voiced = check(voice_id)`，看 `voiced["voices"]` 并试听。接受后设 `source_id = voice_id`，核实当前片长。

<a name="music"></a>

### Music under speech · 说话时压低音乐

Use the current `source_id` and measured `seconds` from [the preceding step](#voice). Upload a track you can use for this purpose, up to ten minutes and 20 MB. This example keeps the original sound. / 沿用[上一步](#voice)的 `source_id` 和实测 `seconds`。音乐最多十分钟、20 MB。带货要有商用授权。这里保留原声。

```python
track = upload("music.mp3", music=True)
music = {"task_id": source_id, "seconds": seconds, "music": track,
         "music_rights": "own", "volume": "low", "duck": True,
         "keep_original_sound": True}
```

Run only after confirming rights and price. / 确认有权使用这首音乐、同意报价后再执行。

```python
music_id = start("bgm-v1", music)
```

Wait, then use `scored = check(music_id)`. Listen to the dialogue, music loops and ending. If approved, set `source_id = music_id`. For HTTP 409, check whether the video already contains music. Dropping all original sound also removes dialogue. [Mixing options](https://minih3.dev/api-docs/en/tool_bgm_v1)

等待后查 `scored = check(music_id)`。听人声、音乐循环和收尾，通过后设 `source_id = music_id`。遇到 HTTP 409 先听原片是否已有音乐。移除全部原声也会移除台词。[配乐选项](https://minih3.dev/api-docs/zh/tool_bgm_v1)

<a name="captions"></a>

### Captions you can correct · 保留可修订的字幕

For highlighted captions, inspect word spacing around a name or a change of script in the rendered video. / 用高亮样式时，检查成片里姓名和不同语言相邻处的空格。

[Check the video](workflow.md#video-limits) before sending. Captions accept up to 600 seconds. Use async mode above 60 seconds. / 先[核源视频](workflow.md#video-limits)，字幕最长 600 秒。超过 60 秒必须异步提交。

Use [the most recent approved source](#voice). If you have a transcript, save it as UTF-8 `lines.txt` with one utterance per line. Without a transcript the tool attempts speech recognition. / 用[最近验过的片子](#voice)。有台词时每句一行存成 UTF-8 的 `lines.txt`，没有原文才用语音识别。

```python
captions = {"task_id": source_id, "seconds": seconds, "language": "auto",
            "outputs": ["burned", "srt"]}
if input("Include the transcript? / 上传台词文本？ [yes] ") == "yes":
    lines = Path("lines.txt").read_text(encoding="utf-8").splitlines()
    captions["lines"] = [{"text": line} for line in lines if line.strip()]
```

Need WebVTT? Set `captions["outputs"] = ["burned", "srt", "vtt"]` before the first order. Ordering it later through the subtitle service can cost another call. / 需要 VTT 就在首次提交前把上面三个格式一起选好，后补一次字幕可能再扣一次钱。

**Need a specific Chinese script?** The [subtitle API](https://minih3.dev/api-docs/en/tool_subtitle_v1) accepts `zh-Hans` and `zh-Hant`. In two Mandarin test clips with `language="zh"` and no transcript, one returned simplified characters and the other traditional. For fixed wording, supply the approved `lines`. Listen again and check names, script and timing before burning in subtitles. A supplied line can appear even when nobody said it.

**要交简体还是繁体？** [字幕接口](https://minih3.dev/api-docs/zh/tool_subtitle_v1)可填 `zh-Hans` 或 `zh-Hant`。两次普通话实测都填 `language="zh"`，没交原文，一次返回简体，一次返回繁体。台词已定稿就交 `lines`。烧录前对着原声核人名、字形和入点。原文能出现在字幕里，也可能没有被实际说出来。

Verify the transcript and language, then submit once. / 核对原文和语言后提交一次。

```python
caption_id = start("subtitle-v1", captions)
```

Run `subbed = check(caption_id)` after waiting. Inspect `cues` and `warnings`. Review estimated timings against the audio. A job that only returned SRT or VTT cannot supply a video to QC. Once the burned-in video passes review, use `source_id = caption_id`. [Caption options](https://minih3.dev/api-docs/en/tool_subtitle_v1)

等待后查 `subbed = check(caption_id)`，看 `cues` 和 `warnings`，对照声音核对估算时间。只有 SRT 或 VTT 的任务不能当视频检查。确认压字幕视频可用后设 `source_id = caption_id`。[字幕选项](https://minih3.dev/api-docs/zh/tool_subtitle_v1)

**Budget for the file you received.** On 23 Dec 2026, our 10 s request produced 243 frames at 24 fps, or 10.125 s. At $0.0015 per started second, subtitles cost $0.0165 for 11 seconds. Check `billed_seconds`. Review `estimated` cues and `not_heard` warnings, then download each requested file within 24 hours.

**字幕按拿到的文件核价。** 2026 年 12 月 23 日这条视频订了 10 秒，实际取回 243 帧、每秒 24 帧，即 10.125 秒。字幕每开始一秒计 $0.0015，本次按 11 秒扣 $0.0165。核对 `billed_seconds`，逐个听 `estimated` 估时及 `not_heard` 提示对应的句子，24 小时内下载各个文件。

<a name="handoff"></a>

### Cut the hedgehog clip just after the caption

Use the [muted eight-second clip](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/showcase/glow-voice.mp4) and [Chinese SRT](../examples/showcase/glow.zh.srt) from [the MiniH3 example](../examples/showcase/README.md#creator). Save the two files in a new folder as `glow-voice.mp4` and `glow.zh.srt`. The public files have no audio track. Use the version without burnt-in text to keep the caption editable.

[Install the English video pack](../START.md#terminal) or [check your current version](../START.md#refresh). With Video 41 and `ffprobe` from FFmpeg, run this from the folder containing both files. This step is local, with no API key, upload or new charge.

```sh
share="$HOME/.local/share"
pack="$share/minih3"
pack="$pack/minih3-video-en"
cli="$pack/scripts"
python3 "$cli/draft.py" \
  glow-voice.mp4 --cuts 5 \
  --srt glow.zh.srt \
  --name hedgehog
```

- In `hand-over/hedgehog/`, check `list.csv` for two pieces of 5 and 3 seconds. At 24 fps the cut is at frame 120, after the caption ends at 4.940 seconds.
- Keep `media/`, `timeline.fcpxml`, `timeline.edl` and `subtitles.srt` together. Import one timeline and the separate SRT. Play through the cut and check that the caption appears only once. If you move the project, relink the media as needed.
- If the folder already exists, choose another name. We checked the files and timecodes. Test one import in your editor before handing it off.

<a name="handoff-zh"></a>

### 字幕消失后，第 5 秒切一刀

用[真实案例](../examples/showcase/README.zh-CN.md#creator)里的[八秒去声片段](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/showcase/glow-voice.mp4)和[中文字幕](../examples/showcase/glow.zh.srt)。新建空文件夹，分别存成 `glow-voice.mp4` 和 `glow.zh.srt`。公开版没有音轨。这里选画面里还没印上字的版本，便于调整字幕。

[安装中文视频包](../START.zh-CN.md#terminal)或[核对现用版本](../START.zh-CN.md#refresh)。用 41 版，准备 FFmpeg 自带的 `ffprobe`，进入两个文件所在目录运行。交接这一步在本机完成，无需密钥，不上传，不产生新费用。

```sh
share="$HOME/.local/share"
pack="$share/minih3"
pack="$pack/minih3-video"
cli="$pack/scripts"
python3 "$cli/draft.py" \
  glow-voice.mp4 --cuts 5 \
  --srt glow.zh.srt \
  --name hedgehog
```

- 打开 `hand-over/hedgehog/`。看 `list.csv`，两段应为 5 秒和 3 秒。每秒 24 帧，切点在第 120 帧，字幕在 4.940 秒已经结束。
- 把 `media/`、`timeline.fcpxml`、`timeline.edl` 和 `subtitles.srt` 一起交。选一份时间线，再单独导入 SRT。移动文件夹后如果提示找不到素材，重新关联媒体。播放到切点，确认画面连贯、字幕只出现一次。
- 同名目录已存在时换一个 `--name`。我们核对了文件和时间码，交付前请在自己的剪辑软件里试导一次。

<a name="checks"></a>

### Check the right version · 选择要检查的版本

**Basic QC** looks for technical problems. Start with [a collected video](#voice). For basic QC only, run the first block and skip the optional block. Adding `lines`, `source` or `references` selects the full rate. Pay one base tier per check.

**基础检查**用于找技术问题。先选[已经领取的片子](#voice)。只做基础检查，执行第一段后跳过可选段。加 `lines`、`source` 或 `references` 中任意一项会切到完整价。一次只按一档收取主检查费。

```python
qc = {"task_id": source_id, "seconds": seconds}
```

**Optional, two extra charges.** On videos up to 120 seconds, compare one to four product photos and look for prohibited words. Frames and reference photos go to an analysis provider. This example uploads one allowed product photo. Replace the example phrase with your actual rule. To check the clean shot, run before adding titles.

**可选，两项各自收费。** 片长不超过 120 秒，可用一到四张商品图比对并查禁用文字。画面和商品图会交给模型服务分析。例子上传一张获准使用的商品图，禁用词换成自己的实际要求。要检查无字幕画面，应在加字前运行。

```python
def product_rules():
    if not 0 < qc["seconds"] <= 120:
        raise ValueError("Max 120 s")
    image = upload("product.jpg")
    return {"product": {"images": [image]}, "text": {"forbidden": ["free gift"]}}

qc["expect"] = product_rules()
```

Inspect what `qc` contains privately, then send **one** request. / 私下核对 `qc` 里实际选的检查项，然后只提交一次。

```python
qc_id = start("qc-v1", qc)
```

Wait and run `report = check(qc_id)`. Review the marked times in `report["checks"]`. Optional `product` and `on_screen_text` checks have `findings`. An unfinished add-on with `charged: false` is unbilled. A clean report can miss a defect. Verify labels, spelling, actions and sound yourself. [Check limitations](https://minih3.dev/api-docs/en/tool_qc_v1#product-check)

等待后查 `report = check(qc_id)`。按 `report["checks"]` 标出的时间看片。附加项看 `product` 和 `on_screen_text` 里的 `findings`，未查完且 `charged: false` 的那一项不计费。即使没有提示，也要自己核对标签、拼写、动作和声音。[检查范围与局限](https://minih3.dev/api-docs/zh/tool_qc_v1#product-check)

<a name="download"></a>

### Keep your delivery · 保存交付文件

Open the chosen **video** result’s `files` in private. For the subtitle example use `subbed["files"]["burned"]["url"]` for the MP4 and `subbed["files"]["srt"]["url"]` for the sidecar. For the join use `joined["files"]["video"]["url"]`. Save files locally before `expires_at`, generally within 24 hours. Use the supplied download links privately with no API key attached. Check the saved file from start to end. [Storage](https://minih3.dev/api-docs/en/tool_store_v1) for 7, 30 or 90 days is a separate purchase.

在私密环境看最终**视频步骤**的 `files`。压字幕视频用 `subbed["files"]["burned"]["url"]`，字幕用 `subbed["files"]["srt"]["url"]`，只拼接时用 `joined["files"]["video"]["url"]`。按 `expires_at` 在到期前下载，一般为 24 小时。下载链接不要附加密钥。把存下来的文件从头看到尾。[存 7、30 或 90 天](https://minih3.dev/api-docs/zh/tool_store_v1)另计费。

[Official workflow](https://minih3.dev/api-docs/en/guides/product-line) · [官方成片流程](https://minih3.dev/api-docs/zh/guides/product-line) · [Choose a scene / 按场景开始](../catalog/scenes.md)
