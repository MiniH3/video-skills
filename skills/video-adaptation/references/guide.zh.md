# 改编成一场新戏

[开通与限额](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#account) · [本任务的 MiniH3 调用步骤](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#text) · [案例](https://github.com/MiniH3/video-skills/blob/main/examples/mitten/README.md#中文) · [版本更新](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md#中文)

**把这一句交给 AI 智能体，先看总价**　[藏好手套里的星星 $0.180](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#star)。只在需要新拍时，另行确认使用[案例技能](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case)。原技能不新增付费调用。

先把一个节拍对应到来源。要模型辅助时按文字或视频分别进入。分阶段确认费用。名字改了、动作或说话人仍错时先停，保存接口读回的最新版再继续。

以下命令只在本机处理。确需使用服务时，另外通过可信客户端操作。先确认素材权限、上传清单、报价和限额。凭据放在密钥管理器，任务记录私下保存。提交失联先查原单。交付时分清本地工作、API 返回和还需人工核对的事项。

用户同意付费后，说明来源和版本标记供汇总用量与扣费，可关闭。若 `python3 -ISB scripts/run.py --version` 显示 `0.2.1` 且官方客户端支持，仅为本次提交设置 `MINIH3_SOURCE=github-video-skills` 和 `MINIH3_SOURCE_VERSION=0.2.1`。免费计划、上传、查询、本地操作、版本不符或用户关闭标记（`MINIH3_NO_SOURCE=1`）时省略。官方包自行报告其版本，不另发请求，不为补标重交。

先明确给谁看、要改变什么、总时长和画幅。可直接读有改编权的 UTF-8 文本，空行分段。也可读已确认的 `shots.json` 或复刻方案 `remake.json`。只供分析的参考资料不能直接进入改编。原文字句、角色、素材和商业说法各自核实。

```sh
python3 -I -B scripts/run.py scene.txt --rights owned --language zh --out outline
```

执行者阅读原文后，复制 `outline/brief.json` 为 `rewrite.json`。先提出具体改法，再落到可见动作、台词、现场声音和入画出画状态。保留需要准确引用的原文，新增情节明确标注，删去的部分逐条写原因。不要要求用户自己填写技术文件。字段样例见 [节拍说明](format.md)。

```sh
python3 -I -B scripts/run.py scene.txt --rights owned --brief rewrite.json --language zh --out scene-v1
```

输出一份可审阅的场次、一张来源映射表和可交给分镜的 `beats.json`。逐段时长按整帧算，整段帧数之和必须等于总预算。已实测对白时长可填写 `voice_frames`。没有录音就保留待试读提示。字幕采用节拍内的暂定位置，剪辑前按实录校正。

如果有人接话、需要留白或延迟开口，使用 [`turns` 数组](format.md#multiple-speakers-or-delayed-delivery)，同一节拍不再填写单句台词和 `voice_frames`。如邮差在第 4 帧喊停，第 16 帧停声，船长在第 22 帧回应，前一句填 `start=4`、`end=16`。所有时间相对当前节拍起点，包含起点、排除终点。允许跨同一节拍内的分镜，不支持叠说。标 `draft` 表示试排，实际计时后才能填 `measured`。

交付时逐行核对 `mapping.csv` 的删改原因和 `wording.csv` 的原文。若有台词，`dialogue.csv` 使用全片绝对帧号，`dialogue-draft.srt` 使用毫秒。台词字面核对通过仍需要人确认含义、翻译和可用授权。

## 试读与人物核对

用 `python3 -I -B scripts/run.py --check --language zh` 查看依赖。节拍可以加 `"cast":{"visible":["邮差"],"offscreen":["船长"],"mentioned":["寄件人"]}`，分别表示出镜、画外和仅提及。已有角色表时使用具名 `turns`，说话人只能来自前两组。无人出镜的物件特写可填 `"visible":[]`。未填写时保留未知。查看 `cast.csv`。

打开 `scene-v1/read-through.html`，按正常停顿逐句试读，可点表计时或填整数毫秒。页面不用麦克风。下载本轮记录后执行下面的命令。

```sh
python3 -I -B scripts/run.py scene.txt --rights owned --brief rewrite.json --read-through read-through.json --language zh --out scene-timed
```

已有逐句录音时，可复制 `read-through.template.json` 到录音所在目录，保留 `basis`，将实际句子的一行改成 `{"id":"B2-01","wav":"line.wav","rights":"owned"}`。仅使用有权核对的文件。一句一份普通整数 PCM WAV，可用单声道或双声道，8 至 192 kHz，每份不超过 64 MiB 和 5 分钟，首尾静音会计入时长。

核对 `read-report.csv`。`fits` 表示时长能放下，`over` 表示需缩短台词或调整分镜，`unmeasured` 表示本轮没有计时。原有字幕和剪点保持不变。变更剧本后重新核。使用同一份改编节拍分镜时可沿用该轮记录。语气、口型和台词准确性需另验。
