# 同一份素材，两种预算

[English](README.md) · [开通建密钥](../../START.zh-CN.md#account) · [首次调用](../../START.zh-CN.md#first-ask) · [先问价格](#run) · [恢复原单](../../skills/minih3-case/references/recipes.md#recover) · [产品更新](../../guides/updates.md#中文)

**两张图，一件夹克。** 同样在 2.75 秒，$0.072 那版外套已合上，$0.090 那版还露着白 T 恤。[直接看这一帧](#jacket)。

点 A 或 B 看去声实片，再复制对应的一句。先查公开价，经你确认才上传和付费。想同步播放和逐帧看，完整保留仓库目录，打开 `examples/budgets/index.html`。

| 手里有什么 | A | B | 两版都做 |
| --- | --- | --- | ---: |
| [换装](#jacket) | [瞬间换装 $0.072](outfit.mp4) | [双手拉衣襟 $0.090](jacket-768.mp4) | $0.162 |
| [酥点](#pastry) | [只追果酱 $0.060](jam-close.mp4) | [掰开看夹心 $0.090](pastry-pull.mp4) | $0.150 |
| [滚筒](#roller) | [板上演示 $0.060](../first-takes/paint.mp4) | [广场水面 $0.120](../first-takes/ocean.mp4) | $0.180 |
| [运动鞋](#shoe) | [白底看轮廓 $0.075](shoe-white.mp4) | [落水特写 $0.090](shoe-drop.mp4) | $0.165 |
| [萤火虫](#firefly) | [全身看亮起次序 $0.105](../showcase/glow.mp4) | [近景看鼻尖 $0.120](../first-takes/glow.mp4) | $0.225 |
| [玩具车](#rover) | [爬坡一镜 $0.072](../first-takes/race.mp4) | [两镜揭晓 $0.210](../first-takes/trailer.mp4) | $0.282 |
| [放映室](#booth) | [补蝴蝶特写 $0.075](reel-insert.mp4) | [人物反应整场 $0.180](reel-scene.mp4) | $0.255 |

2026 年 12 月 22 至 26 日的 MiniH3 Plus 视频实扣。[15 笔记录](receipts.csv)合计 **$1.419**，每笔只加一次 `charged_usd`。部分镜头也在[首批实片](../first-takes/README.zh-CN.md)，两份记录存在重叠。未含制图、另调工具、剪辑和重试。

每组原图都核过文件指纹。只有换装组单独变更分辨率，其余六组比较不同制作方案。每种拍法只举一个样本。12 月 22、23 日的旧镜头另写了公开示例指令，沿用原片的请求时长和分辨率。生成结果会有变化。

<a name="jacket"></a>

## 1 · 外套哪一帧合上？

成年模特照、夹克图，按此顺序 · B 多花 $0.018 · 两版合计 $0.162

| A · 瞬间换装 | B · 双手拉衣襟 |
| --- | --- |
| <a href="outfit.mp4"><img src="jacket-a.jpg" width="184" alt="A · 瞬间换装 · $0.072"></a> | <a href="jacket-768.mp4"><img src="jacket-b.jpg" width="184" alt="B · 双手拉衣襟 · $0.090"></a> |
| [$0.072 · 6 s · 480p](outfit.mp4) | [$0.090 · 6 s · 768p](jacket-768.mp4) |

2.75 秒时，A 的外套已合上，B 的双手之间还露着白 T 恤。A 背景偏紫，B 是黑底。 再看 A 的黄色袖子下方，多出的两截手臂到 3.25 秒已看不到。想做跳切，可从这里切入。想保留整理衣襟的动作，就看 B。

两张原图及顺序、提示、随机种子、时长和方向都相同，只换分辨率。一组对照无法预测下一次的结果。

**A · 复制给 AI 智能体 · `outfit --first`**

> 我有成年模特照、夹克图，按此顺序。用 MiniH3/video-skills 的 minih3-case，只选 outfit --first。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

**B · 复制给 AI 智能体 · `jacket-768`**

> 我有成年模特照、夹克图，按此顺序。用 MiniH3/video-skills 的 minih3-case，只选 jacket-768。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

<details><summary>终端报价，任选一条</summary>

先按[使用步骤](#run)设置路径。只运行选定的一条，报价用新的私密目录。

```sh
# A
python3 -ISB scripts/case.py quote outfit --first --image "$PHOTO" --image "$SECOND" --run "$RUN"
# B
python3 -ISB scripts/case.py quote jacket-768 --image "$PHOTO" --image "$SECOND" --run "$RUN"
```

</details>

[从报价到取片](#run) · [七组总览](README.zh-CN.md)

<a name="pastry"></a>

## 2 · 镜头需要拍到馅吗？

一张酥点外观图 · B 多花 $0.030 · 两版合计 $0.150

| A · 只追果酱 | B · 掰开看夹心 |
| --- | --- |
| <a href="jam-close.mp4"><img src="pastry-a.jpg" width="184" alt="A · 只追果酱 · $0.060"></a> | <a href="pastry-pull.mp4"><img src="pastry-b.jpg" width="184" alt="B · 掰开看夹心 · $0.090"></a> |
| [$0.060 · 4 s · 768p](jam-close.mp4) | [$0.090 · 6 s · 768p](pastry-pull.mp4) |

3.75 秒时，A 的红色果酱沿酥皮滑落。B 掰出了粉色夹心，原图没有展示内部。 只有外观图就选淋酱。要展示夹心，先备好获准的剖面参考，逐项核实颜色和质地。

同一张图、同为 768p，动作、景别和请求时长不同。画面中的夹心是虚构的。

**A · 复制给 AI 智能体 · `jam-close`**

> 我有一张酥点外观图。用 MiniH3/video-skills 的 minih3-case，只选 jam-close。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

**B · 复制给 AI 智能体 · `pastry-pull`**

> 我有一张酥点外观图。用 MiniH3/video-skills 的 minih3-case，只选 pastry-pull。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。真实商品先核对夹心。

<details><summary>终端报价，任选一条</summary>

先按[使用步骤](#run)设置路径。只运行选定的一条，报价用新的私密目录。

```sh
# A
python3 -ISB scripts/case.py quote jam-close --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote pastry-pull --image "$PHOTO" --run "$RUN"
```

</details>

[从报价到取片](#run) · [七组总览](README.zh-CN.md)

<a name="roller"></a>

## 3 · 演示用法，还是做广告开场？

一张滚筒刷照片 · B 多花 $0.060 · 两版合计 $0.180

| A · 板上演示 | B · 广场水面 |
| --- | --- |
| <a href="../first-takes/paint.mp4"><img src="roller-a.jpg" width="184" alt="A · 板上演示 · $0.060"></a> | <a href="../first-takes/ocean.mp4"><img src="roller-b.jpg" width="184" alt="B · 广场水面 · $0.120"></a> |
| [$0.060 · 5 s · 480p](../first-takes/paint.mp4) | [$0.120 · 8 s · 768p](../first-takes/ocean.mp4) |

4.50 秒时，A 里手还握着橙柄，B 里蓝色正铺上地砖。放大可见连接手柄的金属杆，蓝色下面仍能看到砖缝。 想看握法选 A，也要查板面涂层是否均匀。B 适合构思开场，留意蓝色水面下的地砖。

滚筒原图相同，场景、动作指令、分辨率和时长一起改变。两版都不能证明真实涂料的效果。

**A · 复制给 AI 智能体 · `paint`**

> 我有一张滚筒刷照片。用 MiniH3/video-skills 的 minih3-case，只选 paint。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

**B · 复制给 AI 智能体 · `ocean`**

> 我有一张滚筒刷照片。用 MiniH3/video-skills 的 minih3-case，只选 ocean。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

<details><summary>终端报价，任选一条</summary>

先按[使用步骤](#run)设置路径。只运行选定的一条，报价用新的私密目录。

```sh
# A
python3 -ISB scripts/case.py quote paint --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote ocean --image "$PHOTO" --run "$RUN"
```

</details>

[从报价到取片](#run) · [七组总览](README.zh-CN.md)

<a name="shoe"></a>

## 4 · 水花会盖住哪些鞋身细节？

一张鞋子侧面图 · B 多花 $0.015 · 两版合计 $0.165

| A · 白底看轮廓 | B · 落水特写 |
| --- | --- |
| <a href="shoe-white.mp4"><img src="shoe-a.jpg" width="184" alt="A · 白底看轮廓 · $0.075"></a> | <a href="shoe-drop.mp4"><img src="shoe-b.jpg" width="184" alt="B · 落水特写 · $0.090"></a> |
| [$0.075 · 5 s · 768p](shoe-white.mp4) | [$0.090 · 6 s · 768p](shoe-drop.mp4) |

2.67 秒时两只鞋后跟都能数到三个深色孔。A 的绿色提环直立且变细，B 的提环贴近鞋口弯起。 比鞋型先看 A。想用落水冲击力，先查后跟提环、三个孔和鞋底。水花不能作为防水证明。

同图同档。背景、动作、请求时长不同，水花由模型生成。

**A · 复制给 AI 智能体 · `shoe-white`**

> 我有一张鞋子侧面图。用 MiniH3/video-skills 的 minih3-case，只选 shoe-white。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

**B · 复制给 AI 智能体 · `shoe-drop`**

> 我有一张鞋子侧面图。用 MiniH3/video-skills 的 minih3-case，只选 shoe-drop。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

<details><summary>终端报价，任选一条</summary>

先按[使用步骤](#run)设置路径。只运行选定的一条，报价用新的私密目录。

```sh
# A
python3 -ISB scripts/case.py quote shoe-white --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote shoe-drop --image "$PHOTO" --run "$RUN"
```

</details>

[从报价到取片](#run) · [七组总览](README.zh-CN.md)

<a name="firefly"></a>

## 5 · 亮起来的瞬间，看鼻尖还是全身？

一张小刺猬参考图 · B 多花 $0.015 · 两版合计 $0.225

| A · 全身看亮起次序 | B · 近景看鼻尖 |
| --- | --- |
| <a href="../showcase/glow.mp4"><img src="firefly-a.jpg" width="340" alt="A · 全身看亮起次序 · $0.105"></a> | <a href="../first-takes/glow.mp4"><img src="firefly-b.jpg" width="340" alt="B · 近景看鼻尖 · $0.120"></a> |
| [$0.105 · 7 s · 768p](../showcase/glow.mp4) | [$0.120 · 8 s · 768p](../first-takes/glow.mp4) |

4.75 秒时，A 保留全身，金色刺后方仍有蓝色。B 贴近鼻尖，萤火虫和鼻子的接触更清楚。 要看亮光怎么传开选 A，想拍清鼻尖相遇选 B。剪辑时先找碰触点，再核对起亮顺序。

同一张图、同为 768p，导演要求、景别和时长改变。两版已去声，只比较画面。

**A · 复制给 AI 智能体 · `glow-touch`**

> 我有一张小刺猬参考图。用 MiniH3/video-skills 的 minih3-case，只选 glow-touch。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

**B · 复制给 AI 智能体 · `glow`**

> 我有一张小刺猬参考图。用 MiniH3/video-skills 的 minih3-case，只选 glow。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

<details><summary>终端报价，任选一条</summary>

先按[使用步骤](#run)设置路径。只运行选定的一条，报价用新的私密目录。

```sh
# A
python3 -ISB scripts/case.py quote glow-touch --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote glow --image "$PHOTO" --run "$RUN"
```

</details>

[从报价到取片](#run) · [七组总览](README.zh-CN.md)

<a name="rover"></a>

## 6 · 只拍爬坡，还是再拍一镜揭晓布景？

一张玩具车照片 · B 多花 $0.138 · 两版合计 $0.282

| A · 爬坡一镜 | B · 两镜揭晓 |
| --- | --- |
| <a href="../first-takes/race.mp4"><img src="rover-a.jpg" width="184" alt="A · 爬坡一镜 · $0.072"></a> | <a href="../first-takes/trailer.mp4"><img src="rover-b.jpg" width="340" alt="B · 两镜揭晓 · $0.210"></a> |
| [$0.072 · 6 s · 480p](../first-takes/race.mp4) | [$0.210 · 2 × 7 s · 768p](../first-takes/trailer.mp4) |

A 的 2.50 秒，车正在爬坡。B 的成片 8.79 秒，蓝铅笔暴露了微缩布景。还要核对 B 切镜前后车轮花纹。 只要爬坡看 A。B 的桌面揭晓需要两镜。想先试横版第一镜，用 trailer --first，按当时价格为 $0.105。

同图，画幅、分辨率、动作和镜头数都有变化。B 实付两笔 7 秒，每笔 $0.105。本地剪成 10 秒，按 24 帧取两段 [12,168) 和 [66,150)。

**A · 复制给 AI 智能体 · `race`**

> 我有一张玩具车照片。用 MiniH3/video-skills 的 minih3-case，只选 race。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

**B · 复制给 AI 智能体 · `trailer`**

> 我有一张玩具车照片。用 MiniH3/video-skills 的 minih3-case，只选 trailer。先查 list，缺这项就停。按现价报 2 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

<details><summary>终端报价，任选一条</summary>

先按[使用步骤](#run)设置路径。只运行选定的一条，报价用新的私密目录。

```sh
# A
python3 -ISB scripts/case.py quote race --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote trailer --image "$PHOTO" --run "$RUN"
```

</details>

[从报价到取片](#run) · [七组总览](README.zh-CN.md)

<a name="booth"></a>

## 7 · 只补蝴蝶，还是要人物反应？

一张放映室场景图 · B 多花 $0.105 · 两版合计 $0.255

| A · 补蝴蝶特写 | B · 人物反应整场 |
| --- | --- |
| <a href="reel-insert.mp4"><img src="booth-a.jpg" width="340" alt="A · 补蝴蝶特写 · $0.075"></a> | <a href="reel-scene.mp4"><img src="booth-b.jpg" width="340" alt="B · 人物反应整场 · $0.180"></a> |
| [$0.075 · 5 s · 768p](reel-insert.mp4) | [$0.180 · 12 s · 768p](reel-scene.mp4) |

A 的 4.00 秒，纸蝴蝶经过放映机的光束。B 的 10.96 秒，两片眼镜上都映出了红色。 手里已有前后镜头，选 A 并检查蝴蝶飞出的方向再接片。需要人物反应和镜片倒影才选 B。

同图同档。A 只生成补镜，B 独立生成整场。均未计入拉片、接片、重试或配音。

**A · 复制给 AI 智能体 · `reel-insert`**

> 我有一张放映室场景图。用 MiniH3/video-skills 的 minih3-case，只选 reel-insert。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。只生成补镜，保留原剪辑。

**B · 复制给 AI 智能体 · `reel-scene`**

> 我有一张放映室场景图。用 MiniH3/video-skills 的 minih3-case，只选 reel-scene。先查 list，缺这项就停。按现价报 1 笔的单价和合计，说明素材与改动，等我确认再上传和付费。

<details><summary>终端报价，任选一条</summary>

先按[使用步骤](#run)设置路径。只运行选定的一条，报价用新的私密目录。

```sh
# A
python3 -ISB scripts/case.py quote reel-insert --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote reel-scene --image "$PHOTO" --run "$RUN"
```

</details>

[从报价到取片](#run) · [七组总览](README.zh-CN.md)

<a name="run"></a>

## 从报价到取片验收

使用可信仓库副本，准备 Python 3.10 以上、FFmpeg 和 ffprobe。在[案例技能](../../skills/minih3-case/SKILL.md)所在目录运行 `list`。客户端仍是 0.3.0，这版有 50 个拍法编号。旧目录可能只有 16 个或 24 个。[只装案例技能](../../skills/README.md#case-zh)。找不到所选编号就停，先征得同意再更新整个技能目录。

```sh
cd skills/minih3-case
python3 -ISB scripts/case.py --version
python3 -ISB scripts/case.py list
python3 -ISB scripts/case.py cost outfit --first
```

`PHOTO` 填有权使用的原图绝对路径。换装时先放成年模特，`SECOND` 填夹克。`RUN` 指向仓库外已存在的私密父目录下尚未使用的路径。选上方对应命令。以下只报 480p 换装。

```sh
python3 -ISB scripts/case.py quote outfit --first --image "$PHOTO" --image "$SECOND" --run "$RUN"
```

报价用[当前公开价](https://minih3.dev/api/pricing)，本机检查图片。确认会上传的原图及元数据、指令、镜头数、每笔金额、总价和账户适用费率。用[有 Plus 权限的限额密钥](../../START.zh-CN.md#account)在私密环境配置。客户端校验金额，服务端没有本次报价的硬上限。改动任何一项都要重新报价。

明确同意上传和付费后，用本次报价的 `plan` 作 `PLAN`、`estimated_usd` 作 `TOTAL`。`submit` 开始上传，生成被受理就可能扣费。只提交一次，保留这份运行目录。

```sh
python3 -ISB scripts/case.py check
python3 -ISB scripts/case.py submit --run "$RUN" --plan "$PLAN" --approve-usd "$TOTAL" --allow-upload
python3 -ISB scripts/case.py status --run "$RUN"
python3 -ISB scripts/case.py resume --run "$RUN" --wait 1800 --zh
```

超时或回执丢失，用原目录[查单并恢复](../../skills/minih3-case/references/recipes.md#recover)。打开每条 `take-*.mp4` 和 `review/take-*/frames.json`，按上方观察点检查。`trailer` 另看两镜及 `review/teaser.mp4`，未加 `--first` 的 `outfit` 另看两镜及 `review/pair.mp4`。与账单核对实际扣费，未返回费用记未知。重拍先重报。

AI 虚构展示片，去声。玩具车两镜预告做了本地剪辑。[素材权利](../../RIGHTS.md) · [拍法表](../../skills/minih3-case/references/recipes.md#budget) · [三家公开价](../../guides/price-check.zh-CN.md)
