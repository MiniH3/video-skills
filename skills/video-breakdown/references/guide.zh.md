# 拉片和修改剪点

[开通与限额](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#account) · [本任务的 MiniH3 调用步骤](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#breakdown) · [案例](https://github.com/MiniH3/video-skills/blob/main/examples/field-test/review.md#中文) · [版本更新](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md#中文)

**把这一句交给 AI 智能体，先看总价**　[两档换装，找剪点 $0.162](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#outfit)。只在需要新拍时，另行确认使用[案例技能](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case)。原技能不新增付费调用。

先本地标出疑点。只需远端镜头表时选 `shot`。若要接复刻，一起选 `shot`、`story` 和 `asset`。私下保存结果编号，回原片审剪点。本地 `shots.json` 不能当作接口编号。

以下命令只在本机处理。确需使用服务时，另外通过可信客户端操作。先确认素材权限、上传清单、报价和限额。凭据放在密钥管理器，任务记录私下保存。提交失联先查原单。交付时分清本地工作、API 返回和还需人工核对的事项。

用户同意付费后，说明来源和版本标记供汇总用量与扣费，可关闭。若 `python3 -ISB scripts/run.py --version` 显示 `0.2.1` 且官方客户端支持，仅为本次提交设置 `MINIH3_SOURCE=github-video-skills` 和 `MINIH3_SOURCE_VERSION=0.2.1`。免费计划、上传、查询、本地操作、版本不符或用户关闭标记（`MINIH3_NO_SOURCE=1`）时省略。官方包自行报告其版本，不另发请求，不为补标重交。

[先核片源](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#video-limits)，提交选异步。已有回执先查原单。仅遇到 `409 breakdown_in_progress` 才从 `error.details.job_id` 找回原异步编号。没拿到编号先停下核对。首次成功领取可能扣费，确认授权后用原账号按[查单步骤](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#resume-analysis)办理。

用 Grok 拉片收到终态 `breakdown_failed`，先核对本次未扣费。要换[默认分析方式](https://minih3.dev/api-docs/zh/guides/agents#v38)，重新报价，征得同意再提交。仅仅等得久或断线，先查原单。

只处理有权查看的本地视频。需要 Python 3.10+、FFmpeg 和 ffprobe。以下命令均在本技能目录执行，输出目录每次换新。

```sh
python3 -I -B scripts/run.py clip.mp4 --rights reference-only --language zh --out pass-01
```

打开 `pass-01/index.html`，按镜头看首中尾帧、剪点两边和存疑的短变化。可选择同一份本地原片定位。浏览器对某些编码和时码的定位有误差，逐帧证据以导出的 PNG 为准。若无声轨或只拿到截图，声音留空。不要凭外观断言生成模型或授权状态。

- 画面事实记录能直接看到的主体、动作和物件。把制作手法推测和叙事作用分开写。
- 连续镜头的自然转场允许保留为一个区间。闪白、快速运动和同机位切换均要回看片源。
- 编辑剪点用原片零起始帧号，逗号分隔。首帧和片尾不填。下载修改记录为 `corrected.json`。也可直接修改 `edits.json` 的副本。
- `confirm_cuts` 只在已核对所填边界后设为 `true`。可编辑权需要另有依据。`owned` 指自有，`licensed-for-edit` 指已许可对应编辑，`reference-only` 只供参考，`unknown` 指范围待核。

对同布景换机位等难例，可在第一次命令增加 `--method cross-check`。需要本机另装 PySceneDetect，片源须为单路、正向、从零开始的恒定帧率视频。打开「检查易混淆的变化」查看两侧画面，加减剪点。两种额外建议都来自 PySceneDetect，不能当作两名审片人的独立判断。没有选装组件时保留默认方式，直接核对原片。

```sh
python3 -I -B scripts/run.py clip.mp4 --language zh --previous pass-01/shots.json --edits corrected.json --out pass-02
```

未变区间沿用镜头 ID。拆分或合并的区间会重新编号，旧批注留在上版。重新检查受影响的镜头，再让下游读取最新镜表。按已知剪点直接进入时可用 `--cuts 24,48`，单镜用 `--cuts none`。表格和预览页只供本地复核，分享前另查画面、文字和源文件摘要的授权范围。

## 接手别人的时间表

已有 [VIDEO.md v1](format.md) 时，传原片和包含 `VIDEO.md` 的本地目录。

```sh
python3 -I -B scripts/run.py clip.mp4 --timeline handoff --rights reference-only --language zh --out imported
```

支持 `video/timeline.md` 里的单段连续时间表，也支持索引加 `video/timeline/01.md` 这类数字分段。分段按文件名顺序接起来，逐段核镜头数量、全片总数、重复镜号、空档和重叠。暂不接收混合写法、任意外部路径和复杂的来源字段。若有主片指纹就与本地文件核对，没有指纹时页面会提示人工确认。仅导入时序，文字和上游判断留在原包。

每个时间端点对齐到相邻的实际帧，刚好半帧时取后一个。可变帧率按原片逐帧时间戳计算。`proposals.json` 里的 `import` 列出分段数、被调整的时间数量和最大偏差。对齐后再看原片确认。导出的 `videomd` 默认是单段。另加 `--otio` 可选导出恒帧率的离线剪辑轨，需自备 OpenTimelineIO，剪辑软件中再链接原片。

## 同镜挑帧

用 `python3 -I -B scripts/run.py --check --language zh` 查看本地支持。若指定帧有遮挡或模糊，可在已确认的镜头内挑一帧作补充。以下以从零开始的第 47、48 帧为例，实际使用时按片长调整。每侧最多看 12 帧，不跨切点。

```sh
python3 -I -B scripts/run.py frames clip.mp4 --indices 47,48 --neighbors 6 --sheet pass-02/shots.json --width 500 --language zh --out close-look
```

打开 `close-look/index.html`。若改选，说明原因。下载 `choices-*.json` 后用实际路径代替下方的 `saved-choices.json`。

```sh
python3 -I -B scripts/run.py frames clip.mp4 --sheet pass-02/shots.json --study close-look/study.json --choices saved-choices.json --out checked
```

核对 `checked/selection.csv` 中指定帧、补充帧、偏移量与理由。原帧仍保留，不能把邻帧里才出现的动作算在原帧上。

## 只交出指定内容

常规 `videomd/` 会带原笔记和原片指纹。若要限制交给另一位剪辑师的材料，先确认分析权利与当前剪点，再生成选择页。

```sh
python3 -I -B scripts/run.py handoff --sheet pass-02/shots.json --language zh --out choose
```

打开 `choose/index.html`。默认只保留时长、各镜起止、镜数、语言和已知的恒定帧率。确需提供时，才填写每一镜的叙事作用、可见画面与实际运镜。要重连且允许识别原片时才勾选指纹。只拿到定帧图时，运镜留空。检查完后把下载的选择文件另存为 `selected.json`。

```sh
python3 -I -B scripts/run.py handoff --sheet pass-02/shots.json --selection selected.json --out prepared
python3 -I -B scripts/run.py handoff --sheet pass-02/shots.json --selection selected.json --verify prepared/exchange --out checked
```

打开 `prepared/index.html`，逐文件检查 `prepared/exchange/`。该目录有入口页、时间表和每镜一页的精简记录。每一页都从允许的字段新写。选择页、选择文件、回执、其他目录和原片留在本地。可以把 `--verify` 的参数改为另存的副本目录。多文件、少文件、换内容、放入链接，或使用不同版本的选择记录，都会导致校验失败。字节吻合仅说明副本符合选择，不代表对方已接收或获得授权。
