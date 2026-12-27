# Make a clip or review one · 试拍和验片

[中文](#中文) · [Check an installation](#installed) · [Get a limited MiniH3 key](../START.md#account) · [Make a real H3 clip](../guides/product-shot.md) · [Check official versions](../guides/updates.md) · [Community projects](../catalog/skills.md)

**[Try the new takes](../examples/remixes/README.md#menu) · [从高播放参考到自己的镜头](../examples/remixes/README.zh-CN.md#menu)**　[50 IDs · Check the loaded copy](minih3-case/references/recipes.md#studies) · [查这条的总价](../examples/remixes/README.zh-CN.md#run)

**[Make a new clip](#case) · [按案例实拍](#case-zh)**　[16 starting points](../examples/make.md) · [16 个基础案例和价格](../examples/make.zh-CN.md)

**Already have a video?** Run the local reviewer first. **Need a new shot?** Choose a MiniH3 route in the last column. A skill can plan an action, hand a request to an agent and check a download. Its local script never spends money.

| You have | Run this skill | Bring back | To use MiniH3 |
| --- | --- | --- | --- |
| A clip and an uncertain cut | [video-breakdown](video-breakdown/SKILL.md) | Correctable shot list, neighbors, CSV | [Upload or reuse a task](../guides/workflow.md#breakdown) |
| An action to restage | [video-remake](video-remake/SKILL.md) | Per-shot timing, replacement list, optional cut | [Review the first segment](../guides/workflow.md#remake) |
| A story to shorten | [video-adaptation](video-adaptation/SKILL.md) | Timed beats, sources, omissions, words and voices | [Adapt text](../guides/workflow.md#text) or [a video](../guides/workflow.md#adapt) |
| A script | [video-storyboard](video-storyboard/SKILL.md) | Timed panels, cast, props, sightlines and joins | [Make a board](../guides/workflow.md#shots) |
| A photo and a product brief | [product-shot](product-shot/SKILL.md) | Framing check or review against a real take | [One-photo shot](../guides/product-shot.md) or [swap](../guides/product-swap.md) |
| One bad shot between two good ones | [shot-retake](shot-retake/SKILL.md) | Both joins and a check of unchanged frames | [Generate the gap](../guides/retake.md) |
| An ad with a working body | [ad-hook-swap](ad-hook-swap/SKILL.md) | Opening variations with a protected body | [Price and make one opening](../guides/hook.md) |

[estimate-h3-cost](estimate-h3-cost/SKILL.md) is a separate price helper. It can use public rates without an account. [Nine command-line tools](../tools/README.md) include a separate paid submission path. The [official video and commerce packs](../START.md#agent) are distributed by MiniH3 and follow their own version schedule.

<a name="case"></a>

## Shoot from an example

Choose [a new shot](../examples/remixes/README.md#menu) or [one of the 16 starting points](../examples/make.md). Point your agent at [minih3-case](minih3-case/SKILL.md). **This skill can call the paid API after approval.** The seven skills above plan or review a shot. The estimator is separate. You can use the case skill alone.

Already use the [skills CLI](https://github.com/vercel-labs/skills)? With permission, run this in a new project and choose your agent. Review the destination before accepting. This selects only `minih3-case`. The official MiniH3 video pack has a separate installer.

```sh
npx skills add https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case --skill minih3-case
```

Ask your agent to open the actual installed folder containing `SKILL.md`. To skip the CLI and its usage reporting, inspect the [repository ZIP](https://github.com/MiniH3/video-skills/archive/refs/heads/main.zip) and extract to a new folder. Open `skills/minih3-case`. Keep the entire folder. Pricing needs Python 3.10+. Files require FFmpeg and ffprobe. Check the active folder and version before reading prices.

```sh
python3 -ISB scripts/case.py --version
python3 -ISB scripts/case.py list
python3 -ISB scripts/case.py cost pour
```

Look for `0.3.0`, **50 recipe IDs** and `estimated_usd`. Older catalogs can also say 0.3.0. If `tide-port` or your chosen ID is missing, stop. Get approval before updating the whole skill and keep the old folder for existing orders. A price check needs no key or upload. Replace `pour` with your chosen ID. [Check Plus](../START.md#check-plus) and use the [quote and retrieval steps](minih3-case/SKILL.md) with a private folder outside the checkout. Review uploads and cost before confirming. [Resume existing orders](minih3-case/references/recipes.md#recover). Submissions carry `github-video-skills` and `0.3.0` unless you set `MINIH3_NO_SOURCE=1` in advance. `export_skills.py --all` exports only the seven local skills.

<a name="installed"></a>

## Installed a GitHub skill?

**Want a new H3 clip?** [Set up the MiniH3 video pack](../START.md#agent) and [try one shot](../START.md#first-ask). You need an account, a key with model access and credit. Check the quote before approving an upload or a paid request. Already submitted? [Find the existing job](../START.md#recover).

**Just checking the installation?** Try this request.

> Show me which skill you loaded and its folder. Run only its local check. Tell me what works and what is missing. Do not install software, upload files or spend credit.

For any of the seven production skills, run this in the active skill folder. Check `complete` and any `missing` items. You need Python 3.10+ and, for video, FFmpeg and ffprobe.

```sh
python3 -ISB scripts/run.py --check
```

For the cost helper, check that this prints its commands.

```sh
python3 -ISB scripts/h3_cost.py --help
```

**Still asked for a full checkout?** Check for `scripts/runtime/vkit/cli.py` in the production skill. If it is missing, keep your work and job receipts. [Download the full repository](../examples/README.md#local), [export to a new folder](#install), then reload and check the path again. This needs no API key.

## See what you get

[Get a copy](../examples/README.md#local). Use Python 3.10+ and FFmpeg / ffprobe. From the root of a full checkout, choose one exercise with a new output directory. No registration. No upload.

```sh
python3 -ISB examples/field-test/trace.py --out work/lamp
python3 -ISB examples/mitten/build.py --out work/drama
```

Open `work/lamp/02-checked/index.html` and `work/lamp/04-action/index.html`. The first contains human observations tied to the exact case clip. The second changes the prop and keeps the rhythm. Open `work/drama/03-board/index.html` for a timed, silent rehearsal. [Inspect the six actual takes](../examples/field-test/README.md) or [try a change of speaker](../examples/mitten/README.md).

<a name="install"></a>

## Use a skill independently

Read the chosen `SKILL.md` before enabling it. From a checkout you can run its script directly. If your agent needs a standalone directory, export it with the local runtime. The exporter writes new folders only. It does not modify your agent settings, install software or copy your work files.

```sh
python3 -ISB skills/video-breakdown/scripts/run.py --help
python3 -ISB tools/export_skills.py --skill video-breakdown --out work/chosen
python3 -ISB work/chosen/video-breakdown/scripts/run.py --check
```

Repeat `--skill` for more, or run `python3 -ISB tools/export_skills.py --all --out work/all-seven`. Put the **whole exported skill folder** under the skills directory your agent supports, then reload and ask it to report the active path. Copying only a checkout's `SKILL.md` leaves out the runtime. To update, export the reviewed revision into a new folder and keep the previous one until a test passes. [License and attribution](../RIGHTS.md).

> Use $video-breakdown on my local clip. Give me an editable timeline. Show both sides of the first uncertain cut, separate observations from guesses and stop before any upload.

## 中文

[快速开通](../START.zh-CN.md#account) · [用 H3 真拍一条](../guides/product-shot.md#中文) · [版本更新](../guides/updates.md#中文) · [社区技能项目](../catalog/skills.md)

**已有片子**，先用本地技能审。**要生成新镜头**，走最右边对应的 MiniH3 步骤。这七个技能的本地脚本都不会扣费。

| 手里有 | 用哪个 | 得到什么 | MiniH3 能接哪一步 |
| --- | --- | --- | --- |
| 视频，剪点拿不准 | [拉片](video-breakdown/references/guide.zh.md) | 可改镜表、邻帧、CSV | [上传或复用原任务](../guides/workflow.md#breakdown) |
| 一段要重新拍的动作 | [复刻](video-remake/references/guide.zh.md) | 时序、替换清单，可选重剪 | [先审首段](../guides/workflow.md#remake) |
| 原文或已授权的戏 | [改编](video-adaptation/references/guide.zh.md) | 节拍、来源、删改、台词和说话人 | [文字](../guides/workflow.md#text)或[视频](../guides/workflow.md#adapt)改编 |
| 剧本 | [分镜](video-storyboard/references/guide.zh.md) | 逐镜时长、人物、道具和接点 | [出分镜](../guides/workflow.md#shots) |
| 商品图 | [商品一镜](product-shot/references/guide.zh.md) | 框选保护区或对比已下载的试片 | [单图](../guides/product-shot.md#中文)或[换品](../guides/product-swap.md#中文) |
| 短剧里只有一镜不对 | [补拍一镜](shot-retake/references/guide.zh.md) | 核对两个接点和未改范围 | [补中间一段](../guides/retake.md#先看有没有可用备选) |
| 正文想保留的广告 | [换开头](ad-hook-swap/references/guide.zh.md) | 多版开头，核对正文和原声 | [估算并生成一个开头](../guides/hook.md#同一段实拍正文两种进入方式) |

另有[估价技能](estimate-h3-cost/references/zh.md)和[九个基础工具](../tools/README.md#中文)。真正的付费提交有独立步骤。[官方视频包和电商包](../START.zh-CN.md#agent)各自维护、单独核版本。

<a name="case-zh"></a>

### 选案例，让智能体生成

从[新实片与剪点](../examples/remixes/README.zh-CN.md#menu)或[16 个基础案例](../examples/make.zh-CN.md)选一镜，让智能体读取 [minih3-case](minih3-case/SKILL.md)。这是**一个会在确认后调用付费 API 的技能**。上面七个技能用于准备和检查，还有单独的估价工具。无需全装。

已在用 [skills 命令行](https://github.com/vercel-labs/skills)，经同意后可在新项目目录运行下面的命令，选择你的智能体，核对安装位置再确认。只选择 `minih3-case`。官方视频包另有安装入口。

```sh
npx skills add https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case --skill minih3-case
```

让智能体进入它实际加载的 `SKILL.md` 所在目录。若想跳过安装器和它的用量统计，可自行下载并检查[仓库 ZIP](https://github.com/MiniH3/video-skills/archive/refs/heads/main.zip)，解压到新目录。进入 `skills/minih3-case`，保留整个目录。只需问价，用 Python 3.10+ 即可。要处理素材，还要 FFmpeg 和 ffprobe。先核正在使用的路径和版本，再运行只读报价。

```sh
python3 -ISB scripts/case.py --version
python3 -ISB scripts/case.py list
python3 -ISB scripts/case.py cost pour
```

应看到 `0.3.0`、**50 个拍法编号**和 `estimated_usd`。旧目录也可能显示 0.3.0。如果列表没有 `tide-port` 或你要的编号，先停下。经同意后再更新完整技能，保留旧目录取回原单。问价不读密钥、不传图。换成你选的编号。按[提交与取片说明](minih3-case/SKILL.md)在仓库外建立私密目录，[检查 Plus 权限](../START.zh-CN.md#check-plus)。先看费用和将上传哪些文件，确认后才提交。中断就[按原单取片](minih3-case/references/recipes.md#recover)。此技能提交时带固定来源和版本 `github-video-skills` / `0.3.0`，提前设 `MINIH3_NO_SOURCE=1` 可关闭。`export_skills.py --all` 只导出七个本地技能。

<a name="installed-zh"></a>

### 装好 GitHub 技能后怎么用？

**想生成新镜头？** [开通并安装 MiniH3 视频包](../START.zh-CN.md#agent)，再[试拍第一镜](../START.zh-CN.md#first-ask)。需要账号、能用所选模型的密钥和可用额度。先核价，再决定是否上传和付费。提交过就先[查原单](../START.zh-CN.md#recover)。

**只想检查安装？** 把这句话发给 AI 智能体。

> 告诉我加载了哪个技能，在哪个目录。只做本地检查，列出哪些能用、缺什么。不要安装软件、上传文件或花钱。

七个制作技能都在各自目录里运行下面这条命令。看 `complete` 是否为真，缺项见 `missing`。需要 Python 3.10 以上版本，处理视频还需 FFmpeg 和 ffprobe。

```sh
python3 -ISB scripts/run.py --check
```

估价技能用这一条，能列出可用命令就说明程序可以启动。

```sh
python3 -ISB scripts/h3_cost.py --help
```

**仍提示需要完整仓库？** 检查制作技能目录里有没有 `scripts/runtime/vkit/cli.py`。缺文件时，保留原工程和任务回执。[下载完整仓库](../examples/README.md#local-zh)并[导出到新目录](#单独使用)，重新加载后核对路径。修复缺文件不用换密钥。

### 本地试一遍

[下载并打开完整仓库](../examples/README.md#local-zh)，准备 Python 3.10+、FFmpeg 和 ffprobe。从仓库根目录选一项，输出目录用新名字。无需账号，无上传。

```sh
python3 -ISB examples/field-test/trace.py --language zh --out work/灯
python3 -ISB examples/mitten/build.py --language zh --out work/手套
```

打开 `work/灯/02-checked/index.html` 看经人核过的记录，再看 `work/灯/04-action/index.html` 怎样保留节奏、换掉道具。打开 `work/手套/03-board/index.html` 看四张定时分镜。[看真实试片](../examples/field-test/README.zh-CN.md) · [练习改说话人](../examples/mitten/README.md#中文)

### 单独使用

先读所选技能的说明。在完整仓库可以直接运行。如果 AI 智能体需要单独的技能目录，在根目录导出技能及配套程序。导出只写新目录，不装软件、不改智能体的设置，也不复制用户项目。

```sh
python3 -ISB skills/video-breakdown/scripts/run.py --help
python3 -ISB tools/export_skills.py --skill video-breakdown --out work/选中
python3 -ISB work/选中/video-breakdown/scripts/run.py --check --language zh
```

多选时重复 `--skill`。要全部导出就执行 `python3 -ISB tools/export_skills.py --all --out work/七个技能`。把**导出的完整技能目录**放到智能体能读取的位置，重载后核当前路径。仅复制仓库里的 `SKILL.md` 会缺运行程序。升级时另导出一个目录，确认能用再换。[使用许可](../RIGHTS.md#中文)

> 用 $video-breakdown 看本地视频，给我可改镜表。先展示第一处不确定剪点的两侧，分清所见和推测。任何上传前停下来。
