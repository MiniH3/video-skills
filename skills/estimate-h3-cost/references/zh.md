# H3 费用速查

[技能说明](../SKILL.md) · [估价脚本](../scripts/h3_cost.py) · [历史价格](../scripts/h3-rates.json)

先说清用户在算哪一步的费用。用这个技能所在的文件夹运行，脚本只需要 Python 3.9 或以上。默认匿名读取[公开价格](https://minih3.dev/api/pricing)，不传视频、不查账户、不提交任务。

## 先试一条

```sh
python3 -ISB scripts/h3_cost.py product --budget-usd 1 --lang zh
python3 -ISB scripts/h3_cost.py opening --takes 2 --lang zh
python3 -ISB scripts/h3_cost.py bridge --lang zh
```

- 商品镜头预设为 r2v-1080p 的 480p 档、5 秒、无声。预算是美元，展示同价请求次数。两次请求只采用一条时，先按两次核费用。
- 广告开头预设为 ref2va 的 480p 档、3 秒。两次表示生成两个候选。若保留原开头只加一个新开头，填一次。
- 补镜预设为 fl2va 的 768p 档、5 秒。实际出片要首尾两张图，成片无声，拼接和原声另处理。

有用户自己的规格时，用 `video` 并明确填写模型、档位和秒数。核对[可用档位](https://minih3.dev/api-docs/zh/guides/models)，不要私自换模型或调整规格。

## 按步骤计费

```sh
python3 -ISB scripts/h3_cost.py breakdown --seconds 12 --contents asset --lang zh
python3 -ISB scripts/h3_cost.py adapt --stages outline,script,shots --lang zh
python3 -ISB scripts/h3_cost.py remake --model minimax-h3-ref2va --resolution 480p --segments 5,7 --redo 2 --lang zh
```

[拉片](https://minih3.dev/api-docs/zh/tool_breakdown_v1)默认模型首次完整交付按内容和计费分钟估算，资产会带上镜头与剧情。只要镜头表用 `shot`。[改编](https://minih3.dev/api-docs/zh/tool_adapt_v1)只算单集、调用模型且完整交付的阶段。已含分镜时不要重复计价。视频起步另算拉片费，已获授权的文字可直接做大纲，省去拉片费。

[复刻](https://minih3.dev/api-docs/zh/tool_remake_v1)按实际计划填写每段的计费整秒，不能靠片长猜段数。上例包括第一遍两段和第 2 段重做一次。这里只算 ref2va 与 ref2va-plus 的 480p 和 768p 视频生成。确认额外出图、声音、抓取、账号差异和已用额度。

给出来源、日期、规格、范围和假设。取价失败时停止，若使用 `--snapshot` 必须报出历史日期。已交片后，以实际扣款扣除已收退款，再除以采用数。未采用任何一条时只报支出和原因。
