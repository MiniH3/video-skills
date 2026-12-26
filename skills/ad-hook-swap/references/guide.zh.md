# 广告只换开头

[开通与限额](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#account) · [本任务的 MiniH3 调用步骤](https://github.com/MiniH3/video-skills/blob/main/guides/hook.md#同一段实拍正文两种进入方式) · [案例](https://github.com/MiniH3/video-skills/blob/main/guides/cost.md#中文) · [版本更新](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md#中文) · [上传前免费核对 Plus 权限](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#check-plus)

**把这一句交给 AI 智能体，先看总价**　[只换前三秒 $0.060](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#opening) · [糖霜落下的瞬间 $0.060](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#pour) · [把广场刷成海 $0.120](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#ocean)。只在需要新拍时，另行确认使用[案例技能](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case)。原技能不新增付费调用。

锁定共同正文的第一帧，只估缺的开头。生成份数以批准为限。回放接缝、比对保护段和原声。技术匹配不能推断转化提升。

以下命令只在本机处理。确需使用服务时，另外通过可信客户端操作。先确认素材权限、上传清单、报价和限额。凭据放在密钥管理器，任务记录私下保存。提交失联先查原单。交付时分清本地工作、API 返回和还需人工核对的事项。

用户同意付费后，说明来源和版本标记供汇总用量与扣费，可关闭。若 `python3 -ISB scripts/run.py --version` 显示 `0.2.1` 且官方客户端支持，仅为本次提交设置 `MINIH3_SOURCE=github-video-skills` 和 `MINIH3_SOURCE_VERSION=0.2.1`。免费计划、上传、查询、本地操作、版本不符或用户关闭标记（`MINIH3_NO_SOURCE=1`）时省略。官方包自行报告其版本，不另发请求，不为补标重交。

本地先验证一个视觉变量。A 沿用已审原片，B 只替换开场画面。说明要验证的是先看商品整体还是先看细节，或其他单一差异。原声、演示证据、承诺、披露和行动提示均保留。更换口播会多出一个变量，应另建试验。

```sh
python3 -I -B scripts/run.py original.mp4 --rights owned --end 48 --cta-start 144 --candidate opening.mp4 --candidate-rights owned --change "先看旋钮" --lock "正文、原声、披露和结尾不变" --language zh --out test-v1
```

第 48 帧开始的正文完整保留，示例最后的行动提示从第 144 帧开始。以上是零起始帧号，请按实际片源调整。第一镜也可用已确认的镜表和 ID 指定。较长候选需明确起始位置，较短候选不自动变速。没有候选时只输出素材缺口和起止位置。仅支持零起点、直立画幅、恒定帧率、匹配规格的常规 8 位 YUV 素材。候选片声音不输出，原片最多一条单声道或立体声音轨。内嵌字幕等额外轨道需先明确处理办法。

打开 `index.html` 对照接点和行动提示，另核承诺与字幕内容。画面与原声校验以 `master.mkv` 为准，预览 MP4 会重新编码。可交付视觉假设和后续验证口径。不能仅凭对照片宣称提升完播、点击或成交。发布与广告投放另需授权。

## 三种开头要交几条片

先分清交付的是独立开头素材、带相同正文的完整剪辑，还是两者都交。另列原版是否也在交付范围。若用户的实际委托对数量有歧义，先核定再出片。内部试验可以明确标注自己的假设。参照[清单格式和计数表](format.md)整理 `openings.json`。以下例子只适合片头恰好 48 帧、结尾提示从第 144 帧起的片子。

```sh
python3 -I -B scripts/run.py original.mp4 --rights owned --language zh --end 48 --cta-start 144 --variants openings.json --change "哪种开场最能引出演示？" --lock "原有演示、原声、说明和结尾行动提示" --out study
```

打开 `study/index.html`，停在一个时刻切换版本，核对接点和结尾。`delivery.csv` 只列交付视频，`series.json` 包含计数与依据。独立片段是裁出的无声中间片，原始拍摄文件、带现场音素材、原始工程和媒体使用授权需要另行约定。完整片使用原声，外挂字幕只另存一份。回看页和编码副本不算新版本。

## 保存审片意见

用 `python3 -I -B scripts/run.py --check --language zh` 检查本地能力。每次使用新的输出目录。

没有候选时打开 `index.html` 查看原片切点、时长和保留项。可用 `--references picked/references.json` 绑定已核用途和排除项的素材清单，图片与清单放在同一目录。该参数适用于单版开头。未提交任务，未产生真实报价。

核对画面和声音后在比较页下载 `decision-*.json`，以下用 `saved.json` 代指该文件。目录里的 `decision.json` 是初始模板。没有人作决定就保留待审。

```sh
python3 -I -B scripts/run.py --review test-v1/comparison.json --decision saved.json --out recorded
```

若字幕独立保存在上级目录，加 `--captions` 指定同一份字幕。多版本请分别选择单版比较页的记录。保持比较目录完整，查看 `receipt.json` 的实际核对项。`record_only` 为真表示本次只核了记录。通过技术检查、决定采用和授权发布分别记录。
