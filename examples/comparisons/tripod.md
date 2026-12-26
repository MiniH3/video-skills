<a name="en"></a>

# Why is there a tripod in my room?

[中文](#zh) · [Set up MiniH3](../../START.md#account) · [Check Plus](../../START.md#check-plus) · [Agent](../../START.md#agent) · [Lookup and billing](../../START.md#recover) · [Updates](../../guides/updates.md)

**[Play the muted comparison](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/tripod.mp4)** · 7.29s · 1.0 MB · [Charges](costs.csv)

<a href="https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/tripod.mp4"><img src="tripod.jpg" alt="Two versions of an arched window and a rug. A tripod appears by the left wall in A" width="414"></a>

**Look beside the arch as the rug rolls out.** Look to the left of the arch at 2.3 s. A mentions a locked tripod. A tripod appears on the floor. B asks for a still view with the entire floor visible at the start. This time the floor stays clear. We kept the image, seed and furniture plan fixed.

**MiniH3 services used in this clip cost $0.210.** Two 7 s takes at $0.105 each for the room shown here. We also tested another layout the same way. All four takes came to $0.420.

### Try it with your own material

**[Use my material](../../examples/make.md#room)**　Estimated $0.105. Review before upload or payment.

```text
Turn my empty room photo into a 7s locked
shot of a rug unrolling and check the
windows and floor with room, show the
MiniH3 total and uploads first, then wait
for my approval before making the clip
and verifying the bill.
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

Or follow the manual steps below. For an existing request, look up that order only.

> Use my empty-room photo. Quote one 7 s vertical Plus take at 768p. Hold the view still with the floor visible. Unroll a rug, then bring in a small table and two blue chairs. Keep the window frame in place. Ask before sending the photo or spending.

Give the brief to your [configured agent](../../START.md#agent). We used `minimax-h3-ref2va-plus`. Only use media you have permission to upload. [Set the key privately](../../START.md#key) and inspect the files and metadata first. Accepted video requests incur a charge. On interruption, [look up the original](../../START.md#recover) using the saved receipt before any retry.

[Quote one photo](../../tools/README.md#photo). Write your own line for `<Picture 1>`. For each version, use `--seconds 7 --tier 768p --orientation portrait`. Keep a new private folder for every new take. [Submit once](../../tools/README.md#submit) with the amount in your own quote. Replace the guide’s $0.060 example. [Check and download](../../tools/README.md#status). Ask your agent to use the [official generation API](https://minih3.dev/api-docs/en/create_video) for a fixed seed or two inputs. The older single-photo command has no seed setting. The [case skill](../../skills/minih3-case/SKILL.md) handles the seed and ordered photos.

Compare the window corners in the first and last frames. Check the floor while the rug moves. Changing the camera wording helped in these takes. Inspect each new take separately.

[Back to the workflow](../../guides/product-shot.md) · [All six](README.md) · [Usage rights](../../RIGHTS.md)

Charges on 23 December 2026 exclude the reference artwork and local editing. MiniH3 generated the fictional AI footage. We cut, arranged and compressed these previews locally. Display only.

---

<a name="zh"></a>

## 想把镜头固定，屋里却多了个三脚架

[English](#en) · [开通并建密钥](../../START.zh-CN.md#account) · [查 Plus 权限](../../START.zh-CN.md#check-plus) · [让 AI 智能体做](../../START.zh-CN.md#agent) · [查单和核账](../../START.zh-CN.md#recover) · [更新](../../guides/updates.md#中文)

**[播放去声对照](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/tripod.mp4)** · 7.29 秒 · 1.0 MB · [分项用量](costs.csv)

<a href="https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/tripod.mp4"><img src="tripod.jpg" alt="拱窗和地毯相同，A 的左墙边多出一架三脚架" width="414"></a>

**地毯展开时，看拱窗左边。** 2.3 秒看拱窗左侧。A 写了用三脚架固定机位，地板上真出现了一架。B 改成画面保持静止、开始时地板完整可见，这次地面空了。没有换图、种子和布置方案。

**画面所用的 MiniH3 服务共 $0.210。** 画面中是同一套布置，两次各 7 秒，每次 $0.105。另有一套布置也试了两次。全部四次实扣 $0.420。

### 用你的素材试一次

**[用我的素材做](../../examples/make.zh-CN.md#room)**　预计 $0.105，上传和生成前先确认。

```text
用我的空房图拍 7 秒固定机位，
铺开地毯，检查窗框和地面，
按 room 先报 MiniH3 总价和上传内容，
等我确认再做，交片并核对实扣。
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

下方也可分步办理。已提交的任务只查原单。

> 用我的空房图。先报 Plus、768p、7 秒竖片一条的价格。画面保持静止，开始能看全地板。地毯先铺开，再出现小圆桌和两把蓝椅。窗框别动。等我同意再传图和扣费。

把上面这段交给[已配置的 AI 智能体](../../START.zh-CN.md#agent)。视频都用 `minimax-h3-ref2va-plus`。只交有权上传的素材。先[在本地设置密钥](../../START.zh-CN.md#key)，上传前检查文件及元数据。视频受理后扣费。超时先[查原单](../../START.zh-CN.md#recover)，保留原回执，别换键重发。

打开[单图估价](../../tools/README.md#photo-zh)，围绕 `<Picture 1>` 写自己的镜头要求。两版分别估价，参数用 `--seconds 7 --tier 768p --orientation portrait`。每条新片用一个新建的私密目录。[提交一次](../../tools/README.md#submit-zh)时把示例的 $0.060 换成本次实际报价，再[查进度和取片](../../tools/README.md#status-zh)。 固定种子或用两张图，请让智能体按[官方生成接口](https://minih3.dev/api-docs/zh/create_video)办理。旧的单图命令不能指定种子。[案例技能](../../skills/minih3-case/SKILL.md)可以按案例设置种子和图片顺序。

先对照首尾两帧的窗角，再盯着地毯展开时的地面。改写机位要求在这组有帮助，每次仍要重新检查。

[回到对应工作流](../../guides/product-shot.md#中文) · [全部六例](README.zh-CN.md) · [文件使用范围](../../RIGHTS.md#中文)

2026 年 12 月 23 日的实扣，不含参考图和本地后期。虚构的 AI 画面由 MiniH3 生成，预览在本地剪辑、排版和压缩，仅供展示。
