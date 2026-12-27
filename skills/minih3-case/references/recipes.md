# Choose the right shot · 按素材选

[Examples](https://github.com/MiniH3/video-skills/blob/main/examples/make.md) · [对比价](https://github.com/MiniH3/video-skills/blob/main/guides/price-check.zh-CN.md) · [开通与升级](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md)

[26 one-shot studies · 26 个单镜编号](#studies) · [同图预算](#budget) · [恢复原单](#recover)

| Case or earlier link | What the user supplies | What comes back |
| --- | --- | --- |
| paint · shop | One product photo | A full view of the action |
| ocean · ad | Brush or roller | A surreal transformation |
| star · drama | Character and prop together | One take with a delayed reveal |
| glow · creator | Character | A reaction with a requested voice. Verify speech before captioning |
| splash · product | Two product photos, A then B | Two independent shoots and a muted side-by-side cut |
| opening | Product photo and original local ad | One new four-second shot. Use the first three seconds in place of the old opening |
| retake | Reference image and local timeline with a confirmed middle interval | One five-second insert and the revised cut |
| room · tripod | Empty room | A static view with furniture appearing |
| outfit · timing | Adult model, then jacket | 480p and 768p takes and a muted comparison |
| trailer | One model or vehicle | Two seven-second originals and a muted ten-second first cut |
| label · lantern | Photo with a label | Close-up with a hold |
| frame · hook-square | Product photo | Square product view |
| pour | Dessert photo | Landscape food close-up |
| detail | Shoe or product with a fastener | Detail to full silhouette |
| race | Miniature car | Vertical action concept |
| dialogue | Scene with two adults, then right-side actor | One two-person scene with requested dialogue |

These are starting directions. Use each user's actual object. For instance, on a coffee cake replace the berry wording. Pass one `--brief` per requested take, in order. Never claim fixed seeds preserve identity. For the same image twice use a one-photo recipe with multiple takes such as trailer.

```sh
python3 -ISB scripts/case.py quote pour --image "$PHOTO" --run "$RUN" --brief 'Keep the coffee cake in <Picture 1>. A ribbon of icing settles on the crust. Keep the plate still and show the full edge.'
python3 -ISB scripts/case.py quote splash --image "$A" --image "$B" --run "$PAIR"
python3 -ISB scripts/case.py quote outfit --image "$MODEL" --image "$JACKET" --first --run "$TEST"
```

For the two shoes, each take sees one image as `<Picture 1>`. For one take with two images, both go to the official temporary upload API, then their URLs go directly to MiniH3 in order. URLs remain in memory. The person and clothing must be authorized. The portrait must be an adult. Each photo must be a single upright JPEG, PNG or WebP, ≤10 MB, each side 256–5760 px and aspect ratio 0.4–2.5. If an edit or metadata removal is needed, create a separate approved input and quote again.

<a name="studies"></a>

## Make one of the filmed examples · 复用一个镜头

Each ID below is one MiniH3 Plus request. Use `list` in the folder the agent actually loaded. Program 0.3.0 can have older catalogs. If an ID is missing, stop and ask before refreshing the folder. Keep old runs with the copy used to create them. Use `cost ID` for current public pricing, then `quote ID` with the user's chosen pictures. Do not use `--first` for these single shots.

以下新拍法都只拍一镜。选中哪一版只报哪一版。用 `list` 核本机目录。换装依次给成人照、夹克图。眼镜依次给成人照、墨镜图。其余每个编号一张图。目录中的色彩、材质和台词需和用户的真实素材对齐。换规格、图或拍法必须重新报价。

| Subject · 场景 | One ID per shot · 每个编号一镜 | Images in one order · 每笔图片数 |
| --- | --- | ---: |
| Apparel · 服装换装 | [`jump-fit`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#jump-fit) | 2 |
| Mini bags · 迷你包 | [`zip-in`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#zip-in) | 1 |
| Luggage · 行李箱 | [`pack-cut`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#pack-cut) | 1 |
| Jewelry · 珠宝首饰 | [`pair-glint`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#pair-glint) | 1 |
| Sunglasses · 太阳镜 | [`frame-fit`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#frame-fit) | 2 |
| Sneakers · 运动鞋 | [`foam-pass`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#foam-pass) | 1 |
| Lipstick · 口红 | [`lip-bloom`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#lip-bloom) | 1 |
| Mascara · 睫毛膏 | [`mascara-sweep`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#mascara-sweep) | 1 |
| Fragrance · 香水 | [`tide-port`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#tide-port) · [`tide-studio`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#tide-studio) | 1 |
| Citrus presses · 手压榨汁器 | [`lever-pour`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#lever-pour) | 1 |
| Dish sponges · 清洁海绵 | [`sauce-wave`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#sauce-wave) | 1 |
| Room makeovers · 家居改造 | [`loft-library`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#loft-library) | 1 |
| Earbuds · 无线耳机 | [`case-click`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#case-click) | 1 |
| Pastry · 烘焙甜点 | [`snap-plate`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#snap-plate) | 1 |
| Iced coffee · 冰咖啡 | [`coffee-cloud`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#coffee-cloud) | 1 |
| Plush toys · 毛绒玩具 | [`pea-spring`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#pea-spring) | 1 |
| Push-pop toys · 按泡玩具 | [`bubble-run`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#bubble-run) | 1 |
| Toy vehicles · 模型车 | [`wheel-reveal`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#wheel-reveal) | 1 |
| Stacking toys · 木制拼搭 | [`stack-bounce`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#stack-bounce) | 1 |
| Art markers · 绘画文具 | [`ink-loop`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#ink-loop) | 1 |
| Kindness · 善意回转 | [`rain-share`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#rain-share) | 1 |
| A gift returned · 礼物反转 | [`paper-flight`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#paper-flight) | 1 |
| Visual comedy · 惊喜喜剧 | [`garden-gift`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#garden-gift) | 1 |
| Recognition · 旧物认人 | [`film-secret`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#film-secret) | 1 |
| Supernatural suspense · 悬疑惊吓 | [`mitten-escape`](https://github.com/MiniH3/video-skills/blob/main/examples/remixes/README.md#mitten-escape) | 1 |

For `frame-fit` and `jump-fit`, image one is an authorized adult and image two is the product. The other examples here each expect one image. For sustained motion keep the action visible. If an approved script or shot list exists, preserve it. For actual source editing, ask for an authorized file and use the separate source workflow.

<a name="budget"></a>

## Same input, two budgets · 同图两种预算

Choose one side. Read `list` from this installation. If a recipe is missing, stop and ask before refreshing the folder. 先查本机拍法。没有对应编号就停，更新目录需用户同意。

| Input · 素材 | A | B |
| --- | --- | --- |
| Adult model + jacket, in that order · 成年模特照、夹克图，按此顺序 | `outfit --first` | `jacket-768` |
| One pastry photo · 一张酥点外观图 | `jam-close` | `pastry-pull` |
| One paint roller photo · 一张滚筒刷照片 | `paint` | `ocean` |
| One side view of a shoe · 一张鞋子侧面图 | `shoe-white` | `shoe-drop` |
| One hedgehog reference · 一张小刺猬参考图 | `glow-touch` | `glow` |
| One toy rover photo · 一张玩具车照片 | `race` | `trailer` |
| One projection booth still · 一张放映室场景图 | `reel-insert` | `reel-scene` |

`outfit` includes both jacket takes. `trailer` is two 7 s requests with a local cut. `trailer --first` buys just the first wide shot. `reel-insert` generates one shot. A source edit needs a separate workflow.

换装两版一起拍才用 `outfit`。`trailer` 为两笔 7 秒，`trailer --first` 只取第一镜。`reel-insert` 只生成补镜，已有影片需要另外接片。酥点夹心是虚构演示，真实商品先核对剖面和用料。

## Use an existing local cut

Use a copy the user owns or is licensed to edit. For an owned source, set `--rights owned`. Otherwise confirm the license and use `--rights licensed-for-edit`. Match the source shape with `--orientation landscape`, `portrait` or `1:1`. Use an upright constant-frame-rate SDR timeline. The script checks compatibility before spending. Keep the original and confirm new boundaries after any conversion.

```sh
python3 -ISB scripts/case.py quote opening --image "$PHOTO" --original "$CUT" --rights owned --run "$AD"
python3 -ISB scripts/case.py quote retake --image "$PHOTO" --original "$CUT" --rights owned --start 156 --end 228 --run "$INSERT"
```

Frame numbers start at zero. The end is exclusive. Bounds 156–228 belong only to the example at 24 fps. For a different film, inspect the actual frames and get the interval approved. The insert uses the end of the new take, the opening uses its start. The script fits the replacement without cropping. Check for padding, different lighting, continuity and changes to words. If the automatic shot list misses a cut, use the [editable breakdown](https://github.com/MiniH3/video-skills/tree/main/skills/video-breakdown) before quoting. Do not infer timing from a split-screen display. A paid server analysis uses a separate [MiniH3 session](https://github.com/MiniH3/video-skills/tree/main/examples/minih3).

<a name="recover"></a>

## Recover without paying again · 原单恢复

- Use `python3 -ISB scripts/case.py status --run "$RUN"` for a lookup. Use `resume --run "$RUN" --wait 1800` to wait and collect. The same commands work after a lost response. The lookup uses the original account and the saved request key. Leave partial files and the exact directory in place. A download can resume if the server supplies a matching range and identity.
- If a paid run stopped halfway, retrieve the accepted part. An absent receipt, an unresolved lookup or a failed job is a reason to check account usage and [support](https://minih3.dev/support). Never create a fresh run just to retry. If a second shot was never submitted, plan that missing shot separately after reconciling the first. A failed job may be refunded. Confirm the record before reporting a net amount.
- If a downloaded file or local edit needs work, retain the originals. Do not re-order the video. A result from a local edit is a suggested cut. Report any bill discrepancy or unreviewed sound. The [full workflow](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md) covers deliberate, separately authorized MiniH3 breakdown and adaptation. When replacing a product in a source video, stop if the target product is missing or `recast_name_left` is returned. Never substitute independent shoots without the user's agreement.

**中文**　同拍法两款鞋是两笔独立生成。人物和衣服同框才需要把两张图按顺序交给同一笔。换开头和补镜的原片只在本机剪，先看用户自己的帧号，再决定替换区间。掉线或少一笔先查原单，保留目录，用同一条取片命令继续。费用缺失记未知，不补报零。不自动重试、不自动换模型。需要重拍、字幕、正式拉片或改编时分别报价。
