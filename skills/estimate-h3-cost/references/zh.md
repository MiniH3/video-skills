# H3 费用速查

[技能说明](../SKILL.md) · [估价脚本](../scripts/h3_cost.py) · [历史价格](../scripts/h3-rates.json)

先说清用户在算哪一步的费用。用这个技能所在的文件夹运行，脚本只需要 Python 3.9 或以上。默认匿名读取[公开价格](https://minih3.dev/api/pricing)，不传视频、不查账户、不提交任务。

本技能只按公开价估算。需要按实际视频请求问价时，指给用户[单独的问价步骤](https://github.com/MiniH3/video-skills/blob/main/guides/api.md#quote)。估价技能不发送视频请求、密钥或文件。只有支持限价的视频提交按要求带了上限，才有这项保护。

## 用户要出片时

估价本身无需开通账号或安装生成包。用户想实际制作时，可[注册](https://minih3.dev/sign-up?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=estimate)、[创建限额密钥](https://minih3.dev/keys)并[完成首次调用](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md)。不能要求用户在对话中发密钥。生成用官网[中文视频包](https://minih3.dev/skill/minih3-video.tar.gz)、[英文视频包](https://minih3.dev/skill/minih3-video-en.tar.gz)或[中文电商包](https://minih3.dev/skill/minih3-ecommerce.tar.gz)。

每次开始生成项目时，用[免密钥版本清单](https://minih3.dev/skill/latest.json)对照实际加载包的 `VERSION`，说明[版本变化](https://minih3.dev/api-docs/zh/guides/agents#changelog)。旧包没有 `scripts/update.py` 时，先从官网下载并手动更新一次。安装、切换版本、上传和付费都先取得用户同意。本技能只估价。

用[分镜图报价](https://github.com/MiniH3/video-skills/blob/main/guides/storyboard.md#stills-zh)单列可选图费，核对当次单价和张数。文字分镜不含图片费。估价时不要付费出图。

先报总价和各步明细。查公开价无需密钥。为具体账号选型时，请本机的 AI 智能体[免费检查 Plus](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#check-plus)，不要索要密钥。为重做报价前，先查原单。有效期内下载原片不另付生成费。另拍一条单独计价。字幕先问清要哪些格式，一次选好。

## 先试一条

```sh
python3 -ISB scripts/h3_cost.py photo --budget-usd 1 --lang zh
python3 -ISB scripts/h3_cost.py opening --takes 2 --lang zh
python3 -ISB scripts/h3_cost.py bridge --lang zh
```

- 首次出片用 `photo`，即 Plus 的 480p 档、5 秒。原有 `product` 预设为 r2v-1080p 的 480p 档、5 秒、无声。预算是美元，展示同价请求次数。两次请求只采用一条时，先按两次核费用。
- 广告开头预设为 ref2va 的 480p 档、3 秒。两次表示生成两个候选。若保留原开头只加一个新开头，填一次。
- 补镜预设为 fl2va 的 768p 档、5 秒。实际出片要首尾两张图，成片无声，拼接和原声另处理。

有用户自己的规格时，用 `video` 并明确填写模型、档位和秒数。核对[可用档位](https://minih3.dev/api-docs/zh/guides/models)，不要私自换模型或调整规格。

## 按步骤计费

**查商品资料单列。** 按[各站价格表](https://github.com/MiniH3/video-skills/blob/main/guides/cost.md#listing-zh)手动加上交付的商品卡、有结果的搜索页、1688 图搜和确实补出数据的补查费。已有准确资料和授权图就跳过。估价无需商品链接、任务号或图片。

```sh
python3 -ISB scripts/h3_cost.py breakdown --seconds 12 --contents asset --lang zh
python3 -ISB scripts/h3_cost.py adapt --stages outline,script,shots --lang zh
python3 -ISB scripts/h3_cost.py remake --model minimax-h3-ref2va --resolution 480p --segments 5,7 --redo 2 --lang zh
```

[拉片](https://minih3.dev/api-docs/zh/tool_breakdown_v1)默认模型首次完整交付按内容和计费分钟估算，资产会带上镜头与剧情。只要镜头表用 `shot`。[改编](https://minih3.dev/api-docs/zh/tool_adapt_v1)只算单集、调用模型且完整交付的阶段。已含分镜时不要重复计价。视频起步另算拉片费，已获授权的文字可直接做大纲，省去拉片费。

[复刻](https://minih3.dev/api-docs/zh/tool_remake_v1)按实际计划填写每段的计费整秒，不能靠片长猜段数。上例包括第一遍两段和第 2 段重做一次。这里只算 ref2va 与 ref2va-plus 的 480p 和 768p 视频生成。确认额外出图、声音、抓取、账号差异和已用额度。

## 后期和检查

先问清要做哪些[后期步骤](https://minih3.dev/api-docs/zh/guides/product-line)和每一步的实测时长，保留小数。以下四行各自独立，时长不一样就分开算。

```sh
python3 -ISB scripts/h3_cost.py finish --steps join,music,subtitles,qc-basic --seconds 10 --lang zh
python3 -ISB scripts/h3_cost.py finish --steps qc-basic,product-check,text-check --seconds 15 --lang zh
python3 -ISB scripts/h3_cost.py finish --steps store-7d --seconds 22.5 --lang zh
python3 -ISB scripts/h3_cost.py finish --frames 2 --kuaishou 1 --lang zh
```

- `trim` 截段、`join` 拼接、`voice` 放入已有录音各自按成片秒数向上取整。这里只算后期，视频生成另计。
- [质检](https://minih3.dev/api-docs/zh/tool_qc_v1#product-check)选 `qc-basic` 或 `qc-full`。核台词、对原片或比参考图按完整档。商品和文字检查各自另加，片长最多 120 秒。提醒用户片子里的画面和商品图会发给分析模型服务。
- 存储在 `store-7d`、`store-30d`、`store-90d` 中选一个期限。截帧按张，快手取片按成功的单条数。计算器只估价，不取片。

## 报数时

给出来源、日期、规格、范围和假设。取价失败时停止，若使用 `--snapshot` 必须报出历史日期。已交片后，以实际扣款扣除已收退款，再除以采用数。未采用任何一条时只报支出和原因。
