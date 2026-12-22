# Take a video apart in MiniH3 · 从视频到可读镜表

[MiniH3 account](../../START.md#account) · [快速开通](../../START.zh-CN.md#account) · [Prices / 估价](../../guides/cost.md) · [Updates / 更新](../../guides/updates.md) · [Source / 代码](session.py)

**Only need cut points?** [Try the local breakdown first](../field-test/README.md#trace). For a MiniH3 report, follow the steps below. [Only have a script?](../../guides/workflow.md#text) Skip video analysis. [Already have a board?](../../guides/first-segment.md) Go straight to the segment plan.

**只找剪点**　可先[在本地拉一条实片](../field-test/README.zh-CN.md#trace)。需要 MiniH3 报告再按下方步骤做。只有[原文](../../guides/workflow.md#text)可以跳过视频分析，已确认分镜可[直接看分段](../../guides/first-segment.md#中文)。

<a name="open"></a>

## Open a private session · 在本机开一个私人目录

**Request labels** · Paid submissions include `github-video-skills` and `0.2.0` to measure usage and charges by release. These labels are the same for everyone and add no extra request. To omit them, run `export MINIH3_NO_SOURCE=1` before starting Python.

**调用来源** · 提交付费任务时会随请求带上 `github-video-skills` 和 `0.2.0`，便于 MiniH3 按版本汇总调用与扣费。两个值人人相同，不另发请求。在启动 Python 前执行 `export MINIH3_NO_SOURCE=1` 即可关闭。

Start in the root of your copy of [this repository](../README.md#local). Keep the whole folder. [session.py](session.py) uses local modules. Use Python 3.10+ and a terminal in Bash or Zsh. The commands below create a private folder outside the checkout, without uploading anything. If the folder exists, use a different name for a new project. To resume, use the existing folder and [restore the key](../../START.md#key).

在[下载的完整仓库根目录](../README.md#local-zh)，使用 Python 3.10 以上版本和 Bash 或 Zsh。以下命令在仓库外建立私人工作目录，不会上传。已有同名目录时，新项目另取名。找回已有工作时继续用旧目录并[恢复密钥](../../START.zh-CN.md#key)。请保留整个仓库，脚本依赖里面的模块。

```sh
PROJECT="$PWD"
umask 077
mkdir "$HOME/mini-video-review" && cd "$HOME/mini-video-review"
```

Check `pwd` before continuing. Put your rights-cleared `reference.mp4` here. Use a [limited MiniH3 key](../../START.md#account) that permits the chosen tools. A read-only key cannot collect tool results. Enter the key at the hidden prompt or inject `MINIH3_API_KEY` from a secret manager. Keep this terminal, the saved records and links private. Never paste a credential into an example.

用 `pwd` 确认当前目录，把获授权的 `reference.mp4` 放在这里。选一把允许对应工具的[限额密钥](../../START.zh-CN.md#account)。只读密钥不能领取结果。在隐藏输入提示处输入，或用凭据管理工具设置 `MINIH3_API_KEY`，保持终端和记录私密。不要把密钥写进脚本。

```sh
read -rs MINIH3_API_KEY && export MINIH3_API_KEY
```

```sh
python3 -ISB -i "$PROJECT/examples/minih3/session.py"
```

Only continue when the session says **Ready**. Enter one Python block at a time. A file is saved only if the name is new. Use a different name for another version. Leave with `raise SystemExit` and run `unset MINIH3_API_KEY` in your shell.

仅在看到“就绪”后继续。下方每次执行一个 Python 代码块。文件重名会停止，新版本另命名。退出用 `raise SystemExit`，回到终端后执行 `unset MINIH3_API_KEY`。

<a name="analyze"></a>

## Send one file for analysis · 交一条视频拉片

**Upload.** Check [the supported file sizes](../../guides/workflow.md#local) and [measure the whole file](../../tools/README.md#inspect) first. For a completed video from your own account within 24 hours, skip the upload and choose `task` below. Use `link` only for an authorized direct HTTPS video link. Start with the [official shopping guide](https://minih3.dev/api-docs/en/guides/ecommerce-tiktok) for a TikTok share.

**上传**　先看[文件限制](../../guides/workflow.md#local)，[量实际时长](../../tools/README.md#inspect)。24 小时内本人已完成的视频可跳过上传，下一步选 `task`。有权处理的 HTTPS 视频直链选 `link`。TikTok 分享页按[带货指南](https://minih3.dev/api-docs/zh/guides/ecommerce-tiktok)先取得可用片源。

```python
video_upload = upload("reference.mp4")
save_local("source.json", {"upload": video_upload})
```

**Paid analysis.** Choose `local` for the upload above. Enter the full duration including fractional seconds. Select `shot` for cuts, `adapt` for shots, story and assets, or `all` to include a transcript. The displayed estimate uses [20 Dec 2026 MiniMax list prices](../../guides/workflow.md#breakdown). A 61-second reference costs two minutes. Check [current prices](https://minih3.dev/api/pricing) and the spending limit before typing `yes`. The first successful collection can charge you.

**付费拉片**　上一步上传的文件选 `local`。输入含小数的实际总秒数。只要剪点选 `shot`，要改编选 `adapt`，另需台词选 `all`。显示的是 [2026 年 12 月 20 日 MiniMax 标价](../../guides/workflow.md#breakdown)，61 秒按两分钟算。对照[当前价格](https://minih3.dev/api/pricing)和密钥限额后才输入 `yes`。首次成功取回结果可能扣费。

```python
job = analyze()
save_local("analysis-job.json", {"job": job})
```

Wait at least ten seconds or longer if `Retry-After` says so. Repeat **only this check** for HTTP 202. If you closed the terminal, reopen [the same session](#open) in this folder and load `job = json.loads(Path("analysis-job.json").read_text())["job"]`. If the submission itself timed out without an ID, check usage first.

至少等十秒，若 `Retry-After` 要更久就按它等。HTTP 202 时只重复下面这一行。重开终端后在原目录[重新启动脚本](#open)，执行 `job = json.loads(Path("analysis-job.json").read_text())["job"]`。提交超时连编号都没收到时先核用量。

```python
report = check(job)
```

On HTTP 200 inspect `contents`, coverage, warnings and held questions. Continue only with the delivered fields. If the shot layer is missing, stop and check the original job. Do not request a full rerun for a missing field.

HTTP 200 后检查 `contents`、覆盖范围、提醒和待人工确认的问题。只有交付的层可以继续用。镜头层缺失就先查原单，不能因为缺一个字段就重跑整单。

<a name="save"></a>

## Save a report you can use · 保存能读、能改的结果

```python
save_local("analysis.json", report)
source = report["breakdown_id"]
print({name: part.get("coverage") for name, part in report["contents"].items()})
```

Use `"en"` or `"zh"`. [Records](https://minih3.dev/api-docs/en/tool_records) can return a readable Markdown report at no charge. A Chinese translation can fall back to English. Check the language. Read the file as local text because it may contain private links. Keep a separate private export before expiry if you need to restore a record.

用 `"en"` 或 `"zh"`。[记录接口](https://minih3.dev/api-docs/zh/tool_records)可免费生成可读报告。中文翻译失败时可能返回英文。用本地文本编辑器看，注意私人链接。需要日后读回记录的，过期前单独私下导出。

```python
save_local("read-through.md", report_for(source, "zh"))
```

To edit rows, retrieve the **shot record ID** rather than the async job ID. Pick the list containing actual shots by its path, count and columns. The helper reads the returned field names. If it finds no table, use the report or inspect the saved JSON privately. Never guess which list contains shots.

想改表格时取**镜头记录号**。先看列表位置、行数和列名，确认哪一组是镜头行，再输入编号。助手按实际返回识别列。找不到时看报告，或在本机检查保存的 JSON。别把异步任务号填在这里。

```python
record = report["contents"]["shot"]["record_id"]
code, table = tool("records", {"action": "get", "record_id": record})
save_local("shot-record.json", table)
groups = row_sets(table["data"])
save_local("shots.csv", choose_rows(groups))
```

Nested values remain JSON inside a cell. The helper prefixes text that could be interpreted as a spreadsheet formula. Check the JSON for exact original text. Compare the proposed cuts with [the actual frames](../../tools/README.md#inspect). **Editing a local CSV does not update your MiniH3 record.**

嵌套值在单元格里保留成 JSON。导出遇到可能当成公式的文字会加前缀，精确原文请看 JSON。拿[原片抽帧](../../tools/README.md#inspect)复核剪点。**改本地 CSV 不会改动 MiniH3 里的记录。**

<a name="cuts"></a>

## Move one boundary · 修正一个剪点

Only send a change you have checked. The cut number refers to the shot immediately before it in the input version. Enter an absolute time in seconds between the neighboring cuts. For example, if shot 4 ends too early and the confirmed transition is at 12.4 seconds, enter `4` and `12.4`. This [free correction](https://minih3.dev/api-docs/en/guides/remake-flow#breakdown-cuts) creates a new breakdown. The original stays available for its retention window.

仅在核实之后才改。剪点编号是输入版本中该剪点前一镜的序号。秒数填相邻剪点之间的绝对时间。例如第 4 镜结束早了，实看转场在 12.4 秒，才填 `4` 和 `12.4`。[免费校正](https://minih3.dev/api-docs/zh/tool_records)会产生一份新拉片，原版在保留期内仍能访问。

```python
cut = int(input("Cut number / 剪点编号 "))
when = float(input("Transition time in seconds / 转场秒数 "))
edit = {"op": "move", "cut": cut, "to": when}
print(edit)
```

Run the next block only after checking the change. / 对照无误再执行。

```python
code, changed = tool("records", {"action": "edit_cuts", "breakdown_id": source, "edits": [edit]})
save_local("revised.json", changed)
revised_source = changed["breakdown_id"]
save_local("revised.md", report_for(revised_source, "zh"))
```

Check the new times and actions by eye. The service recalculates references without rewatching the footage. Use the new ID when starting a new adaptation. Work in progress remains attached to the prior version. A saved local copy alone cannot continue an expired adaptation.

亲眼核新版的时间和动作。服务会重算引用关系，没有重新看过原视频。要从校正后的版本新开改编，用新编号。已经在做的项目仍然指向旧版。过期前请完成衔接，单靠本地留档不能续上过期改编。

<a name="answers"></a>

## Keep the timing, change the product · 保留节拍，换掉商品

**Swap the prop first.** With the [intake checklist](../../guides/workflow.md#adapt), read the actual `source_facts.props[].id` in the returned item. To replace one prop, put the following object in `answers.json`. Replace the placeholder with that exact ID. This is an example for an imaginary twist-cap cup. Adapt the description to verifiable facts. No story change is required to change a prop.

**先换道具。** 走[改编清单](../../guides/workflow.md#adapt)时，先读实际返回的 `source_facts.props[].id`。只换一件道具时，将下方对象保存为 `answers.json`，用刚查到的编号替换占位文本。例子是虚构的旋盖杯，描述要按实物改。换道具本身无需先改剧情。

```json
{
  "props": {
    "choice": "custom",
    "props": [
      {
        "for": "REPLACE_WITH_THE_RETURNED_PROP_ID",
        "mode": "change",
        "name": "twist-cap cup",
        "description": "Dark blue round lid with narrow vertical grooves. The screw threads are visible under the lid."
      }
    ]
  }
}
```

Use the [answer submission block](../../guides/workflow.md#submit-answers) once for the fields just confirmed. Use the new version for the next answer. The name can have up to 80 characters and the optional description up to 500. To remove an approved prop supply only `for` and `"mode": "drop"` in its array entry. Omitting the props choice keeps the original. Do not mix this [checklist](https://minih3.dev/api-docs/en/tool_adapt_v1) with a separate `intents` request. The prop ID, new photo upload ID and the `ref` for a planned segment serve different purposes.

把本次已确认的字段用[提交答案代码](../../guides/workflow.md#submit-answers)交一次。下一轮用返回的新版本。名称最多 80 字，可选描述最多 500 字。经确认要移除某件道具时，数组内那一项只填 `for` 和 `"mode": "drop"`。不答这一项默认保留。使用[清单](https://minih3.dev/api-docs/zh/tool_adapt_v1)时不要混用另一种 `intents` 调法。旧道具编号、新图上传编号和新分段里的 `ref` 各有用途。

### Check the old words separately · 再查旧台词

If the old line says “press the button,” changing the prop does not rewrite that line. Review the spoken words with the creator and request a script edit or confirm the story choice before the outline. / 原来台词说“按下按钮”，换了道具也要另改这句。在出大纲前确认剧情要求，或在剧本里单独编辑。

You need the three analysis layers. Follow [the intake step](../../guides/workflow.md#adapt) and inspect the checklist before supplying an answer. For an authorized twist-cap project, a creator might choose to keep the running time and rewrite the story to show how the lid opens. If those two choices match your checklist, this is one possible `answers.json` for that separate round.

需要镜头、剧情和资产三项。按[改编清单](../../guides/workflow.md#adapt)取回实际问题。做旋盖杯时，创作者可能决定保持原时长、重写开盖动作。若本次清单确实提供这两项，且已同意这两处改动，`answers.json` 可以这样填。

```json
{
  "seconds": {"choice": "keep"},
  "story": {
    "choice": "rewrite_plot",
    "direction": "Grip the new lid, turn it and lift it. Show the threads. Remove the button press, the click and the old claim."
  }
}
```

This directs the action. Confirm the new prop card as well. Supply the new product image to the matching reference under [plan](../../guides/first-segment.md#plan). Review the script for old words and the board for the old gesture. If the required option is missing, stop and consult the [official workflow](https://minih3.dev/api-docs/en/guides/ecommerce-tiktok#step-adapt). A direction to rewrite the plot cannot bind a product photo.

这段只改动作方向，仍要核新版道具卡。在[分段计划](../../guides/first-segment.md#plan)把商品图交给对应引用。再查剧本里的旧词和分镜里的旧动作。缺选项就停下查[官方说明](https://minih3.dev/api-docs/zh/guides/ecommerce-tiktok#step-adapt)。只写剧情方向还没有绑定商品图。

Read `missing` after every answer and use the new version next time. When the list is complete, review `billable_stages`. Approve [one stage at a time](../../guides/workflow.md#shots). If editing the current shot caused a timeout, [recover the latest version](../../guides/workflow.md#recover) before touching it again. See [how a fixed camera survived our correction](../field-test/review.md).

每轮读 `missing`，下一次用新版本号。答完后核 `billable_stages`，[逐阶段审批](../../guides/workflow.md#shots)。修改超时先[取回最新稿](../../guides/workflow.md#recover)。看[为什么我们改过动作后还要退回分镜](../field-test/review.md#中文)。

## What was checked · 验证范围

Our [lamp case](../field-test/review.md) used real MiniH3 analysis, adaptation, a shot edit and version recovery. This session is a new example. Its local checks cover inputs, exports and refusal paths. The optional report, cut edit and subsequent segment calls above or in linked instructions follow the documented API. We did not buy a new render to demonstrate them.

[灯具案例](../field-test/review.md#中文)实际做过 MiniH3 拉片、改编、编辑和读回。这里的会话是新写的示例，本地核输入、导出和中断。可选报告、校正剪点与后续首段操作按接口说明编写，没有为这套示例新开收费生成。
