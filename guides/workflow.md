# Use MiniH3 on a script or video · 从文字或视频开始

[Set up a key](../START.md#account) · [快速开通](../START.zh-CN.md#account) · [Costs / 费用](cost.md) · [Updates / 更新](updates.md)

| I have · 手里有 | Start here · 从哪一步开始 |
| --- | --- |
| A finished video · 一条有权处理的片子 | [Get a shot list · 拉片](#breakdown) |
| My own story · 自己的文字 | [Make an outline · 原文改编](#text) |
| A full breakdown · 含镜头、剧情、资产的拉片 | [Choose changes · 改编清单](#adapt) |
| An approved script · 已确认的改编剧本 | [Plan shots · 出分镜](#shots) |
| A lost response · 改稿后掉线 | [Recover the latest version · 找回最新版](#recover) |
| A scene to restage · 要复刻的授权片段 | [Review a segment plan · 复刻分段](#remake) |

**Using an agent?** [Load the current video pack](../START.md#agent) and give it the request in the row you need below. Work with your own or licensed material. Explain where the material will go and quote each billable step before proceeding. Save job IDs and approved versions privately.

**用助手**　[加载当前视频包](../START.zh-CN.md#agent)后，直接选下方对应任务的委托语。只用自有或授权素材。每一步先说清要上传什么、预计花多少，再决定是否继续。任务号、批准的版本和返回内容都要私下保存。

<a name="setup"></a>

## Direct API setup · 自己调接口的准备

Use a key that permits the relevant tools. [Set the key](../START.md#key) privately, run `python3 -q` and paste the block below once. Run the examples you choose in that same Python session. Press Return on an empty line after a function definition. Until you call a tool this only defines two functions.

确认密钥允许所需工具，先[设置环境变量](../START.zh-CN.md#key)。运行 `python3 -q`，在同一 Python 会话先粘贴下方代码，函数结束后空行回车，再按需选择步骤。准备代码本身不上传、不开任务。

```python
import json, os, re, urllib.request

def tool(route, body=None):
    if not re.fullmatch(r"(?:breakdown-v1|adapt-v1|remake-v1|records|jobs/[A-Za-z0-9_-]+)", route):
        raise ValueError("Check the tool name or job ID")
    payload = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request("https://api.minih3.dev/v1/tools/" + route, data=payload)
    req.add_unredirected_header("Authorization", "Bearer " + os.environ["MINIH3_API_KEY"])
    req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=90) as response:
        return response.status, json.load(response)

def check(job):
    code, result = tool("jobs/" + job)
    print(code, result.get("status"), result.get("breakdown_id"), result.get("version"))
    return result

```

**For every asynchronous step** save the returned `job_id`. While the reply is HTTP 202, wait at least ten seconds between calls to `check(job)`. Respect `Retry-After`. On HTTP 200 inspect coverage, notices and output. For an error or a dropped connection, check the original job. Without a job ID, check usage before considering another request.

**所有异步步骤**　记下 `job_id`。HTTP 202 时至少隔 10 秒再运行一次 `check(job)`。如果服务给出 `Retry-After`，按它等待。HTTP 200 后核对覆盖范围、提醒与结果。报错或断线先查原任务，没有拿到任务号就先核对用量。

<a name="breakdown"></a>

## 1. Get a shot list · 拉片

> Break down my authorized video. Show the actual duration and price first. I only need the shot boundaries and camera moves. Stop after the table.
>
> 把有权处理的片子拉成一张镜表。先量实际时长、报费用。我只需要逐镜切点和运镜，拿到表就停。

**[API setup](#setup) · Paid on delivery / [准备](#setup) · 按交付计费。** At [20 Dec 2026 list prices](https://minih3.dev/api/pricing), `shot` costs US$0.020 for the first minute or part thereof. If adapting the video, choose `["shot", "story", "asset"]` **before** submission, about US$0.250 per started minute at the default analysis rate.

[拉片](https://minih3.dev/api-docs/zh/tool_breakdown_v1)只要镜头表，首个计费分钟约 0.020 美元。后续要改编，提交前将 `parts` 换成 `["shot", "story", "asset"]`，默认分析费每开始一分钟约 0.250 美元。按实际文件时长填写，保留小数。只选一个片源，已完成的 MiniH3 任务号或授权的 HTTPS 视频直链。

Use the measured duration, including fractions. Enter a completed MiniH3 job ID or a permitted HTTPS media URL. Running this block sends the source to [Breakdown](https://minih3.dev/api-docs/en/tool_breakdown_v1).

```python
parts = ["shot"]
source = input("Video task ID or HTTPS URL / 任务号或视频直链 ").strip()
source_key = "video_url" if source.startswith("https://") else "task_id"
seconds = float(input("Actual seconds / 实际秒数 "))
code, reply = tool("breakdown-v1", {source_key: source, "seconds": seconds, "contents": parts, "model": "minimax", "async": True})
job = reply["job_id"]
print(job)
```

Check later. Only repeat this read while waiting. / 稍后查询，等待期间只重复这一行。

```python
report = check(job)
```

On HTTP 200, fetch the shot table. If coverage is partial, inspect the missing sections first. Keep the `breakdown_id` for adaptation. / HTTP 200 再取镜表。若只交付了部分内容，先看缺失项。另存 `breakdown_id` 用于改编。

```python
print(report["breakdown_id"], report["contents"]["shot"]["coverage"])
record = report["contents"]["shot"]["record_id"]
code, table = tool("records", {"action": "get", "record_id": record})
print(table["data"].keys())
```

Inspect `table["data"]` privately. [Check the cuts](breakdown.md) and save the data before expiry. A shot-only breakdown is enough for editing. For adaptation the source also needs story and asset coverage.

私下查看 `table["data"]`，对照原片[检查切点](breakdown.md#中文)，过期前保存。只剪辑可到此为止，继续改编还需要剧情与资产。

<a name="text"></a>

## 2A. Start from text · 只有文字

> Use my authorized passage to draft a 15-second vertical outline. Keep the reveal for the last beat. Quote the outline first and wait before writing the script.
>
> 把我授权的这段文字改成 15 秒竖屏大纲，最后才揭晓。先报大纲价，未确认前不要继续写剧本。

**[API setup](#setup) · Paid stage / [准备](#setup) · 付费阶段。** Put 20–20,000 characters in a UTF-8 file named `scene.txt`. Target 10–300 seconds. Run only if you own the text or have permission. No video breakdown is needed. A fully delivered model-written standalone stage is US$0.020 at the [listed rate](cost.md).

将 20 至 20,000 字放入 UTF-8 的 `scene.txt`。目标片长 10 至 300 秒。确认原创或有权改编才可执行。无需视频拉片。单集单阶段调用模型并完整交付，按[公开价](cost.md#中文)约 0.020 美元。

```python
from pathlib import Path
text = Path("scene.txt").read_text(encoding="utf-8")
rights = input("Rights confirmed and cost approved? / 有权改编且同意付费？ [yes] ")
if rights == "yes":
    spec = {"content": text, "seconds": 15, "orientation": "portrait", "rights_confirmed": True}
    code, reply = tool("adapt-v1", {"stage": "outline", "text": spec, "async": True})
    print(reply["job_id"])

```

Use `check(reply["job_id"])` after submission. Review the outline before moving to [script and shots](#shots). / 提交后用 `check(reply["job_id"])` 查原任务。读完大纲再决定是否[继续剧本和分镜](#shots)。

<a name="adapt"></a>

## 2B. Adapt a video · 有视频拉片

> Use my breakdown. Ask what to keep and what to change. Show how each change affects the outline, script and shot list. Quote only the billable stages and stop for approval.
>
> 读取已有拉片，逐项确认保留和修改的部分。先说明哪些变化会影响大纲、剧本、分镜，只给需要付费的阶段报价，等我确认。

**[API setup](#setup) · Free intake / [准备](#setup) · 免费清单。** Use a breakdown with `shot`, `story` and `asset`. Enter its `breakdown_id`, distinct from the asynchronous job ID. / 使用含镜头、剧情、资产三项的 `breakdown_id`。异步作业号不能放在这里。

```python
source = input("Breakdown ID / 拉片编号 ").strip()
code, intake = tool("adapt-v1", {"stage": "intake", "source": source})
print(intake["adaptation_id"], intake["version"], intake["missing"])
print(intake["checklist"])
```

Use only choices the user made, with the fields returned for the item. Save those answers as a JSON object in `answers.json`. See the [answer schema](https://minih3.dev/api-docs/en/tool_adapt_v1). Repeat with the remaining answers using the new version each time. There is no need to invent a cast for a product shot.

根据[答案字段说明](https://minih3.dev/api-docs/zh/tool_adapt_v1)，把用户本次已明确的选项和所需字段写成 JSON 对象，放入 `answers.json`。每轮用刚返回的新版本继续。商品片没有人物就不要凭空设置演员。

```python
from pathlib import Path
answers = json.loads(Path("answers.json").read_text(encoding="utf-8"))
code, intake = tool("adapt-v1", {"adaptation_id": intake["adaptation_id"], "version": intake["version"], "stage": "intake", "answers": answers})
print(intake["version"], intake["missing"], intake.get("will_change_text"), intake.get("billable_stages"))
```

Finish the checklist before authorizing the outline. / `missing` 为空后，核对改动和计费阶段，再决定是否批准大纲。

<a name="shots"></a>

## 3. Review one stage at a time · 从大纲到分镜

> Use the approved version. Show who appears, who speaks, the prop state before and after each action and the camera movement. Return the shot list and stop before generating video.
>
> 用我确认的版本逐镜列出出镜人、说话人、道具前后状态和运镜。交分镜表，到此为止，先不生成视频。

**[API setup](#setup) · Potential charge / [准备](#setup) · 可能收费。** Use the latest approved adaptation ID and version. Start with `outline` after video intake. From an approved outline choose `script`. After approving that script choose `shots`. Check the [price per model-written stage](cost.md) before each submission. A stale earlier stage needs review before continuing.

填写用户已确认的改编编号与版本。视频清单完成后选 `outline`。大纲已确认选 `script`，剧本已确认选 `shots`。过期的前置阶段先处理，每次核对[可能产生的收费](cost.md#中文)，一次只交一步。

```python
adaptation = input("Adaptation ID / 改编编号 ").strip()
version = int(input("Approved version / 已确认版本 "))
stage = input("outline / script / shots ").strip()
if stage in ("outline", "script", "shots") and input("Approve this step and its cost? [yes] ") == "yes":
    code, reply = tool("adapt-v1", {"adaptation_id": adaptation, "version": version, "stage": stage, "async": True})
    print(reply["job_id"])

```

After submission, run `draft = check(reply["job_id"])`. On HTTP 200 review `draft.get("result")`, notices, completeness and the new version. [Check the board](storyboard.md) before generation.

提交后执行 `draft = check(reply["job_id"])`。HTTP 200 后看 `draft.get("result")`、提醒、完整度和新版本。[逐镜核对](storyboard.md#中文)后再决定是否出片。

<a name="recover"></a>
<a name="recover-zh"></a>

## 4. Recover a missing edit · 改完掉线怎么办

**[API setup](#setup) · Read only / [准备](#setup) · 只读。** If a paid stage may still be running, check its existing job first. For a lost edit response look up the adaptation ID. A record ID retrieves its particular version. The [official records guide](https://minih3.dev/api-docs/en/tool_records) explains retention and export.

收费步骤可能还在执行时先查原异步任务。改稿响应丢失，用改编编号找最新稿。旧记录号取得对应的历史版本。过期前按[记录说明](https://minih3.dev/api-docs/zh/tool_records)导出。

```python
adaptation = input("Adaptation ID / 改编编号 ").strip()
code, record = tool("records", {"action": "get", "record_id": adaptation})
latest = record["data"]
print(latest["version"], latest.get("parent_version"))
```

Inspect the edited fields, then compare the outline, props and camera direction. A saved change to one shot can leave conflicting descriptions elsewhere. If another person changed the version, reconcile it before continuing.

核对修改字段，再对照大纲、道具和运镜。一个镜头已保存，其他位置仍可能有旧描述。版本发生变化时先对齐，再继续。

<a name="remake"></a>

## 5. Remake one segment first · 先做一段复刻

> Start from my authorized breakdown. Use Plus at 480p and one approved reference image per segment. Show the segment plan, total billed seconds, split shots and estimated price. Stop. After my approval make only segment 1 and let me review it.
>
> 从我有权使用的拉片开始。选 Plus 480p，每段准备至少一张已批准的参考图。先给分段表、计费秒数、拆段和报价，等我确认后只做第一段，给我看片。

**[API setup](#setup) · Initialize / [准备](#setup) · 建立流程。** Use a three-part video breakdown. This opens the run for a vertical edit. It submits no video. For a project based on text, use the returned `next.remake` instructions instead.

填入包含镜头、剧情和资产的拉片编号。此处建立竖屏流程，不提交视频。原文改编完成分镜后，应按返回的 `next.remake` 进入。

```python
source = input("Breakdown ID / 拉片编号 ").strip()
code, session = tool("remake-v1", {"action": "start", "breakdown_id": source, "quality": "480p", "orientation": "portrait", "video_model": "minimax-h3-ref2va-plus"})
run = session["run"]
print(session.get("next"))
```

Keep each new signed `run` private. Follow [the returned steps](https://minih3.dev/api-docs/en/tool_remake_v1). Record your approved adaptation, review the plan and quote, then obtain budget approval. The `submit_body` step prepares a request. The paid video starts when `POST /v1/videos` accepts it. Record the returned task using the latest run. [Review segment 1 and the joins](remake.md#episode).

私下保存每次最新的签名 `run`，按[返回步骤](https://minih3.dev/api-docs/zh/tool_remake_v1)登记已经批准的改编，核对计划和报价，取得预算确认。`submit_body` 只准备请求。`POST /v1/videos` 受理后才开始计视频费。用最新的 run 登记任务，再[验收第一段和接缝](remake.md#episode-zh)。

[All tasks · 全部任务](../catalog/tasks.md) · [One photo · 一张商品图](product-shot.md) · [Series · 多集](remake.md#series)
