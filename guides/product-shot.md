# Make a five-second product shot · 一张商品图做 5 秒展示

[中文直接调用](#中文) · [Home](../README.md) · [Product projects](../catalog/product.md) · [What changed](updates.md)

One bottle, two choices. [Keep the reflection for $0.060](../examples/remixes/README.md#tide-studio) or [have a sailboat cross it for $0.090](../examples/remixes/README.md#tide-port). Both are actual charges. Verify the shape, cap and label against your photo.

**Ask your agent for a quote**　[Keep the tool in view $0.060](../examples/make.md#paint) · [Buckle to full shoe $0.075](../examples/make.md#detail) · [Can you read the label? $0.060](../examples/make.md#label) · [Keep every part in view $0.060](../examples/make.md#frame)

**New to MiniH3?** [Sign up](https://minih3.dev/sign-up?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=product-shot) → [create a limited key](https://minih3.dev/keys) → [install the CLI and check the price](../START.md#terminal). Prefer [an agent](../START.md#agent) or [a one-file API call](api.md)? Choose one route.

[One-photo workflow on MiniH3](https://minih3.dev/catalog/product-photo?lang=en) · [Four passes with one roller photo](../examples/showcase/README.md#shop) · [Run the product skill](../skills/product-shot/SKILL.md) · [Have a demo too?](https://minih3.dev/catalog/swap-product?lang=en) · [Link only? Pick a variant](updates.md#shopping) · [Lookup fees](cost.md#listing)

**Worked edit / 跟做**　[Photo / 单图出片](../workflows/08-product-photo.md) · [Unbox / 拆开箱](../workflows/10-unboxing.md) · [Product scene / 剧情植入](../workflows/11-product-scene.md) · [Fix a take / 拍错了怎么改](problems.md)

[Check Plus access](../START.md#check-plus). Only estimating? Skip the key and use the [price check](../START.md#terminal).

**[Remove a stray prop](../examples/comparisons/tripod.md#en)** · Look beside the arch as the rug rolls out.

**Still deciding?** [A video quote](api.md#quote) uses your actual inputs. [Listing pictures](updates.md#listing) are a separate job.

### Try one square shot

Use a photo you have permission to upload. Put `product.jpg` in the current folder and [set your key privately](../START.md#key). The command below uses the official English video pack. **Running it uploads the photo and submits one paid job.** At the [22 Dec 2026 list price](https://minih3.dev/api/pricing), Plus at 480p is US$0.012 × 5 seconds = **US$0.060**. Two paid takes cost US$0.120 before other work. Account rates can differ.

With Video 41 the optional `MINIH3_SOURCE=…` line sends this example’s source and version on the video submission. To opt out, remove that line and run `export MINIH3_NO_SOURCE=1` in this terminal. We tested both settings before sending. Video 34 ignores the labels. Never resubmit to add them.

```sh
H3="$HOME/.local/share/minih3/minih3-video-en/scripts/h3.py"
MINIH3_SOURCE=github-video-skills MINIH3_SOURCE_VERSION=0.2.1 \
python3 "$H3" submit --model minimax-h3-ref2va-plus \
  --image ./product.jpg --seconds 5 --orientation square --resolution 480p \
  --prompt 'Show the object in <Picture 1>. Preserve its shape, color and markings. Push in slightly and hold for the last second. No music.' \
  --wait --out ./output
```

Open the file printed by the command in `./output`. Keep its job ID. Back up partial files before retrying a download. If the terminal closes, [look up the job, check the charge and download](../START.md#recover) before ordering another take. A new invocation can create another charge. If the job says `completed` but the file is missing, [look for an existing copy](updates.md#file).

### A five-second mug demo

Pick one visible detail. For a mug with a wide handle on its right, replace the prompt **before** submitting.

> Show the whole mug in `<Picture 1>`. Ease toward the handle on the right. Keep both joints in view. Hold the viewing angle and leave the last second still.

Compare the first, middle and last frames with the photo at the size a shopper will see. Read the model number, cover the label and check the color and variant. If both ends of the product must stay visible, check for a side-on start or a zoom that crops them out. Look for an extra part or a handle that changes shape. If an ordinary crop will do, keep the original photo and animate the crop in your editor. For a functional claim such as a leakproof lid, use real footage and supporting evidence.

<a name="product-fix"></a>

### Is the product wrong?

Before another paid take, compare the original with the first, middle and last frames. Wrong variant in the photo? Fix the input. A cropped handle? Back the camera up and test one change. If you only need a push-in, crop the original locally and avoid a generation charge. For a new five-second Plus take at 480p, add US$0.06 at the listed rate. [Quote any lookup or QC separately](cost.md).

<a name="sound"></a>

### Before paying for a second take

Check the actual length and listen with the screen off. Save a muted copy for a silent delivery. If you need the sound of a cup touching the table, muting everything loses it.

Optional [paid QC](https://minih3.dev/api-docs/en/tool_qc_v1) supports `expect.sound`. Choose `no_music` to keep other sounds, `ambient_only` for ambience alone or `silent` for silence. It flags problems for review. It does not edit audio. Listen again at the marked times. [Count all charges](cost.md#check-charge), including discarded shots and any QC.

When the label matters, [compare the product and flag forbidden words](finish.md#checks) for a separate fee. This sends imagery to an analysis service. Inspect the actual label yourself even if the tool finds nothing.

<a name="demo"></a>

### Show how the product works

For a twist lid, plan three views. First show the closed lid with the guide marks aligned. Film the hand turning it. End with the lid free of the threads. Check the real motion against the actual model. [Join eligible MiniH3 clips](finish.md#join) or use a local editor to include your filmed proof. A still photo alone cannot tell you which way the lid turns.

### What if I have more than a photo?

| What you have | What to try |
| --- | --- |
| A product photo | Try the shot above. [ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills/blob/1425a534f0fba7a880de9fc2e27ea9a233f16467/README.md#L15-L17) also covers product-page visuals. |
| A shot list, product photos and a prompt for every shot | [Start with the batch](https://minih3.dev/api-docs/en/guides/product-line). You can skip breakdown and adaptation. Quote the shots and finishing steps separately. |
| A photo and a brief for an ad | See [ClipForge](https://github.com/xixihhhh/clipforge/blob/dd3b0193060a6c5e7db3d9daaff20a0ca7c5c602/README.md#L9-L13) for a sales video or [ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills/blob/9c5363ea354c720d88762832763d94554c2afece/README.md#L4-L6) for scripting and editing steps. |
| A product video cleared for adaptation | [Use its demonstration timing with your own product](product-swap.md). |
| Your own shot list, prompts and product images | The [Chinese commerce pack](https://minih3.dev/skill/minih3-ecommerce.tar.gz) in the [official guide](https://minih3.dev/api-docs/zh/guides/ecommerce-tiktok) supports batch work without a reference clip. |

These are separate projects and resources. For clients that send a local image, [check the supported request format](api.md#send) before submitting.

## 中文

同一张瓶子照片，[拍水面倒影实扣 $0.060](../examples/remixes/README.zh-CN.md#tide-studio)，[把瓶子搬到港口实扣 $0.090](../examples/remixes/README.zh-CN.md#tide-port)。拍自己的款，要逐项核对轮廓、瓶盖和标签。

**把这一句交给 AI 智能体，先看总价**　[最后一帧留住商品 $0.060](../examples/make.zh-CN.md#paint) · [从鞋扣拉到全鞋 $0.075](../examples/make.zh-CN.md#detail) · [标签还能读吗？ $0.060](../examples/make.zh-CN.md#label) · [方图别裁掉零件 $0.060](../examples/make.zh-CN.md#frame)

[MiniH3 单图场景](https://minih3.dev/catalog/product-photo?lang=zh) · [一张滚筒图试拍四次](../examples/showcase/README.zh-CN.md#shop) · [商品技能](../skills/product-shot/references/guide.zh.md) · [还有参考片？](https://minih3.dev/catalog/swap-product?lang=zh) · [只有链接？先选款](updates.md#shopping-zh) · [查询费](cost.md#listing-zh)

**第一次用 MiniH3**　[快速注册](https://minih3.dev/sign-up?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=product-shot) → [创建限额密钥](https://minih3.dev/keys) → [装客户端并查单价](../START.zh-CN.md#terminal)。也可以[交给 AI 智能体](../START.zh-CN.md#agent)或[直接调单图 API](api.md#中文)。同一条片选一种方式。

**[去掉多余道具](../examples/comparisons/tripod.md#zh)** · 地毯展开时，看拱窗左边。

[免费核对 Plus 权限](../START.zh-CN.md#check-plus)。只想查价格？用[免密钥估价](../START.zh-CN.md#terminal)。

**还在选方案？** [按实际素材问视频价](api.md#quote)。[做上架图](updates.md#listing-zh)单独算。

### 用自己的商品图试一条方形镜头

把有权上传的图片命名为 `product.jpg`，在图片所在目录[安全设置密钥](../START.zh-CN.md#key)。下方使用中文视频包。**这一步会上传并提交一笔付费任务。** 按 [2026 年 12 月 22 日公开价](https://minih3.dev/api/pricing)，Plus 480p 每秒 0.012 美元，5 秒一次约 **0.060 美元**。付费做两次就是 0.120 美元，其他工序另计，账号费率可能不同。

视频包 41 会按可选的 `MINIH3_SOURCE=…` 那一行，在提交视频时附上示例来源和版本。要关闭，删掉这行并在本终端运行 `export MINIH3_NO_SOURCE=1`。我们在发出请求前核过开关。视频包 34 忽略标记，不要为了补标重交。

```sh
H3="$HOME/.local/share/minih3/minih3-video/scripts/h3.py"
MINIH3_SOURCE=github-video-skills MINIH3_SOURCE_VERSION=0.2.1 \
python3 "$H3" submit --model minimax-h3-ref2va-plus \
  --image ./product.jpg --seconds 5 --orientation square --resolution 480p \
  --prompt '展示 <Picture 1> 中的实物。保持原有形状、颜色和标记。相机缓慢推近一点，最后一秒停稳，不要配乐。' \
  --wait --out ./output
```

按命令打印的路径打开 `./output` 里的成片，保留任务号。断线重取前先备份临时文件。终端中断就[查原单、看实扣、补下载](../START.zh-CN.md#recover)。重新运行生成命令可能再扣一次钱。显示 `completed` 但没拿到文件，先[找原片和已有副本](updates.md#file-zh)。

### 杯子怎么拍

只展示照片里能看到的一个卖点。比如右侧宽把手。可以在提交前把上面的提示词换成下面这句。

> 展示 `<Picture 1>` 中的整只杯子。相机缓慢推向右侧把手，保留把手与杯身相接的两处位置。拍摄角度不变，最后一秒停稳。

把原图和首、中、末帧放到买家实际观看的尺寸。先读型号，再遮住标签，看看能否凭颜色和外形认出同一款。如果两端要一直可见，查开头是否转成侧面、结尾是否推得太近而出框。检查零件数量、把手形状和连接处。只要缓慢放大就够时，可直接在剪辑软件中推近原图。防漏等性能要有实拍和其他证据。

<a name="product-fix-zh"></a>

### 商品画错了，下一笔钱要不要花？

把原图和首、中、末帧摆在一起。原图就选错款，先换对输入。把手被裁掉，往后退一点，只改一个条件试拍。只想缓慢推近，直接裁切原图可以省一次生成费。按公开价，用 Plus 480p 再生成 5 秒另加 0.06 美元。[查商品与质检另算](cost.md#中文)。

<a name="sound-zh"></a>

### 付费重做前

先看文件实际时长，再关掉画面听一遍。完全静音可以另存副本去声。需要保留杯子落桌声时，整轨静音会连落桌声一起删掉。

可选的[付费质检](https://minih3.dev/api-docs/zh/tool_qc_v1)支持 `expect.sound`。不要配乐用 `no_music`，只留环境音用 `ambient_only`，完全无声用 `silent`。它会提示可能有问题的时段，不能替你改音轨。听过对应片段，再[核对实扣](cost.md#check-charge-zh)。弃用的付费镜头和质检费都要算。

如果包装不能错，可付费[比对商品和检查禁用词](finish.md#checks)。画面会交给分析服务。即使没有提示，仍要对着实物看标签。

<a name="demo-zh"></a>

### 演示商品怎么用

以旋盖杯为例。第一镜拍杯盖合上、标记对齐。第二镜实拍手怎么拧。第三镜拍杯盖完全脱离螺纹。按实物型号核方向。符合要求的 MiniH3 片段可[直接拼接](finish.md#join)。有本地实拍时，在剪辑软件里接进去。只有正面照无法确定旋开的方向。

### 有更多素材时怎么选

| 手里的素材 | 从这里开始 |
| --- | --- |
| 一张图，只需要一个镜头 | 参考上面的镜头。做主图和详情页也可看 [ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills/blob/1425a534f0fba7a880de9fc2e27ea9a233f16467/README.md#L15-L17)。 |
| 有镜头表、每镜的描述和商品图 | 直接按[官方成片流程](https://minih3.dev/api-docs/zh/guides/product-line)批量出片，可以省去拉片和改编。先分开报生成与后期费用。 |
| 商品照和广告需求 | 想做一条带货片看 [ClipForge](https://github.com/xixihhhh/clipforge/blob/dd3b0193060a6c5e7db3d9daaff20a0ca7c5c602/README.md#L9-L13)，想分步做脚本、配音、字幕看 [ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills/blob/9c5363ea354c720d88762832763d94554c2afece/README.md#L4-L6)。 |
| 有权改编的带货片和自家商品图 | [沿用演示节奏，换成自己的商品](product-swap.md#中文)。 |
| 已有镜头清单、逐镜提示词和商品图 | 用[官方教程](https://minih3.dev/api-docs/zh/guides/ecommerce-tiktok)列出的[中文电商技能包](https://minih3.dev/skill/minih3-ecommerce.tar.gz)批量生成，这条路径无需参考片。 |

这些项目分别维护。第三方客户端要直传图片，请先[核对支持的格式](api.md#send)。

[中文首页](../README.zh-CN.md) · [更新说明](updates.md#中文) · [商品项目索引](../catalog/product.md) · [试两个广告开头](hook.md#同一段实拍正文两种进入方式) · [实物商品与软件演示怎么选](../research/product-video.md)
