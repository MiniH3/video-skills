<a name="en"></a>

# Can we keep the first and last shots?

[中文](#zh) · [Set up MiniH3](../../START.md#account) · [Check Plus](../../START.md#check-plus) · [Agent](../../START.md#agent) · [Lookup and billing](../../START.md#recover) · [Updates](../../guides/updates.md)

**[Play the muted comparison](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/retake.mp4)** · 12.25s · 3.2 MB · [Charges](costs.csv)

<a href="https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/retake.mp4"><img src="retake.jpg" alt="The same projection booth above and below. A folded butterfly takes off differently in the two edits" width="346"></a>

**The colored interval marks the 72 frames we replaced.** The brief asked for cuts at 4 and 8 s. MiniH3 found them at 6.50 and 9.50 s. We checked the frames and saw the same boundaries. A keeps the first take. B replaces frames 156–227. Watch how the paper wings catch the light.

**MiniH3 services used in this clip cost $0.275.** The first 12 s request cost $0.180. A shot list cost $0.020 and a new 5 s insert cost $0.075. If you already had this original, those last two steps came to $0.095. We cut and joined the clips locally.

### Try it with your own material

**[Use my material](../../examples/make.md#retake)**　Estimated $0.075. Review before upload or payment.

```text
Confirm the frame range of my local cut
and shoot a 5s insert from my reference,
preserving both sides and original audio
with retake, show the MiniH3 total and
uploads first, then wait for my approval
before making the clip and verifying the
bill.
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

Or follow the manual steps below. For an existing request, look up that order only.

> I have an approved first and last shot. Quote a shot list, then show me the cut points before requesting any video. I want a red paper butterfly to open its wings and fly right. Quote one 5 s landscape Plus take at 768p using my reference image. Keep the original duration. Ask separately before each upload or charge.

Give the brief to your [configured agent](../../START.md#agent). We used `minimax-h3-ref2va-plus`. Only use media you have permission to upload. [Set the key privately](../../START.md#key) and inspect the files and metadata first. Accepted video requests incur a charge. On interruption, [look up the original](../../START.md#recover) using the saved receipt before any retry.

First [get the shot list](../../guides/workflow.md#breakdown) for your authorized source and verify the cut points. The tool is charged separately. [Quote one photo](../../tools/README.md#photo). Write your own line for `<Picture 1>`. For the new insert only, use `--seconds 5 --tier 768p --orientation landscape`. Keep a new private folder for every new take. [Submit once](../../tools/README.md#submit) with the amount in your own quote. Replace the guide’s $0.060 example. [Check and download](../../tools/README.md#status).

Check frames 155 and 228 against the approved edit. We matched 222 frames outside the insert across the two local edits. The smaller split-screen preview is compressed. Verify your own edit before sharing.

[Back to the workflow](../../guides/retake.md) · [All six](README.md) · [Usage rights](../../RIGHTS.md)

Charges on 23 December 2026 exclude the reference artwork and local editing. MiniH3 generated the fictional AI footage. We cut, arranged and compressed these previews locally. Display only.

---

<a name="zh"></a>

## 中间三秒拍坏了，两头能保住吗？

[English](#en) · [开通并建密钥](../../START.zh-CN.md#account) · [查 Plus 权限](../../START.zh-CN.md#check-plus) · [让 AI 智能体做](../../START.zh-CN.md#agent) · [查单和核账](../../START.zh-CN.md#recover) · [更新](../../guides/updates.md#中文)

**[播放去声对照](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/retake.mp4)** · 12.25 秒 · 3.2 MB · [分项用量](costs.csv)

<a href="https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/retake.mp4"><img src="retake.jpg" alt="放映室上下两版，红色纸蝴蝶从同一台放映机上以不同姿态起飞" width="346"></a>

**亮色时间段标出换掉的 72 帧。** 原来想在第 4、8 秒切。MiniH3 拉片给出 6.50 和 9.50 秒，逐帧核对也在这两处。上方 A 保留原剪法，下方 B 只换第 156 到 227 帧。看纸翅膀什么时候接到光。

**画面所用的 MiniH3 服务共 $0.275。** 第一次订 12 秒，实扣 $0.180。镜头表 $0.020，补拍 5 秒 $0.075。已有这条原片时，后两项合计 $0.095。取段和拼接在本地完成。

### 用你的素材试一次

**[用我的素材做](../../examples/make.zh-CN.md#retake)**　预计 $0.075，上传和生成前先确认。

```text
先和我核准原片要替换的帧段，
再用参考图补拍 5 秒，
保留两侧画面和原声，
按 retake 先报 MiniH3 总价和上传内容，
等我确认再做，交片并核对实扣。
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

下方也可分步办理。已提交的任务只查原单。

> 首尾两镜已经通过。先报镜头表费用，确认后拉片，把切点给我看。我只想补红纸蝴蝶展翅向右飞的一镜。用我给的图，再报一条 5 秒、768p 的 Plus 横片。保留原片总长。每次上传和扣费前分别确认。

把上面这段交给[已配置的 AI 智能体](../../START.zh-CN.md#agent)。视频都用 `minimax-h3-ref2va-plus`。只交有权上传的素材。先[在本地设置密钥](../../START.zh-CN.md#key)，上传前检查文件及元数据。视频受理后扣费。超时先[查原单](../../START.zh-CN.md#recover)，保留原回执，别换键重发。

先用已经获授权的原片[拉片并检查切点](../../guides/workflow.md#breakdown)。工具另计。打开[单图估价](../../tools/README.md#photo-zh)，围绕 `<Picture 1>` 写自己的镜头要求。只拍补镜，参数用 `--seconds 5 --tier 768p --orientation landscape`。每条新片用一个新建的私密目录。[提交一次](../../tools/README.md#submit-zh)时把示例的 $0.060 换成本次实际报价，再[查进度和取片](../../tools/README.md#status-zh)。

用已通过的版本核对第 155 帧和 228 帧。我们在合成预览前逐帧比过，两条本地剪辑在替换范围外的 222 帧相同。小屏上下对照另做过压缩。

[回到对应工作流](../../guides/retake.md#先看有没有可用备选) · [全部六例](README.zh-CN.md) · [文件使用范围](../../RIGHTS.md#中文)

2026 年 12 月 23 日的实扣，不含参考图和本地后期。虚构的 AI 画面由 MiniH3 生成，预览在本地剪辑、排版和压缩，仅供展示。
