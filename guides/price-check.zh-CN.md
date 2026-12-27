# 五秒视频，三家比价

[English](price-check.md) · [选个案例](../examples/make.zh-CN.md) · [注册和建密钥](../START.zh-CN.md#account) · [首次调用](../START.zh-CN.md#first-ask) · [核实扣费](cost.md#中文) · [产品更新](updates.md#中文) · [19 笔合计](#volume)

**[同图两种预算](../examples/budgets/README.zh-CN.md)** · [换装多花 $0.018 改变了什么](../examples/budgets/README.zh-CN.md#jacket) · [只补一镜还是做整场](../examples/budgets/README.zh-CN.md#booth)

**MiniH3 Plus 实扣**　[甜点近景](../examples/first-takes/README.zh-CN.md#pour) 480p **$0.060**，[鞋扣拉远](../examples/first-takes/README.zh-CN.md#detail) 768p **$0.075**。两笔都与提交前的预估一致。

2026-12-26 国际站美元 API 价。一张图，约 16∶9 横屏，请求 5 秒，不带参考视频和音频。MiniMax 和 Seedance 只查官方价。仅比单次生成费，模型、像素和成片效果有差异。

## 480p 一次

| 平台和型号 | 5 秒 | 少付 |
| --- | ---: | ---: |
| [MiniH3 Plus](https://minih3.dev/api/pricing) | **$0.060** | 基准 |
| [MiniMax H3 NC](https://platform.minimax.io/docs/pricing/overview) | $0.110 | 45% |
| [MiniMax H3 Lite](https://platform.minimax.io/docs/pricing/overview) | $0.125 | 52% |
| [MiniMax H3 Highspeed](https://platform.minimax.io/docs/pricing/overview) | $0.200 | 70% |
| [MiniMax H3 (RH)](https://platform.minimax.io/docs/pricing/overview) | $0.190 | 68% |
| [Seedance 2.0 Mini](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.18 | 67% |
| [Seedance 2.0 Fast](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.28 | 79% |
| [Seedance 2.0](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.35 | 83% |
| [Seedance 2.5 Flash](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.340 | 82% |
| [Seedance 2.5](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.514 | 88% |
| [Seedance 2.6 Flash](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.250 | 76% |
| [2.6 Flash 活动](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.200 | 70% |

点击型号核对原价。**少付**按（该行价格 − $0.060）÷ 该行价格取整。以 [MiniH3 Plus](https://minih3.dev/api/pricing) 每秒 $0.012 为基准。MiniMax NC 是扩展型号。标准 H3 请求 480p 时[转到 RunningHub](https://platform.minimax.io/docs/api-reference/video-generation-v2-create)，按 [RH 每秒 $0.038](https://platform.minimax.io/docs/pricing/overview)计算。

2.6 Flash 的优惠按原价示例乘 0.8。按 UTC+8，2026 年 12 月 22 日 21 时开始，个人至 2027 年 1 月 14 日结束，企业至 1 月 31 日结束，适用情况以平台为准。2.6 标准版没有 480p。Seedance 按实际用量计费，示例已取整。不要把表中估值当作保证价或按比例外推到带参考视频的任务。

**首帧模式另看。** [BytePlus](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) 的旧款 Seedance 1.0 Pro 和 Pro Fast 在同样 5 秒、16∶9、480p 条件下示例约 $0.12 和 $0.05。后者比这条 MiniH3 少约 $0.01。它们支持[用图片作首帧](https://docs.byteplus.com/en/docs/modelark/video-generation-tutorial?redirect=1)，与这里使用的参考图模式有区别。

## 768p 单列

以 MiniMax 标准 H3 的 $0.400 为基数，MiniH3 这一镜省 $0.325，约 81%。

同一张图，请求 5 秒。[MiniH3 Plus](https://minih3.dev/api/pricing) **$0.075**。[MiniMax 国际站](https://platform.minimax.io/docs/pricing/overview) 的 H3 Lite 为 $0.200，Highspeed 为 $0.300，标准 H3 为 $0.400。[Seedance 2.0 系列](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing)提供的邻近档是 **720p**，Mini、Fast、标准版的示例分别约 $0.38、$0.60、$0.76，不能写成 768p。

<a name="volume"></a>

## 这一批 19 笔，按同样的秒数算

这批用图做视频，每单 1–2 张图片、4–12 秒。480p 请求 32 秒，768p 请求 91 秒。[MiniH3 实扣](../examples/first-takes/receipts.csv)为 **32 × $0.012 + 91 × $0.015 = $1.749**。其他行按 [MiniMax 官方费率](https://platform.minimax.io/docs/pricing/overview)换算，没有把素材送给对方。

| 平台 | 共 123 秒 | MiniH3 少付 |
| --- | ---: | ---: |
| MiniH3 Plus | $1.749 | — |
| MiniMax H3 NC | $3.434 | 49% |
| MiniMax H3 Lite | $4.440 | 61% |
| MiniMax H3 Highspeed | $6.740 | 74% |
| MiniMax H3 | $8.496 | 79% |

[逐案例估算表](../examples/first-takes/compare-usd.csv)。NC 是扩展型号。标准 H3 的 480p 按 [RunningHub 路由](https://platform.minimax.io/docs/api-reference/video-generation-v2-create)，768p 用标准价。Seedance 相邻档是 720p，按 token 结算，不用 5 秒示例推整批费用。这里只比较请求成本，未验证其他模型能否交付同样的画面。

<a name="cny"></a>

## 中国站，人民币

| 480p，单图 5 秒 | 单条 |
| --- | ---: |
| [MiniMax H3 Lite](https://platform.minimax.cn/docs/pricing/overview) | ¥0.80 |
| [MiniMax H3 Highspeed](https://platform.minimax.cn/docs/pricing/overview) | ¥1.30 |
| [火山方舟 Seedance 2.0 Mini / Fast / 标准](https://console.volcengine.com/ark/region%3Acn-beijing/docs/model-pricing) | 约 ¥1.16 / ¥1.86 / ¥2.31 |
| [火山方舟 Seedance 2.5 Flash / 标准](https://console.volcengine.com/ark/region%3Acn-beijing/docs/model-pricing) | 约 ¥2.21 / ¥3.36 |
| [火山方舟 Seedance 2.6 Flash](https://console.volcengine.com/ark/region%3Acn-beijing/docs/model-pricing) | 原价约 ¥1.49，八折约 ¥1.19 |

[MiniMax 中国站](https://platform.minimax.cn/docs/pricing/overview)的标准 H3 在 768p 为 ¥0.50/秒，即 5 秒 ¥2.50。MiniH3 账单用美元，人民币展示需按实际兑换和支付渠道另核。

[一张滚筒图，四次试拍](../examples/showcase/README.zh-CN.md#shop)共花 $0.240，即使最终只用一条，也要计入四次费用。单次价未含重拍、素材制作、额外工具、套餐、税费或赠额。

## 用自己的片子怎么算？

- **只换一个开头**。[酥卷案例](../examples/comparisons/opening.md#zh)保留原广告，只新拍 4 秒 768p，估 $0.060。剪入 3 秒仍按请求的 4 秒算。做对照时曾拍两版开头和正文，合计 $0.210。
- **两款分别拍**。[两款鞋](../examples/comparisons/product.md#zh)各 6 秒 768p，2 × $0.090 = $0.180。对照在本机完成。把商品自动放进已有视频是另一套流程。
- **带视频或多张图**。MiniMax 旗舰版每单前五张图免图片费，视频输入另按时长计。[BytePlus](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) 有视频输入时换用另一组费率，还可能有最低用量。MiniH3 案例中的原广告和待补片段留在本机，远端只收明确确认的图片与拍摄要求。

## 交给 AI 智能体

```text
用 https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case 的 pour 给我的甜点拍一条 5 秒横片，先查 MiniH3 实时价、列出上传内容，等我确认再做，最后交片并核实扣。
```

[查看甜点实例](../examples/make.zh-CN.md#pour) · [核对访问权限](../START.zh-CN.md#check-plus) · [提交后查原单](../START.zh-CN.md#recover)

案例脚本只向 MiniH3 请求生成，不向其他平台传素材。可以先在 [技能目录](../skills/minih3-case/SKILL.md) 执行 `python3 -ISB scripts/case.py cost pour`，无需账户。外部报价是上述日期的快照。MiniH3 在提交前重查公开价，变动时停止。账号费率、实际扣费与退款看原单。需要硬性限额时先设置专用密钥上限。
