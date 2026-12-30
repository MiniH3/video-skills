# 从一张照片到第一条 MiniH3 视频

[English](START.md) · [首页](README.zh-CN.md) · [注册与建密钥](#account) · [AI 智能体](#agent) · [终端](#terminal) · [API](guides/api.md#中文) · [找回结果](#recover) · [求助](#help)

**12 月 30 日**　[视频包 41 与电商包 20](guides/versions.zh-CN.md#v41) · [做上架图](guides/updates.md#listing-zh) · [视频提交前问价](guides/api.md#quote)

**把这一句交给 AI 智能体，先看总价**　[糖霜落下的瞬间 $0.060](examples/make.zh-CN.md#pour) · [只换前三秒 $0.060](examples/make.zh-CN.md#opening) · [开场两人同框 $0.150](examples/make.zh-CN.md#dialogue)

**照案例拍**　[一瓶香水从棚内到港口](examples/remixes/README.zh-CN.md#tide-port) · [20 类商品、5 个剧情](examples/remixes/README.zh-CN.md#menu) · [确认报价和素材后提交](examples/remixes/README.zh-CN.md#run)

**用一张有权上传的商品图，拍 5 秒方形视频。** Plus 480p [单次约 0.06 美元](https://minih3.dev/api/pricing)。新账号有 [0.50 美元试用额度](https://minih3.dev/api-docs/zh/guides/start-and-billing#get-started)，够拍第一条。再拍另计。[只查价](#terminal)

<a name="account"></a>

## 开通 MiniH3

**[注册](https://minih3.dev/sign-up?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=start) → [创建限额密钥](https://minih3.dev/keys) → [试拍一镜](#first-ask)**

1. 可用顶部的 Google 登录。用邮箱注册，填邮箱、验证码和密码。6 位验证码可含字母和数字，10 分钟内填回原页。没收到先查垃圾邮件，重发后只用最新一封。阅读并同意条款，如需真人验证请本人完成。注册后直接进入控制台。
2. 给密钥设好试拍上限，允许 `minimax-h3-ref2va-plus` 并检查剩余额度。在运行环境的密钥管理器里设置 `MINIH3_API_KEY`，别发到聊天、截图、代码或 Issue。
3. 选[AI 智能体](#agent)、[终端](#terminal)或 [API](guides/api.md#中文) 试拍。同一条片只提交一次。请求受理时扣费，明确被拒不扣费，运行失败自动退款。超时先[查原单](#recover)。

**先查余额，够用就跳过充值。** [看价目](https://minih3.dev/catalog?lang=zh)或[先算能拍几次](guides/cost.md#中文)。充值时付款页在当前标签页打开。付款或取消后回到[钱包](https://minih3.dev/wallet)，[确认是否扣款、余额是否到账](guides/updates.md#dec28-zh)，再决定是否重试。

也可以从具体任务开始。[MiniH3 场景](https://minih3.dev/catalog?lang=zh) · [单图做片](https://minih3.dev/catalog/product-photo?lang=zh) · [参考片换品](https://minih3.dev/catalog/swap-product?lang=zh) · [价格](https://minih3.dev/prices?lang=zh)

[六组实片对照](examples/comparisons/README.zh-CN.md) · [四类上手案例](examples/showcase/README.zh-CN.md) · [用仓库里的命令行](tools/README.md#photo-zh)

[只读密钥](https://minih3.dev/api-docs/zh/guides/start-and-billing#read-only-key)可以查看这个账号的所有视频和上传文件，同样需要保密。出片需要开通相应模型并有可用额度。[按其他场景开始](catalog/scenes.md#中文) · [查看更新](guides/updates.md#中文)

<a name="help"></a>

**还没建密钥就卡住了？** 登录 [MiniH3 客服](https://minih3.dev/support) 就能提问，余额为零也可以。写下在哪一步、看到什么提示，别附密钥或私人链接。请回到同一页看回复。

<a name="agent"></a>

## 让 AI 智能体做

选一个[能在电脑上运行命令、保存文件的 AI 智能体](https://minih3.dev/api-docs/zh/guides/agents#need)，例如 Codex 或 Claude Code。只有手机时，可先看[实片对照](examples/comparisons/README.zh-CN.md)。

装过技能包？[核对当前版本](#refresh)后，把[试拍要求](#first-ask)交给智能体。

**智能体找不到密钥？** 如果在终端设置了密钥，先完全退出智能体，再从同一个终端窗口启动它。只重发[试拍要求](#first-ask)。仍然失败就[逐项检查](https://minih3.dev/api-docs/zh/guides/agents#key-not-found)，不要把密钥粘贴到对话里。

[查安装目录与 Windows 步骤](https://minih3.dev/api-docs/zh/guides/agents#install)。在你信任的本地 AI 智能体中，选择[中文视频包](https://minih3.dev/skill/minih3-video.tar.gz)或[英文视频包](https://minih3.dev/skill/minih3-video-en.tar.gz)。按包内 `INSTALL.md` 安装到智能体读取技能的目录，再重新加载。希望按商品清单批量处理，可另看[电商包（中文）](https://minih3.dev/skill/minih3-ecommerce.tar.gz)和[换品步骤](guides/product-swap.md#中文)。本仓库的[估价技能](skills/estimate-h3-cost/references/zh.md)只算费用。

**手里只有商品链接？** 中文电商包 20 搭配一个视频包 41。[先核对智能体实际加载的版本](#refresh)。先[按站点估价](guides/cost.md#listing-zh)，再[查一张卡、选一款](guides/updates.md#shopping-zh)。账单按步骤分开。已有可靠资料和授权图，直接用下方的试拍要求。

**已经装过？** [看看视频包 41 增加了什么](guides/versions.zh-CN.md#v41)。有在途订单就保留目录，[先查原单](#recover)。升级无需重交。

<a name="refresh"></a>

### 保持技能包最新

**先核对正在用的那一份。** 不用密钥或商品链接，请 AI 智能体先做这件事。

> 只在本机检查。列出本次实际加载的 MiniH3 各包 `SKILL.md` 所在的项目相对目录，逐个对照同目录 `VERSION`，确认视频包里有 `scripts/h3.py`。有缺件或同名多份就停下。先别安装、提交或上传。

同名多份或路径对不上时，回原目录[只查旧单](#recover)。保留原处的回执、成片和 `.h3-submits.json`。新任务另开项目，只放一份核实过的视频包，做电商时再配一份电商包。缺脚本不用换密钥。

**再查更新。** [官网当前版本](https://minih3.dev/skill/latest.json)无需密钥。视频包和电商包分开核对。[这次改了什么](guides/updates.md#中文) · [按版本查变化](guides/versions.zh-CN.md) · [官方更新记录](https://minih3.dev/api-docs/zh/guides/agents#changelog)

- **视频包 27 及以下，或电商包 8 及以下**　先手动升级一次。可以告诉智能体「请从 minih3.dev 重新下载我用的 MiniH3 技能包，保留旧包，更新并重新加载，告诉我实际使用的目录和版本号。」如果仍是旧版，检查是否装了两份。
- **从视频包 28、电商包 9 开始**　智能体会在每次会话首次使用技能前检查版本。发现新版会给出版本号和更新说明入口，得到你同意后才安装。开始新项目时可以主动让它报告版本。正在做的项目先保持原版本。
- **视频包 30 和电商包 11**　[先看托管报价，或先转存一条](guides/updates.md#hosted-zh)。视频包新增 `references/hosted.md` 和 `references/export.md`。交出计划前先确认费用。
- **视频包 29 和电商包 10**　手上有多个镜头，可以请智能体读 `references/finish.md`。视频包另外在 `references/sources.md` 讲[本地文件怎么用](guides/workflow.md#local)。
- **自己在终端检查**　在对应的技能包目录执行 `python3 scripts/update.py`，只读。决定更新后才加 `--install`。它会处理同一父目录下可更新的 MiniH3 包，并在 `~/.minih3/old-packs` 保留旧版。更新后让智能体重读 `SKILL.md` 并核对 `VERSION`。

**已经看中某条样片？** 打开[选片页](examples/make.zh-CN.md)，复制对应的一句话。只问价不传图。安装 [GitHub 案例技能](skills/README.md#case-zh) 需要另行同意，它和官方视频包分开更新。

<a name="first-ask"></a>

### 交给 AI 智能体的第一项任务

还没安装视频包？[先装好并重新加载](#agent)，也可[直接调 API](guides/api.md#中文)。

把图片放在技能包之外、智能体能读取的工作目录，文件名用 `product.jpg`。可复制下面两段。第二段是可选的来源标记，删掉也能试拍。

> 读出当前加载的 MiniH3 视频包版本。37 至 41 版请用 `h3.py check --model minimax-h3-ref2va-plus` 免费核对，旧版可用 `GET /v1/models`。查不到就停下，不要切换型号。用本地 product.jpg 规划一条 5 秒方形商品镜头，模型 minimax-h3-ref2va-plus，480p。让镜头略微推近，保留原色、形状和标记，最后一秒停稳，不要配乐。先报一次的价格，等我同意再上传和提交一条。记下任务号，下载到 output，告诉我实际扣费和文件位置。超时查原任务，不重发。
>
> 如支持，向我说明用途后，仅为本次提交设置 `MINIH3_SOURCE=github-video-skills` 和 `MINIH3_SOURCE_VERSION=0.2.1`。如我已关闭标记就省略。

<a name="source"></a>

### 如何关闭来源标记

**案例技能另算版本。** [minih3-case](skills/README.md#case-zh) 只在提交视频时带 `github-video-skills` 和 `0.3.0`。想关闭请先设置 `MINIH3_NO_SOURCE=1`。下方 `0.2.1` 属于原有的文档和旧客户端示例，不要改写历史订单。

提交付费任务时，可随请求带上 `X-MiniH3-Source: github-video-skills` 和 `X-MiniH3-Source-Version: 0.2.1`，供 MiniH3 按版本汇总用量和扣费。这两个值人人相同，不另发请求。

视频包 41 的单条和批量视频请求已在发出前核对过标记开关。其他工具可能单独构造请求。来源统计只覆盖实际带标的提交。

- **AI 智能体**　直接告诉它「这次请省略来源标记」。
- **下方官方命令**　把 `MINIH3_SOURCE=…` 那一行替换为 `MINIH3_NO_SOURCE=1` 并保留行末的反斜杠。环境里已有标记时也能关掉。
- **仓库的 Python 客户端**　运行前执行 `export MINIH3_NO_SOURCE=1`。

在仓库根目录执行 `python3 -ISB tools/video.py --version` 可查 GitHub 客户端版本。官方包有自己的版本号。标记不影响计费，无需为补标重新提交。

<a name="terminal"></a>

## 用终端先估价，再生成

macOS 或 Linux，使用 Bash 或 Zsh、Python 3.9+、curl 和 tar。无需克隆仓库。以下命令在同一终端执行，下载到用户目录，与智能体的插件目录分开。只用官方默认服务地址。首次安装时运行这段，确认显示的版本号。已有旧包请先[核对版本并备份](#refresh)。下载失败就停下检查。

```sh
pack_dir="$HOME/.local/share/minih3"
mkdir -p "$pack_dir" &&
  curl -fsS --proto '=https' https://minih3.dev/skill/minih3-video.tar.gz -o "$pack_dir/minih3-video.tar.gz" &&
  tar -xzf "$pack_dir/minih3-video.tar.gz" -C "$pack_dir" &&
  cat "$pack_dir/minih3-video/VERSION"
```

下次开新项目可先运行 `python3 "$HOME/.local/share/minih3/minih3-video/scripts/update.py"` 查版本。

**只查单价，不用密钥，不上传。** 确认显示的是 Plus、5 秒和 480p。账号费率可能不同。

```sh
H3="$HOME/.local/share/minih3/minih3-video/scripts/h3.py"
python3 "$H3" estimate --model minimax-h3-ref2va-plus --seconds 5 --resolution 480p
```

<a name="key"></a>

**配置密钥。** 已安全设置环境变量可跳过。否则在自己的终端单独运行下面这一行。等它开始读取后输入密钥并回车，屏幕上不显示输入。不要把密钥拼进命令。

```sh
read -rs MINIH3_API_KEY && export MINIH3_API_KEY
```

<a name="check-plus"></a>

### 这把密钥能用 Plus 吗？

先在本机[配置密钥](#key)。只想[估价](#terminal)可以跳过这步。以下两种检查任选一种，都不会上传图片或扣费。

[视频包 41](#terminal) 的 `python3 "$H3" check` 会列出密钥可用的视频型号、所需素材和 5 秒参考价。只有 Plus 也能通过。下面的商品例子指定使用 Plus，请用这条命令单独确认。37 版也可以用。

```sh
H3="$HOME/.local/share/minih3/minih3-video/scripts/h3.py"
python3 "$H3" check --model minimax-h3-ref2va-plus
```

确认 `minimax-h3-ref2va-plus` 通过，再核对提交权限和可用额度。指定型号不可用时，检查会以退出码 1 停下。若提交返回 `permission_denied`，先查可用型号、所需素材和费用。换型号前要征得同意。

<details>
<summary>沿用旧包或只用 GitHub 工具，直接查 API</summary>

下方命令只到 MiniH3 [查模型](https://minih3.dev/api-docs/zh/guides/start-and-billing#first-call)，不传图、不创建任务、不收费。

```sh
python3 -ISB - <<'PY'
import http.client, json, os
key = os.environ.get("MINIH3_API_KEY")
if not key:
    raise SystemExit("Set MINIH3_API_KEY privately first. / 请先在本机配置密钥。")
conn = http.client.HTTPSConnection("api.minih3.dev", timeout=25)
try:
    conn.request("GET", "/v1/models", headers={"Authorization": "Bearer " + key})
    res = conn.getresponse()
    if res.status != 200:
        raise SystemExit("Model check failed / 查询失败 HTTP " + str(res.status))
    reply = json.loads(res.read(2_000_000))
    if reply.get("has_more") or not isinstance(reply.get("data"), list):
        raise ValueError
    if not any(r.get("id") == "minimax-h3-ref2va-plus" for r in reply["data"]):
        raise SystemExit("Plus missing. Stop here. / 未查到 Plus，请先停下。")
    print("minimax-h3-ref2va-plus ✓")
except (OSError, ValueError, AttributeError, http.client.HTTPException):
    raise SystemExit("Check incomplete. Stop here. / 查询未完成，请先停下。") from None
finally:
    conn.close()
PY
```

这条命令显示 `minimax-h3-ref2va-plus ✓` 才表示已查到。仍需确认密钥能提交和余额足够。

</details>

有权用 Plus 后，准备至少一张你有权使用的 PNG、JPEG 或 WebP 图片。GIF 先转为 PNG。只有 Plus 时选 480p 或 768p。仅有文字、需要口型同步或指定首尾帧时，先停下来核对其他可用能力。

没有查到就先停下。核对密钥的模型限制、分组和账号权限。若提交明确返回 [503 `model_not_found`](https://minih3.dev/api-docs/zh/guides/troubleshooting#model-503)，`unknown_model` 要核名字和账号，`model_not_in_key_group` 要核分组，`model_paused` 要等恢复。别为账号未开通的型号反复建密钥。请求超时或不知是否受理时，先[找原单](#recover)。

<a name="run"></a>

### 生成并保存一条视频

**想设美元上限？** 用[带限价的 API 例子](guides/api.md#quote)。那一镜是 768p 竖片，下方是 480p 方片，选一种拍即可。下方的公开估价不会给订单设上限。

把 `product.jpg` 放到技能包之外的项目文件夹，再从该文件夹执行。41 版会阻止在技能包内提交，避免升级时移动工作记录。**这一步会上传图片，受理后会扣费。** 只在同意本次费用时运行一次。脚本会提交、等待并把原片保存到 `./output`。

视频包 41 会按可选的 `MINIH3_SOURCE=…` 那一行，在提交视频时附上示例来源和版本。要关闭，删掉这行并在本终端运行 `export MINIH3_NO_SOURCE=1`。我们在发出请求前核过开关。视频包 34 忽略标记，不要为了补标重交。

```sh
H3="$HOME/.local/share/minih3/minih3-video/scripts/h3.py"
MINIH3_SOURCE=github-video-skills MINIH3_SOURCE_VERSION=0.2.1 \
python3 "$H3" submit --model minimax-h3-ref2va-plus \
  --image ./product.jpg --seconds 5 --orientation square --resolution 480p \
  --prompt '展示 <Picture 1> 中的实物。保持原有形状、颜色和标记。相机缓慢推近一点，最后一秒停稳，不要配乐。' \
  --wait --out ./output
```

**5 秒是请求的片长。** [排队和生成](https://minih3.dev/api-docs/zh/get_video#wait-time)可能需要数分钟或更久。看到任务号就记下。41 版生成时约每两分钟提示一次进度。视频做好后，如果传输较慢且持续收到数据，约 20 秒开始显示已下载量，之后约每分钟一次。保留终端，最后按打印的文件路径打开原片。完成后 24 小时内取片，以 `expires_at` 为准。实际时长可能略有不同。打开原片，核对首帧、中间和最后一帧的形状、颜色与文字，再听一遍声音。提示词不能保证无音乐。先看[商品镜头的验收方法](guides/product-shot.md#中文)，再决定是否花钱重做。

<a name="recover"></a>

## 查实扣、找回任务与下载

**先分清是哪一笔。** 用视频包 33 至 41 提交过，保留原目录和 `.h3-submits.json`，[先查是否受理](guides/updates.md#retry-zh)。换目录或加 `--new` 可能另开付费单。查商品收到 `pd_` 任务号，按[原编号领取商品结果](guides/updates.md#collect-zh)。第一次领取可能扣费。

看最近 5 条的任务号、状态和扣费。按你的任务号核对**单条**金额，也可查看[用量记录](https://minih3.dev/usage-logs)。提交超时或终端关闭后，先在新终端[恢复密钥](#key)再查询。没查到先核对时间与账号，别重新生成。

```sh
H3="$HOME/.local/share/minih3/minih3-video/scripts/h3.py"
python3 "$H3" list --limit 5
```

要看最近一条任务的计费秒数、档位和实扣，可以[直接查原单](guides/api.md#bill)。要查状态、补下载，把原任务号设为变量。只在本机保留，不要公开。

```sh
read -r TASK
```

输入任务号并回车。查询状态，`queued` 或 `in_progress` 时稍后再查，`failed` 时查失败原因与退款。

```sh
python3 "$H3" status "$TASK"
```

确认原单状态为 `completed`，核对有效期 `expires_at`，先找本地副本。**重试前，把已有成片、`.part` 与 `.part.json` 另备一份。** 第一次下载用空目录。续取时保留原目录和文件名。

```sh
python3 "$H3" fetch "$TASK" --out ./output
```

按视频包 41 打印的路径打开文件。同名时新片可能另存到了旁边。带 `.unchecked` 的文件仍待检查。播放到片尾，听一遍声音。文件为空或播不了，保留回执，[按原单排查](guides/updates.md#single-file-zh)。片子和字幕齐了，可以[交给剪辑师](guides/finish.md#handoff-zh)。

**下载中断？** 保留临时文件和输出目录，按原任务号只重跑上面的 `fetch`。多条片子可[按原批次名取回](guides/updates.md#fetch-batch-zh)。

**已完成却没下载到？** [先看有效期，再找已有副本](guides/updates.md#file-zh)。批量提交遇到退出码 4，先[逐行查受理情况](guides/updates.md#batch-zh)，避免重复付费。

如果临时输入了密钥，用完执行 `unset MINIH3_API_KEY`。接下来可[拼接验过的镜头](guides/finish.md#中文)、[拉片](guides/breakdown.md#中文)、[换开头](guides/hook.md#同一段实拍正文两种进入方式)或[查看全部任务](catalog/tasks.md)。
