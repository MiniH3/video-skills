<a name="en"></a>

# Can two products share a shot?

[中文](#zh) · [Set up MiniH3](../../START.md#account) · [Check Plus](../../START.md#check-plus) · [Agent](../../START.md#agent) · [Lookup and billing](../../START.md#recover) · [Updates](../../guides/updates.md)

**[Play the muted comparison](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/product.mp4)** · 6.54s · 1.2 MB · [Charges](costs.csv)

<a href="https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/product.mp4"><img src="product.jpg" alt="An orange runner and a teal shoe splash down on separate reflective trays" width="414"></a>

**Check the heel and strap before you compare the water.** Pause at 2.4 s. A has orange mesh and three openings at the heel. B has a yellow strap and a brown sole. The reflections and splashes differ. We changed just the reference photo and generated each take separately with the same brief and seed.

**MiniH3 services used in this clip cost $0.180.** Two 6 s takes at $0.090 each. We also spent $0.310 testing a separate video remake. The plan offered a scene slot but no shoe slot. We stopped before rendering that route. Both tests together cost $0.490.

### Try it with your own material

**[Use my material](../../examples/make.md#splash)**　Estimated $0.180. Review before upload or payment.

```text
Film each of my two shoe photos
separately for 6s with the same setup and
return both originals and a side-by-side
cut with splash, show the MiniH3 total
and uploads first, then wait for my
approval before making the clip and
verifying the bill.
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

The earlier manual steps below are an alternative. Skip them if you used the case skill.

> I have two product photos. Quote two separate vertical 6 s Plus takes at 768p. Show one shoe dropping into a shallow tray, then hold the side view. Keep the same instructions and seed. Use only one photo per take. Ask before uploading or spending.

Give the brief to your [configured agent](../../START.md#agent). We used `minimax-h3-ref2va-plus`. Only use media you have permission to upload. [Set the key privately](../../START.md#key) and inspect the files and metadata first. Accepted video requests incur a charge. On interruption, [look up the original](../../START.md#recover) using the saved receipt before any retry.

[Quote one photo](../../tools/README.md#photo). Write your own line for `<Picture 1>`. For each photo, use `--seconds 6 --tier 768p --orientation portrait`. Keep a new private folder for every new take. [Submit once](../../tools/README.md#submit) with the amount in your own quote. Replace the guide’s $0.060 example. [Check and download](../../tools/README.md#status). Ask your agent to use the [official generation API](https://minih3.dev/api-docs/en/create_video) for a fixed seed or two inputs. The older single-photo command has no seed setting. The [case skill](../../skills/minih3-case/SKILL.md) handles the seed and ordered photos.

Check each shoe against its own photo. Stop if the fastening changes. If you need the original camera path, first confirm the remake tool offers a product you can replace. The splash is a visual effect. It tells us nothing about waterproofing.

[Back to the workflow](../../guides/product-swap.md) · [All six](README.md) · [Usage rights](../../RIGHTS.md)

Charges on 23 December 2026 exclude the reference artwork and local editing. MiniH3 generated the fictional AI footage. We cut, arranged and compressed these previews locally. Display only.

---

<a name="zh"></a>

## 换一款鞋，还能沿用这场水花吗？

[English](#en) · [开通并建密钥](../../START.zh-CN.md#account) · [查 Plus 权限](../../START.zh-CN.md#check-plus) · [让 AI 智能体做](../../START.zh-CN.md#agent) · [查单和核账](../../START.zh-CN.md#recover) · [更新](../../guides/updates.md#中文)

**[播放去声对照](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/product.mp4)** · 6.54 秒 · 1.2 MB · [分项用量](costs.csv)

<a href="https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/product.mp4"><img src="product.jpg" alt="橙鞋和青鞋先后落进浅水，左边看鞋跟，右边看搭扣" width="414"></a>

**先对鞋跟和搭扣，再看水花。** 停在 2.4 秒。A 的橙色网面和鞋跟三孔还在，B 能看到黄搭扣和棕色鞋底。两边水花和倒影不一样。拍法和种子相同，只换了参考图，分别生成。

**画面所用的 MiniH3 服务共 $0.180。** 两次各 6 秒，每次 $0.090。另花 $0.310 试从视频换品，素材清单只给了场景位置，没法绑定鞋，停在生成之前。两种尝试合计 $0.490。

### 用你的素材试一次

**[用我的素材做](../../examples/make.zh-CN.md#splash)**　预计 $0.180，上传和生成前先确认。

```text
把我的两款鞋按同一拍法各拍 6 秒，
给我两条原片和并排对照，
按 splash 先报 MiniH3 总价和上传内容，
等我确认再做，交片并核对实扣。
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

下面是分开办理的旧方法，已按上面整组提交就不用再做。

> 我有两张商品图。用 Plus、768p 竖屏，各拍 6 秒。单只鞋落进浅水，侧面停稳。两次都沿用同一份要求和种子，每次只用对应的一张图。先列出两笔总价，等我同意上传和付费。

把上面这段交给[已配置的 AI 智能体](../../START.zh-CN.md#agent)。视频都用 `minimax-h3-ref2va-plus`。只交有权上传的素材。先[在本地设置密钥](../../START.zh-CN.md#key)，上传前检查文件及元数据。视频受理后扣费。超时先[查原单](../../START.zh-CN.md#recover)，保留原回执，别换键重发。

打开[单图估价](../../tools/README.md#photo-zh)，围绕 `<Picture 1>` 写自己的镜头要求。两张图各估一次，参数用 `--seconds 6 --tier 768p --orientation portrait`。每条新片用一个新建的私密目录。[提交一次](../../tools/README.md#submit-zh)时把示例的 $0.060 换成本次实际报价，再[查进度和取片](../../tools/README.md#status-zh)。 固定种子或用两张图，请让智能体按[官方生成接口](https://minih3.dev/api-docs/zh/create_video)办理。旧的单图命令不能指定种子。[案例技能](../../skills/minih3-case/SKILL.md)可以按案例设置种子和图片顺序。

拿两张原图分别对鞋。搭扣变了就退回这条。若必须保留原广告的运镜，先在复刻清单里确认能选中商品。水花只作创意展示，不能说明鞋防水。

[回到对应工作流](../../guides/product-swap.md#中文) · [全部六例](README.zh-CN.md) · [文件使用范围](../../RIGHTS.md#中文)

2026 年 12 月 23 日的实扣，不含参考图和本地后期。虚构的 AI 画面由 MiniH3 生成，预览在本地剪辑、排版和压缩，仅供展示。
