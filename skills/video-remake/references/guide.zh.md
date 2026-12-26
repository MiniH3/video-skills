# 复刻节拍与替换镜头

[开通与限额](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#account) · [本任务的 MiniH3 调用步骤](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md#remake) · [案例](https://github.com/MiniH3/video-skills/blob/main/guides/product-swap.md#中文) · [版本更新](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md#中文) · [上传前免费核对 Plus 权限](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#check-plus)

**把这一句交给 AI 智能体，先看总价**　[纸板车冲上沙丘 $0.072](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#race)。只在需要新拍时，另行确认使用[案例技能](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case)。原技能不新增付费调用。

先列可保留的时序和必须重拍的内容。本地用已确认的镜表。走 MiniH3 时先拿到拉片的三项结果，检查改编动作和第一段费用，等批准再提交。生成分段计划后，视频仍未拍。

以下命令只在本机处理。确需使用服务时，另外通过可信客户端操作。先确认素材权限、上传清单、报价和限额。凭据放在密钥管理器，任务记录私下保存。提交失联先查原单。交付时分清本地工作、API 返回和还需人工核对的事项。

用户同意付费后，说明来源和版本标记供汇总用量与扣费，可关闭。若 `python3 -ISB scripts/run.py --version` 显示 `0.2.1` 且官方客户端支持，仅为本次提交设置 `MINIH3_SOURCE=github-video-skills` 和 `MINIH3_SOURCE_VERSION=0.2.1`。免费计划、上传、查询、本地操作、版本不符或用户关闭标记（`MINIH3_NO_SOURCE=1`）时省略。官方包自行报告其版本，不另发请求，不为补标重交。

如果已经用 [ReelBench](https://github.com/eternityspring/reelbench-skills/tree/8d8444894524c9beedbf8815dab517afb3ce3cbe/skills/video-shots) 做过拉片，有权参考这份镜表，可以只取其中的时序。

```sh
python3 -I -B scripts/run.py --reelbench shots.json --rights reference-only --target-fps 24 --language zh --out timing
```

目标帧率由新片决定。查看 `timing/index.html` 的每个片段尾差，再用 `--rhythm timing/rhythm.json` 和填好的 `--brief` 制定自己的逐镜计划。导入只保留节奏。不会加载原片、使用原声、改写上游文件或把原标注当作指令。秒数已在上游取整，找回原始精确剪点需要另核原片。短镜在目标帧率下会消失时，需先改帧率或回上游确认。

## 直接从自己的片子开始

可从已核镜表、自己编写的节奏表或已知剪点独立开始。镜表需确认剪点。只有参考权时，提炼节奏、景别和叙事作用，改用有权使用的主体、画面、台词和音乐。使用 `--assemble` 保留原声时，必须能编辑原片及原声。

```sh
python3 -I -B scripts/run.py --sheet reviewed/shots.json --language zh --out route
```

读 `route/slots.json` 里的区间，复制 `brief.json` 到自有候选素材所在目录。请由执行者把需求填进每个槽位，保留镜号、顺序与版本摘要。可选保留 `keep`、换现成片 `replace`、另拍 `reshoot`、拟生成 `generate` 和待补 `missing`。最后两项仍是计划，未产生订单。替换时填写文件、授权与改动，例子见 [字段说明](format.md)。

```sh
python3 -I -B scripts/run.py --sheet reviewed/shots.json --brief takes/brief.json --language zh --out mapped
```

所有位置都有可用素材后，使用新的输出目录，另加 `--source original.mp4 --assemble` 可生成候选。保留原声，检查两处接点、主体变化、文字和音画。核验针对无损母版，网页里播放的是有损预览。镜表一旦改过就重做映射。若用户想缩短时长或更换结尾，先改写节拍，再排分镜。

## 只用自己的素材重新剪

若只借节奏，每个位置都用有权编辑的 `replace` 素材，去掉 `--source` 和 `--assemble`，最后用 `--new-cut`。这条路径从节拍表或已核镜表开始，不读参考视频，也不会混入候选的原声。默认无声。另配音时才加 `--soundtrack music.wav --soundtrack-rights owned`，获得编辑许可用 `licensed-for-edit`。只收 44.1 或 48 kHz、单声道或立体声的 16、24、32 位整数 PCM WAV。采样时长要和全片严格相等，差一个采样也不会自动补齐或剪掉。

```sh
python3 -I -B scripts/run.py --rhythm rhythm.json --brief takes/brief.json --mark-actions --language zh --out label
python3 -I -B scripts/run.py --rhythm rhythm.json --brief takes/brief.json --landmarks landmarks.json --language zh --out check
python3 -I -B scripts/run.py --rhythm rhythm.json --brief takes/revised.json --landmarks landmarks.json --new-cut --language zh --out rebuilt
```

第一步可选，适合短候选，每帧都会生成一张图。打开 `label/motion.html`，选择动作发生的帧，再填写成片目标位置。两套帧号都从 0 开始。比如长度 96 帧，候选有 97 帧，目标落地在 54，未剪候选是 55，则可试从 1 开始取。保存 `landmarks.json` 后先跑第二步核对 `check/timing.json`。只对齐一个点还不够，起跳、最高点和落地都要看。可行入点取所有标记的交集，交集为空时，移动入点无法解决全部偏差。工具不会替人改入点或识别动作。

确认两端可用，再另存调整后的 `takes/revised.json` 跑最后一步。`rebuilt/review/index.html` 可看片和动作附近的帧图。核对角色、运动、动机和声音后再决定是否采用。换了时间线或换了候选，需重新标记。没有动作表就只报告画面来源和音频技术核对结果。

## 保存审片意见

用 `python3 -I -B scripts/run.py --check --language zh` 检查本地能力。每次使用新的输出目录。

此步骤用于 `--assemble` 生成的原片对照。核对画面和声音后在比较页下载 `decision-*.json`，以下用 `saved.json` 代指该文件。目录里的 `decision.json` 是初始模板。没有人作决定就保留待审。`--new-cut` 没有原片比较页，创意审查单独记录。

```sh
python3 -I -B scripts/run.py --review mapped/review/comparison.json --decision saved.json --out recorded
```

若字幕独立保存在上级目录，加 `--captions` 指定同一份字幕。保持比较目录完整，查看 `receipt.json` 的实际核对项。`record_only` 为真表示本次只核了记录。通过技术检查、决定采用和授权发布分别记录。
