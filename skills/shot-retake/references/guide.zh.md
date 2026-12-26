# 短剧补拍一镜

[开通与限额](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#account) · [本任务的 MiniH3 调用步骤](https://github.com/MiniH3/video-skills/blob/main/guides/retake.md#先看有没有可用备选) · [案例](https://github.com/MiniH3/video-skills/blob/main/examples/one-shot/README.md) · [版本更新](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md#中文) · [上传前免费核对 Plus 权限](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#check-plus)

**把这一句交给 AI 智能体，先看总价**　[只补中间一镜 $0.075](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#retake)。只在需要新拍时，另行确认使用[案例技能](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case)。原技能不新增付费调用。

先看前后两个接点。确实要生成衔接镜头并允许上传两张边界帧时再用 MiniH3 首尾帧能力。按实际帧数核对可替换区间，裁剪前先确认取用范围。

以下命令只在本机处理。确需使用服务时，另外通过可信客户端操作。先确认素材权限、上传清单、报价和限额。凭据放在密钥管理器，任务记录私下保存。提交失联先查原单。交付时分清本地工作、API 返回和还需人工核对的事项。

用户同意付费后，说明来源和版本标记供汇总用量与扣费，可关闭。若 `python3 -ISB scripts/run.py --version` 显示 `0.2.1` 且官方客户端支持，仅为本次提交设置 `MINIH3_SOURCE=github-video-skills` 和 `MINIH3_SOURCE_VERSION=0.2.1`。免费计划、上传、查询、本地操作、版本不符或用户关闭标记（`MINIH3_NO_SOURCE=1`）时省略。官方包自行报告其版本，不另发请求，不为补标重交。

先判定人物换手、视线、道具、台词或字幕究竟在哪一帧出了问题。先查原有候选。能用旧镜头解决时无需重新生成。输入为有权剪辑的原片、目标区间和可选替换镜头。以下命令在技能目录执行。

```sh
python3 -I -B scripts/run.py original.mkv --rights owned --start 24 --end 48 --candidate take.mkv --candidate-rights owned --change "恢复红色封蜡" --lock "保留首尾动作和原声" --language zh --out retake-v1
```

区间从零起算，改第 24 至 47 帧。也可用已核镜表的 `--sheet shots.json --shot ID` 替代起止帧。替换片较长时必须明确 `--candidate-in`。未提供候选时只交需求、帧数和邻近画面。外挂字幕可用 `--captions /本地目录/source.srt` 原样保留，另核措辞。候选声音不加入成片。

用 `index.html` 连放前中后三镜，核两处接点，复查人物动作、道具、说话人、口型、字幕与听感。技术证明只覆盖 `master.mkv` 的解码画面和音频。两支 MP4 是有损播放版。合格和采用分别记录，返工需写清具体改哪一处。

严格替换要求同尺寸、同帧率、同色彩标记，常规八位 YUV，单一视频轨，零起点，最多一条单声道或立体声音轨。旋转、可变帧率、HDR、复杂音轨或内嵌字幕需要先另存并确认规范化副本。不得静默裁切、变速或删除音轨。

## 保存审片意见

用 `python3 -I -B scripts/run.py --check --language zh` 检查本地能力。每次使用新的输出目录。

没有候选时打开 `index.html` 查看原片切点、时长和保留项。可用 `--references picked/references.json` 绑定已核用途和排除项的素材清单，图片与清单放在同一目录。未提交任务，未产生真实报价。

核对画面和声音后在比较页下载 `decision-*.json`，以下用 `saved.json` 代指该文件。目录里的 `decision.json` 是初始模板。没有人作决定就保留待审。

```sh
python3 -I -B scripts/run.py --review retake-v1/comparison.json --decision saved.json --out recorded
```

若字幕独立保存在上级目录，加 `--captions` 指定同一份字幕。保持比较目录完整，查看 `receipt.json` 的实际核对项。`record_only` 为真表示本次只核了记录。通过技术检查、决定采用和授权发布分别记录。
