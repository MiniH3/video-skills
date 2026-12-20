# One photo, one product detail · 一张商品图，展示一个卖点

[中文指南](#中文) · [Home](../README.md) · [Commerce projects](../catalog/product.md) · [Estimate costs](cost.md)

**Have a photo and need a five-second shot?** Pick one detail a shopper can already see. For example, show the wide handle of a mug. A photo of its front gives you no evidence for a logo on the back or a claim about heat retention.

### Choose your starting material

| What you have | What to try |
| --- | --- |
| A product photo | Show a single detail with the example below. [ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills/blob/1425a534f0fba7a880de9fc2e27ea9a233f16467/README.md#L15-L17) also covers product-page visuals. |
| A photo and a brief for an ad | See [ClipForge](https://github.com/xixihhhh/clipforge/blob/dd3b0193060a6c5e7db3d9daaff20a0ca7c5c602/README.md#L9-L13) for a sales video or [ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills/blob/9c5363ea354c720d88762832763d94554c2afece/README.md#L4-L6) for scripting and editing steps. |
| A product video cleared for adaptation | [Use its demonstration timing with your own product](product-swap.md). |
| Your own shot list, prompts and product images | The Chinese MiniH3 e-commerce skill linked in the [official guide](https://minih3.dev/api-docs/zh/guides/ecommerce-tiktok) supports batch work without a reference clip. |

### Price one shot before you try it

**US$0.06 for one attempt, US$0.12 for two.** At the [19 December 2026 list price](cost.md), `minimax-h3-r2v-1080p` at 480p costs US$0.012 per second. Each request here is five seconds of silent video. Only generation is included. Account rates may differ.

From the repository root, check the current estimate without an account, image upload or paid job.

```sh
python3 tools/h3_cost.py product
python3 tools/h3_cost.py product --takes 2
```

**Need a square clip with sound?** [H3 ref2va-plus](https://minih3.dev/api-docs/en/guides/models#ref2va-plus) takes at least one image. A five-second request costs US$0.060 at 480p or US$0.075 at 768p at the same list prices. Compare the detail you care about at the size shoppers will see. These commands only estimate the cost.

```sh
python3 tools/h3_cost.py video --model minimax-h3-ref2va-plus --resolution 480p --seconds 5
python3 tools/h3_cost.py video --model minimax-h3-ref2va-plus --resolution 768p --seconds 5
```

### A five-second mug demo

This is a written example. Product accuracy still needs testing. If a slow crop gives the movement you want, use the original photo in your editor to preserve the label.

1. Check that you can use the photo with your chosen service. Mark the handle shape, label and color. With fewer than three views, details can drift. Add views or decide whether the visible side is sufficient.
2. For a generated shot, check your client’s request format. If the photo is local, [upload the image](https://minih3.dev/api-docs/en/upload) and use the returned `url` in `images` within ten minutes. The [documented video request](https://minih3.dev/api-docs/en/create_video) sends JSON. A client that attaches an image file directly to the video request needs a separate compatibility check.
3. Compare the first, middle and last frames with the original at the same size. Read the model number. Cover the label and check whether you would still pick the same color and variant. Watch for a shifting handle or extra parts. If a shopper could order the wrong item, reject the take. For a functional demonstration, keep real footage of the action.

> Example direction for a matching photo. Start with the whole mug in view. Ease toward the wide handle on the right. Keep its upper and lower joints visible. Hold the original viewing angle and leave a moment at the end for the shopper to inspect it.

**Inspect the request before paying.** Here is a sample JSON body for the square clip with sound. Replace the placeholder privately. Sending the request creates a billable job. Keep the same idempotency key for the same request.

```json
{
  "model": "minimax-h3-ref2va-plus",
  "images": ["REPLACE_WITH_YOUR_TEMPORARY_IMAGE_URL"],
  "prompt": "Show the mug in <Picture 1>. Move closer to its right handle, keeping both joints in view.",
  "seconds": 5,
  "orientation": "1:1",
  "resolution": "480p"
}
```

**Before paying for another take**, check the file length and watch the last second. If the picture works, keep the original and trim a copy. Then listen with the screen off. A silent delivery can use a muted copy. If the brief calls for the cup touching the table with no music, muting the whole track loses that sound too.

**Optional paid check.** [MiniH3 QC](https://minih3.dev/api-docs/en/tool_qc_v1) reports measurements, including duration and whether the file has sound. Set `expect` if you want to compare dimensions or frame rate. Reference checks compare colors. Read the label yourself, count the parts and listen for music. The check cannot confirm that the product matches.

Match the clip you kept to its task and [check the charges](cost.md#check-charge) for every attempt, including discarded takes. List any inspection fee separately.

## 中文

**只有一张商品图，想做 5 秒展示。** 先选一个照片里看得见的卖点。比如杯子的大把手。照片没拍到背面，就别要求转到背面。保温、防漏等性能要有其他证据。

| 手里的素材 | 从这里开始 |
| --- | --- |
| 一张图，只需要一个镜头 | 看下方杯子示例。做主图和详情页也可看 [ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills/blob/1425a534f0fba7a880de9fc2e27ea9a233f16467/README.md#L15-L17)。 |
| 商品照和广告需求 | 想做一条带货片看 [ClipForge](https://github.com/xixihhhh/clipforge/blob/dd3b0193060a6c5e7db3d9daaff20a0ca7c5c602/README.md#L9-L13)，想分步做脚本、配音、字幕看 [ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills/blob/9c5363ea354c720d88762832763d94554c2afece/README.md#L4-L6)。 |
| 有权改编的带货片和自家商品图 | [沿用演示节奏，换成自己的商品](product-swap.md#中文)。 |
| 已有镜头清单、逐镜提示词和商品图 | 用[官方教程](https://minih3.dev/api-docs/zh/guides/ecommerce-tiktok)列出的中文电商技能包批量生成，这条路径无需参考片。 |

**一次约 0.06 美元，两次合计约 0.12 美元。** H3 选 `minimax-h3-r2v-1080p` 的 480p 档，每次生成 5 秒无声画面。按 [2026 年 12 月 19 日公开价](cost.md#中文)每秒 0.012 美元估算。账号倍率和其他步骤另计。生成后是否采用，要看实物细节。

在仓库根目录运行以下命令可查实时估价，无需账号，不传图、不提交任务。

```sh
python3 tools/h3_cost.py product --lang zh
python3 tools/h3_cost.py product --takes 2 --lang zh
```

**要方形有声镜头？** [H3 ref2va-plus](https://minih3.dev/api-docs/zh/guides/models#ref2va-plus) 至少需要一张参考图。按同日价格，5 秒 480p 约 0.060 美元，768p 约 0.075 美元。先以买家看到的尺寸看细节，再决定要不要提高分辨率。以下命令只估价。

```sh
python3 tools/h3_cost.py video --model minimax-h3-ref2va-plus --resolution 480p --seconds 5 --lang zh
python3 tools/h3_cost.py video --model minimax-h3-ref2va-plus --resolution 768p --seconds 5 --lang zh
```

### 杯子怎么拍

以下是文字示例，商品还原效果待验。只想缓慢推近时，可直接在剪辑软件里裁切原图，保留标签原字。

1. 确认商品图可上传给所选服务。圈出把手形状、标签、颜色。少于三张图时，商品可能走样。可以补图，也可以决定只拍已有角度。
2. 本地图先走[免费上传](https://minih3.dev/api-docs/zh/upload)，10 分钟内把返回的 `url` 放入[视频请求](https://minih3.dev/api-docs/zh/create_video)的 `images`。官方示例用 JSON。第三方工具如果直接把图片文件发给视频接口，还需核实是否支持这种格式。
3. 把原图和首、中、末帧放到同样大小。先读型号，再遮住标签，看能不能从颜色和外形认出同一款。完整播放一遍，检查把手连接处和零件数量。可能让买家选错款的镜头退回。涉及真实使用效果时保留实拍演示。

> 示例镜头说明，适用于把手在右侧的原图。先让整只杯子入画，缓慢推向右侧宽把手，保持上下两个连接点都在画面里。沿用原来的角度，最后停一下，让人看清把手的形状。

**提交前看一眼请求。** 下例选方形有声版本。请在本地填入临时图片链接，避免公开分享。向生成接口实际发送会计费，同一请求重试时保留原幂等键。

```json
{
  "model": "minimax-h3-ref2va-plus",
  "images": ["替换为自己的临时图片链接"],
  "prompt": "展示 <Picture 1> 中的杯子。镜头缓慢推向右侧把手，始终保留把手与杯身相接的两处位置。",
  "seconds": 5,
  "orientation": "1:1",
  "resolution": "480p"
}
```

**付费重做前**，先看文件实际时长和最后一秒是否停稳。画面合格就保留原片，另存副本再裁。再关掉画面听一遍。交付要求静音时可以去声。若要求保留杯子落桌声、不要配乐，整轨静音会连落桌声一起删掉。

**可选的付费检查。** [MiniH3 质检](https://minih3.dev/api-docs/zh/tool_qc_v1)会列出实际时长和有没有声音。要比对画幅、帧率，先填 `expect`。参考图检查只比颜色。型号有没有变、零件少没少、有没有多余配乐，仍要自己看和听。

把采用的片段和对应任务对上，[核对每次实扣](cost.md#check-charge-zh)，弃用的镜头也计入成本。质检费另列。

[中文首页](../README.zh-CN.md) · [商品项目索引](../catalog/product.md) · [试两个广告开头](hook.md) · [实物商品与软件演示怎么选](../research/product-video.md)
