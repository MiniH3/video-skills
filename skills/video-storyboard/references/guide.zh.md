# 把节拍拆成可拍的单镜

[开通与限额](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#account) · [本任务的 MiniH3 调用步骤](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#shots) · [案例](https://github.com/MiniH3/video-skills/blob/main/research/drama.md#中文) · [版本更新](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md#中文)

**把这一句交给 AI 智能体，先看总价**　[开场两人同框 $0.150](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#dialogue) · [空房铺地毯 $0.105](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#room) · [两镜剪一条预告 $0.210](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#trailer) · [刺猬的背亮起来 $0.120](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#glow)。只在需要新拍时，另行确认使用[案例技能](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case)。原技能不新增付费调用。

用户要看生成的分镜图时，先把确认过的节拍转成镜头表，用[视频包 40 询价](https://github.com/MiniH3/video-skills/blob/main/guides/storyboard.md#stills-zh)。图片另收费，未同意内容与费用就停在报价。本地布局、生成图和视频分开标明。

从单场剧本或已定时的改编稿开始。多格图有助于讨论站位，也可能被画进成片。拍一镜先选定一张参考，核实图片顺序。出镜人和说话人分开验，不默认上传整板。

以下命令只在本机处理。确需使用服务时，另外通过可信客户端操作。先确认素材权限、上传清单、报价和限额。凭据放在密钥管理器，任务记录私下保存。提交失联先查原单。交付时分清本地工作、API 返回和还需人工核对的事项。

用户同意付费后，说明来源和版本标记供汇总用量与扣费，可关闭。若 `python3 -ISB scripts/run.py --version` 显示 `0.2.1` 且官方客户端支持，仅为本次提交设置 `MINIH3_SOURCE=github-video-skills` 和 `MINIH3_SOURCE_VERSION=0.2.1`。免费计划、上传、查询、本地操作、版本不符或用户关闭标记（`MINIH3_NO_SOURCE=1`）时省略。官方包自行报告其版本，不另发请求，不为补标重交。

可以直接用自己的场景说明，或读取改编交付的 `beats.json`。执行者负责把自然语言整理成 [场景字段](format.md)，确认总时长、画幅、人物和必须出现的动作。走位图只需 Python 3.10+。添加授权参考图时还需 FFmpeg 与 ffprobe。

```sh
python3 -I -B scripts/run.py scene.json --language zh --out layout
```

先看一段节拍一格的布局，复制 `layout/coverage.json` 为 `directed.json`。反应、插镜或多人对白需要拆开时，在同一节拍下放多个不同 ID，逐格分配时长，帧数之和须与节拍相符。逐镜写清景别、动作、入画点、移动终点和机位变化。图上箭头表示画内移动，运镜另列。禁止将整张联系表当成单一首帧。

```sh
python3 -I -B scripts/run.py scene.json --coverage directed.json --language zh --out board-v1
```

打开 `index.html` 按时长预演，核对白、视线、道具、动作接点与待补素材。导出单格 SVG、拍摄表、资产表和 `board.json`。这些都是无声构图示意。已有角色或商品身份需要独立的授权参考，不能拿示意图当真实外观。

跨镜接话可在节拍中使用 [`turns`](format.md#across-the-cut)，按节拍起点计帧，允许停顿。播放时字幕会跨过同一节拍内的剪点，声音仍需另录。勾选参考帧后，有图的镜头会显示授权缩略图，其他镜头保持走位图。

如果同一节拍拆成两格，前一格填写 `"exit":{"封蜡":"红"}`，后一格填写 `"entry":{"封蜡":"红"}`。节拍首尾沿用剧本状态，冲突时回源修正。打开 `joins.csv` 查看每次切镜。`missing` 需要补状态，`review` 需要检查描述差异，`same-text` 只说明字面相同。即使两格都写红色，也要对照画面排查颜色、方向或手部位置是否跳变。

## 试读与人物核对

用 `python3 -I -B scripts/run.py --check --language zh` 查看依赖。节拍可以加 `"cast":{"visible":["邮差"],"offscreen":["船长"],"mentioned":["寄件人"]}`，分别表示出镜、画外和仅提及。已有角色表时使用具名 `turns`，说话人只能来自前两组。无人出镜的物件特写可填 `"visible":[]`。未填写时保留未知。查看 `cast.csv`。

每格还可以用 `visible` 声明当前画面里的人。用 `panel-list.csv` 核对逐格人物和缺图位置，用 `line-spans.csv` 核对一句台词实际落在哪几格。跨镜接话只计一次。

打开 `board-v1/read-through.html`，按正常停顿逐句试读，可点表计时或填整数毫秒。页面不用麦克风。下载本轮记录后执行下面的命令。

```sh
python3 -I -B scripts/run.py scene.json --coverage directed.json --read-through read-through.json --language zh --out board-timed
```

已有逐句录音时，可复制 `read-through.template.json` 到录音所在目录，保留 `basis`，将实际句子的一行改成 `{"id":"B2-01","wav":"line.wav","rights":"owned"}`。仅使用有权核对的文件。一句一份普通整数 PCM WAV，可用单声道或双声道，8 至 192 kHz，每份不超过 64 MiB 和 5 分钟，首尾静音会计入时长。

核对 `read-report.csv`。`fits` 表示时长能放下，`over` 表示需缩短台词或调整分镜，`unmeasured` 表示本轮没有计时。原有字幕和剪点保持不变。变更剧本后重新核。使用同一份改编节拍分镜时可沿用该轮记录。语气、口型和台词准确性需另验。

## 外部镜头表与单格选择

可选读 [外部镜头表的一部分字段](format.md#one-planned-shot-list)。`scene.json` 为本场剧本，`shot-list.json` 是在上游校验过的独立对象。必须先确认输入坐标原点，支持 `top-left` 或 `bottom-left`。以下假定已确认左上角。单场每镜只对应一个已有节拍编号，帧率一致，时长落在整帧，前后余量不算进剪辑。保留本场文案，导入结果只供修改。

```sh
python3 -I -B scripts/run.py scene.json --shot-list shot-list.json --list-rights licensed-for-edit --anchor-origin top-left --language zh --out proposal
```

逐镜检查 `shot-import.json` 和 `coverage.json`，补写动作、形状、场面和出入画状态，再用 `--coverage` 排一次。

有独立授权图时打开 `board-v1/choose.html`。选择一格，检查 PNG 并填写不沿用的部分。程序不会自动识别拼图。整张联系表不能当成一格，缺少单格图就先保留缺口。

```sh
python3 -I -B scripts/run.py board-v1/board.json --selection panel-choice.json --language zh --out picked
```

输出只有一张看过的预览图、清单、回执和查看页。预览尺寸可能小于原图，文字细节需复核。将 `picked/panel.png` 与 `picked/references.json` 保持同目录。补拍、单个广告开头或 `plan-shot` 可用 `--references picked/references.json` 绑定。没有上传和提交授权。
