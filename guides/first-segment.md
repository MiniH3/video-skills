# From an approved board to one video · 从确认分镜到第一段

[中文](#中文) · [Open a limited key](../START.md#account) · [Open the project session](../examples/minih3/README.md#open) · [Update notes](updates.md) · [Cost example](product-swap.md#budget)

[Check Plus access](../START.md#check-plus). For a Plus-only plan, use 480p or 768p and one or more approved images per segment.

**This example stops after one segment.** The [remake API](https://minih3.dev/api-docs/en/tool_remake_v1) asks for a budget covering the planned H3 segments. The separate **video submission** is what orders a segment and incurs generation charges. If only a one-segment budget is authorized, stop at the quote. Never increase a spending cap just to continue an example.

1. If you have an authorized video, [get its shots, story and assets](../examples/minih3/README.md#analyze). If you have only a photo, [make a single product shot](product-shot.md) instead.
2. [Choose changes](workflow.md#adapt) and [approve the outline, script and shots](workflow.md#shots). Use the video breakdown ID, the approved adaptation ID and its exact version. For a text-only adaptation follow the returned `next.remake` instructions. Leave this example there.
3. Use a new, private project directory for a new run. Open [the project session](../examples/minih3/README.md#open). You need the complete repository, a key with tool and Plus access, a reference picture for every segment and ffprobe to verify the download. Use the correct account, and do not paste private records into chat.

## 中文

[快速开通](../START.zh-CN.md#account) · [启动项目会话](../examples/minih3/README.md#open) · [版本更新](updates.md#中文) · [看累计费用](product-swap.md#budget-zh) · [免费核对 Plus 权限](../START.zh-CN.md#check-plus)

**本例只交第一段。** [复刻接口](https://minih3.dev/api-docs/zh/tool_remake_v1)先要求确认覆盖所有计划视频段的 H3 预算。真正下单并开始产生视频生成费的是后面的**视频提交**。如果用户只批准一段的预算，就停在报价处。不要为了跑示例提高限额。

1. 有授权视频先[拉镜头、剧情和资产](../examples/minih3/README.md#analyze)。只有图就走[单图试拍](product-shot.md#中文)。
2. [确认改编清单](workflow.md#adapt)，再[逐步确认大纲、剧本和分镜](workflow.md#shots)。备好原视频拉片编号、改编编号和批准的版本号。纯文字改编请走服务返回的 `next.remake`，到这里换流程。
3. 全新流程用新的私人目录。[启动项目会话](../examples/minih3/README.md#open)。保留完整仓库，选择允许对应工具和 Plus 的限额密钥。每段至少备好一张获授权的图。验下载要有 ffprobe。核对使用的账号，私下保管每次记录。

<a name="plan"></a>

## 1. Attach the approved adaptation · 登记已确认的改编

Already ran [start](workflow.md#remake) in this project session? Reuse `session` and skip the first block. Otherwise initialize once. This example uses Plus 480p portrait. A paused or excluded model is a reason to stop and check permissions.

若已经在当前项目会话运行过 [start](workflow.md#remake)，直接沿用 `session`，跳过第一段代码。否则只初始化一次。本例选 Plus 480p 竖屏，线路暂停或模型未获授权就停下核实。

```python
source = input("Breakdown ID / 拉片编号 ").strip()
code, session = tool("remake-v1", {"action": "start", "breakdown_id": source, "quality": "480p", "orientation": "portrait", "video_model": "minimax-h3-ref2va-plus"})
save_local("start.json", session)
```

Check `session["next"]` privately. Continue when the workflow requests the approved adaptation. Every response contains the latest signed `run`. Each call below passes it back unchanged.

在本机读 `session["next"]`，流程要求登记改编时再继续。每次都从最新响应取签名 `run`，以下函数会原样带回。

```python
adaptation = input("Approved adaptation / 已确认的改编编号 ").strip()
version = int(input("Approved version / 已确认的版本 "))
attached = next_run(session, "record", event="adapt", adaptation_id=adaptation, version=version)
save_local("attached.json", attached)
print(attached.get("needs"), attached.get("next"))
```

**Check the slot first.** If `needs` only lists a setting, keep your product photo local. Check the chosen item, its state and the approved adaptation version. A setting reference describes the scene. Wait for a matching prop reference before uploading. In one two-shot test, `plan` returned `409 recast_name_left`. If you see it, check each shot for old names. If you cannot locate one, keep the version and error code for support. Stop before budget approval.

**先看图要交给谁。** 若 `needs` 只有场景，暂缓上传商品图。核对刚才选中的商品、状态和确认过的改编版本。场景图用于描述环境，拿到匹配的道具引用后再交商品图。一次两镜试验中，`plan` 返回 `409 recast_name_left`。遇到它先逐镜查旧名。查不到就留存版本和错误码求助，暂停预算确认。

**Upload.** Look up the right `ref` in the returned needs. For an item with a closed and an open state, check which state starts the segment. Enter the matching code, such as the actual prop-state reference in this run. Use the genuine item photo. The upload sends the local file when you approve it.

**上传**　按返回的素材要求找实际 `ref`。杯盖开合状态不同，要看本段从哪种状态开始。输入当前流程里匹配的道具或状态引用，选择自家商品图。确认上传后会发送本机文件。

```python
ref = input("Matching image reference / 对应的图片引用 ").strip()
item_image = upload("product.jpg")
assets = [{"for": ref, "kind": "image", "source": "upload", "id": item_image}]
save_local("assets.json", assets)
```

This example supplies one item photo. If more references are required, get permission for each and append the matching entries before planning. For a person, include the actual appearance as an English `description`, up to 300 characters. Check the [asset rules](https://minih3.dev/api-docs/en/tool_remake_v1). Do not silently select frames from someone else's footage.

这里只交一张商品图。若还需要其他参考素材，逐项确认授权和对应关系后加入 `assets` 再排计划。人物自备照要带实际外观的英文 `description`，最多 300 字符。先看[素材要求](https://minih3.dev/api-docs/zh/tool_remake_v1)。未经同意不选用原片帧。

```python
plan = next_run(attached, "plan", assets=assets, video_model="minimax-h3-ref2va-plus")
save_local("plan.json", plan)
print(plan.get("missing"), plan.get("warnings"), plan.get("next"))
print(plan.get("quote"))
```

Stop if required assets are missing, the brief was shortened in a material way, the wrong object survived or a segment lacks a reference. Check `quote.h3_total`, long shots and planned versus billed seconds. Additional images, voices and earlier analysis are separate. Re-plan from the newest response after corrections. This example only continues when the plan is complete.

缺必需素材、关键描述被省略、旧商品仍在或某段没有参考图，都应先停。核 `quote.h3_total`、被拆长镜头和计划秒数与计费秒数。出图、语音和前置分析另算。修订后从最新响应重新排计划。只有确认完整才继续。

**Blocked before the first take?** Check the [account and key](../START.md#check-plus) separately. A 403 `model_not_for_account` is about account access. `token_model_not_allowed` points to the key's model list. A 503 `video_line_paused` at `plan`, `approve_budget` or `submit_body` means save the latest run and return to that step after recovery. [Check the original request](#recover) first if a video might already have been sent. [Official guidance](https://minih3.dev/api-docs/en/guides/remake-flow#remake-warnings).

**第一段开拍前被拦？** 分开[核账号和密钥](../START.zh-CN.md#check-plus)。403 `model_not_for_account` 要查账号能用哪些型号，`token_model_not_allowed` 要查密钥的型号清单。`plan`、`approve_budget` 或 `submit_body` 遇到 503 `video_line_paused`，保留最新进度，等恢复后回到原步骤。若可能发过视频请求，先[查原单](#recover)。[官方说明](https://minih3.dev/api-docs/zh/guides/remake-flow#remake-warnings)。

<a name="approve"></a>

## 2. Confirm the total, then prepare one request · 核总额，准备首段请求

**Only after the budget holder approves the full H3 total.** The function asks you to type the same USD amount. It does not order any clips. The key's spending cap is independent. For example, with three 10-second Plus segments at 768p, the H3 total is US$0.450 at the [20 Dec 2026 price](product-swap.md#budget). Only the first US$0.150 of that is a one-segment submission. The earlier US$0.361 in that example covers other steps. Follow your current quote, which may differ.

**仅在预算负责人同意全部 H3 段落的总额后运行。** 输入同样的美元金额。此处不会提交视频，密钥限额另计。以[三段各 10 秒的 768p 示例](product-swap.md#budget-zh)为例，按 2026 年 12 月 20 日标价，H3 合计 0.450 美元，单交首段生成费 0.150 美元。前面已花的 0.361 美元是其他步骤。实际用你当前计划返回的数字。

```python
approved = approve_plan(plan)
save_local("approved.json", approved)
```

For a product change, double-check [which ID belongs to the old item](../examples/minih3/README.md#answers). The approved plan uses the new reference. / 换品时重新核[旧商品编号](../examples/minih3/README.md#answers)与分段的新引用是否各自对应。

When `next` permits segment 1, prepare the exact request once. The helper asks for `n=1`, writes `first-packet.json` and keeps the new run with it. Review `packet["body"]` **privately**. Check product, action, language, references, length and quality. `segment_price` reads current public rates. Nothing has been sent to the video endpoint yet.

当 `next` 允许交第一段时，准备一次。函数只取 `n=1`，将返回的请求和新流程一起存入 `first-packet.json`。**在本机**查看 `packet["body"]`，核商品、动作、语言、参考素材、时长和清晰度。`segment_price` 只读实时公开价。到这里尚未向视频接口下单。

```python
packet = prepare_first(approved)
print(packet["body"]["resolution"], packet["body"]["seconds"], segment_price(packet))
```

<a name="send"></a>

## 3. Submit one paid video · 付费提交一条

**This step spends money.** Only proceed with explicit approval for this request and estimate. A changed plan or unexpected price means stop. The example checks the [current price](cost.md), confirms the single charge and writes a private request receipt before sending one [video request](https://minih3.dev/api-docs/en/create_video). It uses the original body and idempotency key. Keep the folder intact. No new model or retry is selected for you.

**此处会花钱。** 只有这条请求和这笔费用都已确认才继续。计划有变或金额不符就停。函数会[重新核价](cost.md#中文)，要求输入首段金额并确认，先在本机写请求记录，再向[视频接口](https://minih3.dev/api-docs/zh/create_video)提交一次。沿用原请求内容与幂等键。保留这个目录，不自动换模型或重试。

```python
first_id = send_first()
```

If the call returned an ID, record the submission immediately with the run from `first-packet.json`. Run this block **once**, including if you recovered the ID before recording. The next section covers a lost response.

拿到任务号立即用 `first-packet.json` 中的新流程登记提交。以下代码只执行一次。若还没登记就丢了响应，按下节找回编号后再执行。

```python
packet = read_packet()
submitted = next_run(packet, "record", event="segment", n=1, status="submitted", task_id=first_id)
save_local("submitted.json", submitted)
```

<a name="recover"></a>

## 4. Recover, download and decide · 查单、下载、决定是否采用

Wait between checks. Reopen the project session in the **same private directory** if interrupted. Use the original request receipt. A missing or unresolved lookup means stop and [check usage](api.md#lookup). Do not change the request key or send another POST. The service supplies the tier **with direction** (for example `480p竖`) and a separate request header. Preserve each verbatim. A 409 `idempotency_in_flight` means wait. The key protects an identical request for 24 hours. After that, use the [video list](https://minih3.dev/api-docs/en/list_videos) and usage records. If the signed picture links have expired, review `links_expire_in` and ask the official workflow for a fresh packet before any new submission. Never edit those URLs manually. If recording `submitted` itself was interrupted, check the newest run with the [official resume procedure](https://minih3.dev/api-docs/en/tool_remake_v1) before changing state.

每次查询之间留出等待时间。中断后在**同一私人目录**重新启动项目会话，用原请求记录查询。若查不到或还没确定结果，先停下[核对用量](api.md#lookup)，不要另换幂等键或重发视频。接口给的是档位加方向，例如 `480p竖`。请求头里的幂等键与请求体都按原样用。409 `idempotency_in_flight` 代表还在处理，先等。相同内容的幂等保护为 24 小时，过后看[本人的视频列表](https://minih3.dev/api-docs/zh/list_videos)和用量。若素材链接过期，查看 `links_expire_in`，再由官方流程取得新的请求资料，不能手改链接。若中断的是登记 `submitted` 这一步，先按[官方恢复流程](https://minih3.dev/api-docs/zh/tool_remake_v1)核实最新状态。

```python
first_id, summary = find_first()
```

Only after `completed`, check `charged_usd`, `billed_seconds`, `billed_resolution` and the expiry. Missing amounts are unknown. For `failed` confirm any refund in your own usage records. The download needs ffprobe, a fresh filename and a completed task. This example accepts up to 256 MiB. A download problem is a reason to retry retrieval only.

只在 `completed` 后核 `charged_usd`、`billed_seconds`、`billed_resolution` 和到期时间。缺金额先记未知。失败时在实际用量中核退款。下载要有 ffprobe、本机无同名文件和已完成的任务，示例限 256 MiB。下载中断只重试取片。

```python
print(download_first())
```

Play `first.mp4` all the way through. Verify the hand and prop before contact, the visible change, the last spoken word and any unwanted music. If the product first appears in a later segment, require another review at that point. **Stop here for review.** A successful download alone does not accept the segment.

完整看完 `first.mp4`。核接触前的手和道具、操作后形态、最后一个字和多余配乐。如果商品要到后面才出现，到第一次露出时还需再停一次。**先停下看片。** 下载成功不会替你确认采用。

Only after the viewer accepts this exact take, in the same session with the recorded submission, run the following. If you reopened the session, load `submitted = json.loads(Path("submitted.json").read_text())` and recover the same ID first. Otherwise keep the prior run and write down the failure. See [the lamp review](../examples/field-test/review.md) for a case we stopped.

只有看片人确认这一版才继续。在已登记的会话里执行。重启后先读取 `submitted = json.loads(Path("submitted.json").read_text())` 并按原单找回同一任务号。不通过就保留原流程，记清原因。看我们[退回分镜的灯具案例](../examples/field-test/review.md#中文)。

```python
accepted = next_run(submitted, "record", event="segment", n=1, status="accepted", task_id=first_id)
save_local("accepted.json", accepted)
```

This ends the example. For more segments, [review the shot boundaries](remake.md#episode), obtain separate authorization and follow `next`. Only a continuation of the same split shot may need `tail_frame`. The final assembly can run longer than the script. Check the cut list and last words.

本例到此结束。后续分段应先[核对镜头边界](remake.md#episode-zh)，另外确认再按 `next` 继续。同一镜被拆段接续时才可能需要 `tail_frame`。拼完可能比稿子长，核剪点和每段末字。

**Evidence / 验证范围**　We tested analysis, adaptation and workflow initialization using our own footage. The underlying video lookup and download functions retrieved earlier MiniH3 originals. This first-segment submission sequence follows the documented API and local guard checks. No new segment was ordered for this guide.

我们用自有素材实际跑过分析、改编和复刻初始化，底层查单、取片方法已找回原有 MiniH3 原片。本页首段提交流程按接口说明及本地保护检查编写，未为这页新下分段订单。
