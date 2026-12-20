# Which project would you try first? · 同一个需求，先看谁？

[Back to the 287 / 287 个项目](../catalog/README.md) · [Our seven skills / 自研技能](../skills/README.md) · [130 project notes / 完整选型表](selection.csv) · [322 source links / 固定原文](sources.csv) · [Method / 核对方法](#method)

**Have only a product photo?** Start with [08](#task-08). **Matching an existing demonstration?** Use [09](#task-09). **Need only the first cut?** Look at [02](#task-02) before buying a new render.

**一张图先看 [08](#task-08)，有参考片要换品看 [09](#task-09)，只找剪点看 [02](#task-02)。** 每条都给一项值得试的事和一个检查点。项目名直达本次读过的版本。长期维护、许可和服务费用请按原仓库核实。

| 01–08 | 09–16 | 17–24 |
| --- | --- | --- |
| [01 replace the middle shot · 补中间一镜](#task-01) | [09 replace a product · 参考片换品](#task-09) | [17 try two ad openings · 两版手游广告开头](#task-17) |
| [02 correct cut points · 拉片、校正剪点](#task-02) | [10 extract selling points · 开箱拆成卖点段](#task-10) | [18 share a match highlight · 对局高光](#task-18) |
| [03 change only the opening · 只换开头](#task-03) | [11 show the product in a scene · 商品融进剧情](#task-11) | [19 cut two topic clips · 双人访谈按话题剪两段](#task-19) |
| [04 cover a gap · 口播空档补画面](#task-04) | [12 open with a reaction · 加无对白反应镜头](#task-12) | [20 make an editable animation · 授权动效转可编辑工程](#task-20) |
| [05 adapt a passage · 原文改成一场戏](#task-05) | [13 update a tutorial · 换过时录屏](#task-13) | [21 animate an explanation · 知识点做动画解释](#task-21) |
| [06 plan each shot · 剧本或多格图拆单镜](#task-06) | [14 loop a feature demo · 新功能循环演示](#task-14) | [22 prepare a narrated short · 配音讲解短片](#task-22) |
| [07 restage an action · 复刻动作节奏](#task-07) | [15 edit a store preview · 剪应用商店预览](#task-15) | [23 replace one spoken line · 改一句配音](#task-23) |
| [08 make a product shot · 单图做商品展示](#task-08) | [16 cut a trailer · 剪商店预告](#task-16) | [24 show one room · 用实拍图做单间带看](#task-24) |

<a name="task-01"></a>

## 01 · Replace the middle shot · 补中间一镜

[Start the task / 亲手做](../catalog/tasks.md#task-01) · [Worked example / 照着做](../workflows/01-retake.md) · [CSV](../workflows/sheets/01.csv) · 4 of 16 · `python3 -ISB research/choose.py --task 01 --all`

- **[shijue-aid/aid-studio](https://github.com/shijue-aid/aid-studio/blob/bef45393832415fb994b887d79a90800c315d7e9/README.md#L74-L78)** · Project guide / 项目说明<br>
  Before scaling a drama workflow, confirm a single shot and its references. Use spatial rehearsal for ambiguous blocking.<br>
  整剧展开前先确认一镜和对应参考。站位有歧义时再做空间预演。
- **[suihe1/short-drama-production](https://github.com/suihe1/short-drama-production/blob/dbd3310d92a68da532b432497a5b964d0383594f/examples/offline/storyboard.json#L5-L8)** · Example review / 查看样例<br>
  Convert panel durations to frames. Keep the board, script version and review comments together.<br>
  把每格分镜时长换成帧数，画稿、剧本版本和意见放在一起。
- **[xixihhhh/ai-short-drama-skill](https://github.com/xixihhhh/ai-short-drama-skill/blob/9fb1c7c54aed3a2c4b681fe91b921e00140e6966/skills/dramake/assets/templates/block-manifest.csv#L1-L1)** · Interface guide / 接口说明<br>
  Map production blocks to the shots inside them. Before a retake, find every later segment that uses its ending.<br>
  核对每个制作块包含哪些镜头。补拍前查哪些后段依赖这段结尾。
- **[zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills/blob/9b25bffe7b40afc7b6f166fc6732cb63b7785ee1/skills/short-drama-produce/references/adapter-contract.md#L2-L5)** · Source review / 源码阅读 · [Later revision / 另有新提交](https://github.com/zenstory-ai/drama-skills/tree/624e9ec85be0450262d1610b43f6cf7ab4ed9337)<br>
  Track voice, music, image and video references separately. Resume from an existing task and verify the retrieved file.<br>
  语音、配乐、图片和视频分别绑定参考。恢复时先查原任务再核文件。

<a name="task-02"></a>

## 02 · Correct cut points · 拉片、校正剪点

[Start the task / 亲手做](../catalog/tasks.md#task-02) · [Worked example / 照着做](../workflows/02-breakdown.md) · [CSV](../workflows/sheets/02.csv) · 6 of 26 · `python3 -ISB research/choose.py --task 02 --all`

- **[AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO/blob/fc952d1749909d79824249453f9e65fa505562af/README.md#L43-L47)** · Local tool check / 本机局部实测 · [Later revision / 另有新提交](https://github.com/AcademySoftwareFoundation/OpenTimelineIO/tree/8d601ce3c8591942306ffb65d46acddec9c6fb7b)<br>
  Exchange a straight cut with an editor. Relink one placeholder and check the edit frame before sending the whole reel.<br>
  交换硬切时间线。先重连一段占位媒体，确认剪点再交整条。
- **[Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect/blob/30337dd07c3ae399def2d685e3bff3c5c26518b8/README.md#L62-L66)** · Local tool check / 本机局部实测<br>
  Ask two scene detectors for a second opinion on a flash or fast pan. Inspect both sides of the disputed frame.<br>
  闪光、快摇疑似误切时比较两种探测结果，再看分歧帧的两侧。
- **[eternityspring/reelbench-skills](https://github.com/eternityspring/reelbench-skills/blob/8d8444894524c9beedbf8815dab517afb3ce3cbe/skills/video-shots/references/schema.md#L37-L41)** · Example review / 查看样例<br>
  Import the rhythm of a shot table. Round absolute boundaries once and verify that the first and last cuts survive.<br>
  只借镜表节奏。用绝对边界一次取整，核对第一刀与最后一刀。
- **[FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg/blob/bad670d48a27740339d0321b1655544dd6750806/LICENSE.md#L119-L125)** · Local tool check / 本机局部实测 · [Later revision / 另有新提交](https://github.com/FFmpeg/FFmpeg/tree/0fdbea2f6333392a917d3e8b54635cfdc1174a00)<br>
  Read the actual time base, extract neighbors and compare decoded frames. Verify your local encoders before planning an export.<br>
  查时基、抽邻帧、比对解码画面。导出前先确认本机编码器。
- **[JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video/blob/f3069512874086cb3f98d94c87a9e64300a61396/docs/en/videomd.md#L13-L17)** · Source review / 源码阅读 · [Later revision / 另有新提交](https://github.com/JuneYaooo/rea-video/tree/951275620a906f2aa16bd071af1c50aecc89be0d)<br>
  Separate observation from interpretation in a shot timeline. Check what survives a VIDEO.md round trip.<br>
  镜表里分开事实和推断，核对 VIDEO.md 来回导出后保留了什么。
- **[ReaVideoLab/videomd](https://github.com/ReaVideoLab/videomd/blob/083722191572ec00710c6eb69a9351809ed443ce/docs/integrate.md#L115-L116)** · Local tool check / 本机局部实测<br>
  Pass a corrected timeline as VIDEO.md. Read it back with the intended reader and retain the exact source frame table.<br>
  用 VIDEO.md 交已改时间表。用接收端工具回读，并保留精确帧表。

<a name="task-03"></a>

## 03 · Change only the opening · 只换开头

[Start the task / 亲手做](../catalog/tasks.md#task-03) · [Worked example / 照着做](../workflows/03-ad-opening.md) · [CSV](../workflows/sheets/03.csv) · 3 of 13 · `python3 -ISB research/choose.py --task 03 --all`

- **[google-marketing-solutions/vigenair](https://github.com/google-marketing-solutions/vigenair/blob/23544257ba99ccf9df0df2a3aa782d02fa7ca4f6/README.md#L41-L45)** · Project guide / 项目说明<br>
  Review each ad variation independently. Check whether the shared body moved when a new opening was added.<br>
  逐版审广告。加新开头后检查共同正文有没有移位。
- **[novoads/agent-skills](https://github.com/novoads/agent-skills/blob/585dd14e622019b931833efb9c63650d9c2ee3ce/README.md#L88-L92)** · Project guide / 项目说明<br>
  Review an ad concept, spoken line and cost separately. Keep campaign activation outside the creative approval.<br>
  广告创意、实际念白和费用各自确认。素材审批不包含启动投放。
- **[vishnuhimself/UGCVidGen](https://github.com/vishnuhimself/UGCVidGen/blob/fae95bf7f884e087a9f28bb72cccfab1f2ad091c/README.md#L83-L87)** · Project guide / 项目说明<br>
  Combine openings, text, music and end cards. Check automatic cropping and keep a list of previously used openings.<br>
  组合开头、文案、音乐和尾卡。核自动裁切，留已用开头清单。

<a name="task-04"></a>

## 04 · Cover a gap · 口播空档补画面

[Start the task / 亲手做](../catalog/tasks.md#task-04) · [Worked example / 照着做](../workflows/04-voice-gap.md) · [CSV](../workflows/sheets/04.csv) · 3 of 4 · `python3 -ISB research/choose.py --task 04 --all`

- **[Alisa0808/vox-director](https://github.com/Alisa0808/vox-director/blob/6a85a7c341610442a6a5b1885e6e0217ab82a11f/README.md#L48-L52)** · Project guide / 项目说明<br>
  Map a narrated collage to story beats first. Mark which stills you own and which shots remain missing.<br>
  拼贴解说先定叙事节拍，标出已有静帧和仍缺的画面。
- **[guangjun5952/minimax-h3-broll-generator](https://github.com/guangjun5952/minimax-h3-broll-generator/blob/0fec74d2a31e381e8cf24c250adfbe47f631f0b1/README.md#L26-L30)** · Source review / 源码阅读<br>
  Place a cutaway on a narration timeline. Count the last frame and inspect any loop or dissolve at the join.<br>
  把补画面放回口播时间线，核对末帧，再看接点是否循环或叠化。
- **[HeyChengC/wallstreet-explainer](https://github.com/HeyChengC/wallstreet-explainer/blob/fa9e31243b6effe0f8c9bf4a784ae9a3661f07f7/README.md#L5-L9)** · Check the terms / 核对条款<br>
  Pair narration with charts and footage. Trace each chart to a dated source and clear each clip separately.<br>
  旁白配报道、图表和实拍。各张图表注明来源日期，画面分别核权。

<a name="task-05"></a>

## 05 · Adapt a passage · 原文改成一场戏

[Start the task / 亲手做](../catalog/tasks.md#task-05) · [Worked example / 照着做](../workflows/05-adapt.md) · [CSV](../workflows/sheets/05.csv) · 4 of 22 · `python3 -ISB research/choose.py --task 05 --all`

- **[eternityspring/shuohao-skills](https://github.com/eternityspring/shuohao-skills/blob/d40251d278d60b0e88c812685fb005e835334125/skills/novel-script/examples/%E6%B8%A1%E5%8F%A3-script.json#L175-L177)** · Example review / 查看样例<br>
  Build a cast list from a screenplay. Keep offscreen voices separate and flag any speaking role missing from the scene.<br>
  剧本建角色表时分开画外音，把台词中未登记的说话人挑出来。
- **[lixiaoxiao9888-create/manju-laoli-skill](https://github.com/lixiaoxiao9888-create/manju-laoli-skill/blob/d8a14da81277e163c2879b9f8d68d1680f01f4c8/README.md#L50-L54)** · Project guide / 项目说明<br>
  Distinguish placeholders from available assets. If a reaction or breath cannot fit, revise the affected beat upstream.<br>
  把占位和已有素材分开。反应或换气塞不下时回到相应节拍改。
- **[neopen/story-shot-agent](https://github.com/neopen/story-shot-agent/blob/abb21522dde4335d1cd0f8e2990b46b9a9445fbd/examples/data/results/shot_segmenter_result.json#L14-L15)** · Example review / 查看样例<br>
  Compare the script duration with the sum of shot times. Resolve a mismatch before converting to an edit clock.<br>
  先比较剧本时长与逐镜合计，解决冲突再换到剪辑时基。
- **[suihe1/short-drama-production](https://github.com/suihe1/short-drama-production/blob/dbd3310d92a68da532b432497a5b964d0383594f/examples/offline/storyboard.json#L5-L8)** · Example review / 查看样例<br>
  Convert panel durations to frames. Keep the board, script version and review comments together.<br>
  把每格分镜时长换成帧数，画稿、剧本版本和意见放在一起。

<a name="task-06"></a>

## 06 · Plan each shot · 剧本或多格图拆单镜

[Start the task / 亲手做](../catalog/tasks.md#task-06) · [Worked example / 照着做](../workflows/06-storyboard.md) · [CSV](../workflows/sheets/06.csv) · 4 of 42 · `python3 -ISB research/choose.py --task 06 --all`

- **[eternityspring/shuohao-skills](https://github.com/eternityspring/shuohao-skills/blob/d40251d278d60b0e88c812685fb005e835334125/skills/novel-script/examples/%E6%B8%A1%E5%8F%A3-script.json#L175-L177)** · Example review / 查看样例<br>
  Build a cast list from a screenplay. Keep offscreen voices separate and flag any speaking role missing from the scene.<br>
  剧本建角色表时分开画外音，把台词中未登记的说话人挑出来。
- **[suihe1/short-drama-production](https://github.com/suihe1/short-drama-production/blob/dbd3310d92a68da532b432497a5b964d0383594f/examples/offline/storyboard.json#L5-L8)** · Example review / 查看样例<br>
  Convert panel durations to frames. Keep the board, script version and review comments together.<br>
  把每格分镜时长换成帧数，画稿、剧本版本和意见放在一起。
- **[zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills/blob/9b25bffe7b40afc7b6f166fc6732cb63b7785ee1/skills/short-drama-produce/references/adapter-contract.md#L2-L5)** · Source review / 源码阅读 · [Later revision / 另有新提交](https://github.com/zenstory-ai/drama-skills/tree/624e9ec85be0450262d1610b43f6cf7ab4ed9337)<br>
  Track voice, music, image and video references separately. Resume from an existing task and verify the retrieved file.<br>
  语音、配乐、图片和视频分别绑定参考。恢复时先查原任务再核文件。
- **[zyz254009-crypto/script-to-shootable-storyboard](https://github.com/zyz254009-crypto/script-to-shootable-storyboard/blob/e1ee698cf5cc94b035560937540134fb7bdb0a07/scripts/test-fixtures/valid-project.json#L416-L420)** · Example review / 查看样例<br>
  Keep shooting handles separate from edit length. Confirm which frames actually belong on the timeline.<br>
  拍摄余量与剪辑时长分开，写清最后入片的是哪几帧。

<a name="task-07"></a>

## 07 · Restage an action · 复刻动作节奏

[Start the task / 亲手做](../catalog/tasks.md#task-07) · [Worked example / 照着做](../workflows/07-restage.md) · [CSV](../workflows/sheets/07.csv) · 4 of 42 · `python3 -ISB research/choose.py --task 07 --all`

- **[eternityspring/reelbench-skills](https://github.com/eternityspring/reelbench-skills/blob/8d8444894524c9beedbf8815dab517afb3ce3cbe/skills/video-shots/references/schema.md#L37-L41)** · Example review / 查看样例<br>
  Import the rhythm of a shot table. Round absolute boundaries once and verify that the first and last cuts survive.<br>
  只借镜表节奏。用绝对边界一次取整，核对第一刀与最后一刀。
- **[FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg/blob/bad670d48a27740339d0321b1655544dd6750806/LICENSE.md#L119-L125)** · Local tool check / 本机局部实测 · [Later revision / 另有新提交](https://github.com/FFmpeg/FFmpeg/tree/0fdbea2f6333392a917d3e8b54635cfdc1174a00)<br>
  Read the actual time base, extract neighbors and compare decoded frames. Verify your local encoders before planning an export.<br>
  查时基、抽邻帧、比对解码画面。导出前先确认本机编码器。
- **[huling1215/video-shot-remake-wb](https://github.com/huling1215/video-shot-remake-wb/blob/c6d4151c7b2b1123ede8e47bfcf4ef650193ff15/README.md#L16-L20)** · Project guide / 项目说明<br>
  Approve a remake stage by stage. Store the quote decision and job lookup separately so a timeout can be recovered.<br>
  逐阶段审复刻。分开保留报价决定和任务查询信息，掉线后能继续查。
- **[JuneYaooo/capsule-cinema](https://github.com/JuneYaooo/capsule-cinema/blob/a828355027c44af5a36c127e811ba259309db278/lib/src/video_package.py#L14-L18)** · Source review / 源码阅读<br>
  Read a timeline into a production plan. Approve one board and one representative shot before expanding the run.<br>
  把时间表读成制作计划，先验一张分镜和一个代表镜头再扩量。

<a name="task-08"></a>

## 08 · Make a product shot · 单图做商品展示

[Start the task / 亲手做](../catalog/tasks.md#task-08) · [Worked example / 照着做](../workflows/08-product-photo.md) · [CSV](../workflows/sheets/08.csv) · 3 of 14 · `python3 -ISB research/choose.py --task 08 --all`

- **[dlazy-ai/ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills/blob/1425a534f0fba7a880de9fc2e27ea9a233f16467/README.md#L613-L617)** · Project guide / 项目说明<br>
  Choose between animating a still, scripting a sales claim and making a presenter demo. Each needs different evidence.<br>
  先分主图动效、卖点广告和口播演示，三种交付需要不同证据。
- **[FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg/blob/bad670d48a27740339d0321b1655544dd6750806/LICENSE.md#L119-L125)** · Local tool check / 本机局部实测 · [Later revision / 另有新提交](https://github.com/FFmpeg/FFmpeg/tree/0fdbea2f6333392a917d3e8b54635cfdc1174a00)<br>
  Read the actual time base, extract neighbors and compare decoded frames. Verify your local encoders before planning an export.<br>
  查时基、抽邻帧、比对解码画面。导出前先确认本机编码器。
- **[xixihhhh/clipforge](https://github.com/xixihhhh/clipforge/blob/5f4634c25bc097bc01661362fd6e22582a79efa5/skills/clipforge-video/SKILL.md#L3-L7)** · Source review / 源码阅读<br>
  Review a batch on a phone using contact sheets. Compare the selected variant with the final file before calling the work done.<br>
  用手机看一批变体的抽帧表。选定版本后对照交付文件再收片。

<a name="task-09"></a>

## 09 · Replace a product · 参考片换品

[Start the task / 亲手做](../catalog/tasks.md#task-09) · [Worked example / 照着做](../workflows/09-swap.md) · [CSV](../workflows/sheets/09.csv) · 3 of 14 · `python3 -ISB research/choose.py --task 09 --all`

- **[dlazy-ai/ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills/blob/1425a534f0fba7a880de9fc2e27ea9a233f16467/README.md#L613-L617)** · Project guide / 项目说明<br>
  Choose between animating a still, scripting a sales claim and making a presenter demo. Each needs different evidence.<br>
  先分主图动效、卖点广告和口播演示，三种交付需要不同证据。
- **[liangdabiao/video-clone-lite](https://github.com/liangdabiao/video-clone-lite/blob/925a61f0adfe3454a30f54a61af31b7cadd32279/README.md#L52-L56)** · Project guide / 项目说明<br>
  Use a reference and your own product photo to map action and speech. Replay the new spoken line against the mouth movement.<br>
  参考片配自家商品图，重排动作和话术，再把口型与新台词对着听。
- **[wangcanyu/daihuo-fanpai](https://github.com/wangcanyu/daihuo-fanpai/blob/3de5fbcbab6092e2f23b24056767235b95d0a55b/README.md#L30-L34)** · Project guide / 项目说明<br>
  Pick a fresh demo, a category change or a new opening. For an opening-only job, check that speech gaps remain intact.<br>
  区分无参考直做、跨类目换品和只换开头。换头时检查原口播间隙。

<a name="task-10"></a>

## 10 · Extract selling points · 开箱拆成卖点段

[Start the task / 亲手做](../catalog/tasks.md#task-10) · [Worked example / 照着做](../workflows/10-unboxing.md) · [CSV](../workflows/sheets/10.csv) · 2 of 5 · `python3 -ISB research/choose.py --task 10 --all`

- **[google-marketing-solutions/vigenair](https://github.com/google-marketing-solutions/vigenair/blob/23544257ba99ccf9df0df2a3aa782d02fa7ca4f6/README.md#L41-L45)** · Project guide / 项目说明<br>
  Review each ad variation independently. Check whether the shared body moved when a new opening was added.<br>
  逐版审广告。加新开头后检查共同正文有没有移位。
- **[vishnuhimself/UGCVidGen](https://github.com/vishnuhimself/UGCVidGen/blob/fae95bf7f884e087a9f28bb72cccfab1f2ad091c/README.md#L83-L87)** · Project guide / 项目说明<br>
  Combine openings, text, music and end cards. Check automatic cropping and keep a list of previously used openings.<br>
  组合开头、文案、音乐和尾卡。核自动裁切，留已用开头清单。

<a name="task-11"></a>

## 11 · Show the product in a scene · 商品融进剧情

[Start the task / 亲手做](../catalog/tasks.md#task-11) · [Worked example / 照着做](../workflows/11-product-scene.md) · [CSV](../workflows/sheets/11.csv) · 3 of 9 · `python3 -ISB research/choose.py --task 11 --all`

- **[ghostfeed-ai/skills](https://github.com/ghostfeed-ai/skills/blob/0311737886aacb8b6ded9f3667739cec5a2742a3/README.md#L50-L54)** · Project guide / 项目说明<br>
  Choose a reusable presenter or a one-off product ad. Check exactly which identity and voice permissions carry over.<br>
  区分可复用的广告角色和单次商品片。逐项核对肖像与声音权限。
- **[tttg2010/tj-short](https://github.com/tttg2010/tj-short/blob/1cfa9a346161510326abfb5da6c89e315e4d3761/README.md#L14-L18)** · Project guide / 项目说明<br>
  Connect each product claim to a source and each line to an action. Flag demonstrations that need to be filmed.<br>
  卖点对应证据，台词对应动作。需要实拍的演示先标出来。
- **[wangcanyu/daihuo-fanpai](https://github.com/wangcanyu/daihuo-fanpai/blob/3de5fbcbab6092e2f23b24056767235b95d0a55b/README.md#L30-L34)** · Project guide / 项目说明<br>
  Pick a fresh demo, a category change or a new opening. For an opening-only job, check that speech gaps remain intact.<br>
  区分无参考直做、跨类目换品和只换开头。换头时检查原口播间隙。

<a name="task-12"></a>

## 12 · Open with a reaction · 加无对白反应镜头

[Start the task / 亲手做](../catalog/tasks.md#task-12) · [Worked example / 照着做](../workflows/12-silent-reaction.md) · [CSV](../workflows/sheets/12.csv) · 3 of 4 · `python3 -ISB research/choose.py --task 12 --all`

- **[jasonlee-breadcrumb/silent-ugc](https://github.com/jasonlee-breadcrumb/silent-ugc/blob/b9278da905dad5eea3930e99e6f710fe884779bd/README.md#L8-L12)** · Project guide / 项目说明<br>
  Put a silent reaction before a screen recording. Verify that the first real click remains visible after the cut.<br>
  无对白反应接录屏。切过去后确认第一次真实点击完整可见。
- **[novoads/agent-skills](https://github.com/novoads/agent-skills/blob/585dd14e622019b931833efb9c63650d9c2ee3ce/README.md#L88-L92)** · Project guide / 项目说明<br>
  Review an ad concept, spoken line and cost separately. Keep campaign activation outside the creative approval.<br>
  广告创意、实际念白和费用各自确认。素材审批不包含启动投放。
- **[Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft/blob/94b137823f3ecc727b72b15bab47877f99f4d2b2/README.md#L33-L37)** · Project guide / 项目说明<br>
  Build a launch cut from real screens and motion cards. Check each advertised feature against the recorded interaction.<br>
  真实页面配动效镜头卡做发布片。逐项对照原始录制确认功能。

<a name="task-13"></a>

## 13 · Update a tutorial · 换过时录屏

[Start the task / 亲手做](../catalog/tasks.md#task-13) · [Worked example / 照着做](../workflows/13-update-screen.md) · [CSV](../workflows/sheets/13.csv) · 3 of 5 · `python3 -ISB research/choose.py --task 13 --all`

- **[getopenscreen/openscreen](https://github.com/getopenscreen/openscreen/blob/211cfab73c777d37fb39f1400e1170b10bd1cb71/README.md#L32-L36)** · Project guide / 项目说明<br>
  Update one section of a screen recording. Compare cursor smoothing with the original click and resulting state.<br>
  换一段录屏。把平滑光标与原始点击及实际结果对着看。
- **[Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft/blob/94b137823f3ecc727b72b15bab47877f99f4d2b2/README.md#L33-L37)** · Project guide / 项目说明<br>
  Build a launch cut from real screens and motion cards. Check each advertised feature against the recorded interaction.<br>
  真实页面配动效镜头卡做发布片。逐项对照原始录制确认功能。
- **[webadderallorg/Recordly](https://github.com/webadderallorg/Recordly/blob/10738026a5ef38abe5ca973033e2cf39064068cb/README.md#L27-L31)** · Project guide / 项目说明 · [Later revision / 另有新提交](https://github.com/webadderallorg/Recordly/tree/8082cdc0d370784a33a24cd31e4bbe16a2e81635)<br>
  After a desktop recording, edit the zoom timeline. Verify that the important control stays in frame at each click.<br>
  桌面录制后调整推拉时间线，每次点击都核控件是否仍在画面内。

<a name="task-14"></a>

## 14 · Loop a feature demo · 新功能循环演示

[Start the task / 亲手做](../catalog/tasks.md#task-14) · [Worked example / 照着做](../workflows/14-feature-loop.md) · [CSV](../workflows/sheets/14.csv) · 3 of 13 · `python3 -ISB research/choose.py --task 14 --all`

- **[alchaincyf/huashu-motion](https://github.com/alchaincyf/huashu-motion/blob/eae3d7ff7195b03eba2c386e9c5f163696abc28e/README.md#L14-L18)** · Project guide / 项目说明<br>
  Mark a revision directly on a frame. Check the same frame after rendering with the new animation timing.<br>
  在具体帧上标动效修改意见。改完时序重新渲染，再看同一帧。
- **[latent-spaces/brag](https://github.com/latent-spaces/brag/blob/9768adf0ed262f6459ef9e824b56534385733a5f/README.md#L8-L12)** · Project guide / 项目说明<br>
  Build a looping release demo from a software project. Check the actual published-size loop for a visible reset.<br>
  从软件工程做循环发布演示，按实际展示尺寸检查是否看得出复位。
- **[Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft/blob/94b137823f3ecc727b72b15bab47877f99f4d2b2/README.md#L33-L37)** · Project guide / 项目说明<br>
  Build a launch cut from real screens and motion cards. Check each advertised feature against the recorded interaction.<br>
  真实页面配动效镜头卡做发布片。逐项对照原始录制确认功能。

<a name="task-15"></a>

## 15 · Edit a store preview · 剪应用商店预览

[Start the task / 亲手做](../catalog/tasks.md#task-15) · [Worked example / 照着做](../workflows/15-store-preview.md) · [CSV](../workflows/sheets/15.csv) · 3 of 3 · `python3 -ISB research/choose.py --task 15 --all`

- **[imshaikot/app-preview-craft-skill](https://github.com/imshaikot/app-preview-craft-skill/blob/f793a8427c69d81803cdcbf79dea14db8b208ebe/README.md#L8-L12)** · Check the terms / 核对条款<br>
  Prepare store and social cuts separately. Check device artwork credits and the raw recording behind each screen.<br>
  商店和社交素材分开交付。核设备外框署名和屏幕里的原始录制。
- **[trunghaiy/appshot](https://github.com/trunghaiy/appshot/blob/4c3853ff81383604485d7d6e5702d7da586e4d4f/README.md#L35-L39)** · Project guide / 项目说明<br>
  Choose a store preview or a website demo before building mockups. Keep an untouched capture for every recorded action.<br>
  先分商店预览和网页演示，再做样机。每个操作留一份未改录屏。
- **[Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft/blob/94b137823f3ecc727b72b15bab47877f99f4d2b2/README.md#L33-L37)** · Project guide / 项目说明<br>
  Build a launch cut from real screens and motion cards. Check each advertised feature against the recorded interaction.<br>
  真实页面配动效镜头卡做发布片。逐项对照原始录制确认功能。

<a name="task-16"></a>

## 16 · Cut a trailer · 剪商店预告

[Start the task / 亲手做](../catalog/tasks.md#task-16) · [Worked example / 照着做](../workflows/16-game-trailer.md) · [CSV](../workflows/sheets/16.csv) · 3 of 5 · `python3 -ISB research/choose.py --task 16 --all`

- **[BigOtis/game-trailer-studio](https://github.com/BigOtis/game-trailer-studio/blob/b4d69ec2c37a08e7ee25022ea431d069f4c2fb8a/README.md#L5-L9)** · Project guide / 项目说明<br>
  Build a game trailer from recorded ranges. When a build changes, identify every clip that depends on the affected capture.<br>
  用实机片段范围剪预告。游戏改版后按来源找出需要重录的镜头。
- **[IFAKA/trailer-kit](https://github.com/IFAKA/trailer-kit/blob/ca529e136f82a477a08ef623afa7243d38060d62/README.md#L19-L23)** · Project guide / 项目说明<br>
  For a browser game, capture frames, events and audio against the same clock. Check a visible hit against its sound.<br>
  网页游戏用同一时钟采画面、事件和声音。挑一次击中核声画。
- **[opengamehq/trailer-make](https://github.com/opengamehq/trailer-make/blob/00d5920bdaf0f578d5b654999d9b97af8045db23/README.md#L2-L6)** · Project guide / 项目说明<br>
  Capture game frames before a speed ramp. Keep one normal-speed version to verify what the player actually saw.<br>
  游戏变速前先留逐帧采集和一版正常速度，核对玩家真正看到的画面。

<a name="task-17"></a>

## 17 · Try two ad openings · 两版手游广告开头

[Start the task / 亲手做](../catalog/tasks.md#task-17) · [Worked example / 照着做](../workflows/17-game-openings.md) · [CSV](../workflows/sheets/17.csv) · 3 of 9 · `python3 -ISB research/choose.py --task 17 --all`

- **[scenario-labs/skills](https://github.com/scenario-labs/skills/blob/ba5474f9524b504f77834029e88bc6eac863325d/README.md#L198-L202)** · Project guide / 项目说明<br>
  For an existing game ad, isolate the opening and end card. Label concept footage separately from actual play.<br>
  已有游戏广告可以拆换开头和尾卡。概念演绎和实机片段分开标。
- **[tanglifu30-blip/ua-script-mcp](https://github.com/tanglifu30-blip/ua-script-mcp/blob/85c67d44debcb1f5dad62ea2f74f9daa3079c107/README.md#L6-L10)** · Project guide / 项目说明<br>
  Choose an acquisition script by game genre. Review where feedback and campaign data go before sharing them.<br>
  按游戏品类选择获客脚本。提交反馈或投放数据前先查去向。
- **[themaden/AdGenesis-AI](https://github.com/themaden/AdGenesis-AI/blob/58fdea8b8fab9440564b0011d81e277d0efe9fd5/README.md#L32-L36)** · Project guide / 项目说明<br>
  Separate a game ad into copy, visuals and evaluation. Treat sample data as illustrative until independently verified.<br>
  把手游广告拆成文案、画面和评估。示例数据未经核实只作说明。

<a name="task-18"></a>

## 18 · Share a match highlight · 对局高光

[Start the task / 亲手做](../catalog/tasks.md#task-18) · [Worked example / 照着做](../workflows/18-highlight.md) · [CSV](../workflows/sheets/18.csv) · 3 of 4 · `python3 -ISB research/choose.py --task 18 --all`

- **[AnIntellectualBeing/GTA-Auto-Clipper](https://github.com/AnIntellectualBeing/GTA-Auto-Clipper/blob/543ea837c43279a2ff57d4ca431383047e9cdbb5/README.md#L9-L13)** · Project guide / 项目说明<br>
  Find highlight candidates from stream reactions. Include enough play before the spike to show what caused it.<br>
  按直播反应找高光候选，往前留出足以解释起因的实机画面。
- **[irritablecherry/dota2-clip-assistant](https://github.com/irritablecherry/dota2-clip-assistant/blob/2f4b6740c873ce543e58012ba2091e044ac0b27c/README.md#L22-L26)** · Project guide / 项目说明<br>
  Place game highlights using match time and score changes. Exclude pauses and repeated replays before cutting.<br>
  按比赛时间和比分变化找高光。剪之前先排掉暂停和重复回放。
- **[Segergren/Segra](https://github.com/Segergren/Segra/blob/ab99d533fda09fe8e84bd551f6f4d04a46801b41/README.md#L25-L29)** · Project guide / 项目说明<br>
  Mark game events during capture. Preserve isolated audio tracks so commentary can be removed without losing gameplay sound.<br>
  录制时标比赛事件。保留独立音轨，去解说时还能留游戏声。

<a name="task-19"></a>

## 19 · Cut two topic clips · 双人访谈按话题剪两段

[Start the task / 亲手做](../catalog/tasks.md#task-19) · [Worked example / 照着做](../workflows/19-interview.md) · [CSV](../workflows/sheets/19.csv) · 3 of 4 · `python3 -ISB research/choose.py --task 19 --all`

- **[haziqahmedqasmi/PeakCut](https://github.com/haziqahmedqasmi/PeakCut/blob/e1813d8f3bacd238dabcbabd6851e52ec6ed4c59/README.md#L28-L32)** · Project guide / 项目说明<br>
  Review a highlight against both picture and transcript. Allow a batch to yield no usable excerpt.<br>
  同时看画面和逐字稿挑高光，允许整批都没有可用段落。
- **[mutonby/openshorts](https://github.com/mutonby/openshorts/blob/3abc54c62d41eb1bcd8738a7b8fe6019c5ce8830/README.md#L24-L28)** · Project guide / 项目说明<br>
  Stack a two-person interview. Check speaker identity and center captions whenever the crop changes.<br>
  双人访谈上下排布，每次裁切都核说话人和中间字幕。
- **[zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip/blob/0db603aae7323eee6313d86c9097c41485e559ea/README.md#L44-L48)** · Project guide / 项目说明 · [Later revision / 另有新提交](https://github.com/zhouxiaoka/autoclip/tree/195fe45613eb4f6de06921ba51cbb48ebbd00775)<br>
  Follow speakers while cutting an interview. Check the first framed response after every change of speaker.<br>
  访谈里跟踪说话人。切换后先看新说话人的第一句有没有被裁掉。

<a name="task-20"></a>

## 20 · Make an editable animation · 授权动效转可编辑工程

[Start the task / 亲手做](../catalog/tasks.md#task-20) · [Worked example / 照着做](../workflows/20-editable-motion.md) · [CSV](../workflows/sheets/20.csv) · 3 of 9 · `python3 -ISB research/choose.py --task 20 --all`

- **[blixvip/MotionClone](https://github.com/blixvip/MotionClone/blob/b7a83a3ded8d1d1c0cb8264f3e7218f2bbe01b6b/README.md#L65-L69)** · Source review / 源码阅读 · [Later revision / 另有新提交](https://github.com/blixvip/MotionClone/tree/5f26258a5eb53cfd6426500dc5ba9468c6622f78)<br>
  For an editable motion rebuild, change one line of text in the project. Reordering source clips tests a different capability.<br>
  要可改动效工程，先试改一行文字。单独测试原片能否重排。
- **[edenfunf/reelmimic](https://github.com/edenfunf/reelmimic/blob/0c3bfa108fbd1eb096756d7e863c85240aec08fa/README.md#L75-L79)** · Source review / 源码阅读<br>
  Approve a board and a style frame before rendering 2D motion. Save the same frame before and after each correction.<br>
  二维动效先审分镜和风格帧，每次修改都保存同一帧的前后对照。
- **[nexu-io/openmotion](https://github.com/nexu-io/openmotion/blob/8f550c3a371f972ac4987dd47ed0456ebde275cf/README.md#L43-L47)** · Source review / 源码阅读 · [Later revision / 另有新提交](https://github.com/nexu-io/openmotion/tree/056d8855a794922838407415eeeec470f2392a02)<br>
  Substitute a product story into timed motion slots. Stress-test one long line on the rendered layout.<br>
  按动效时间段替换商品故事。用一条长文案检查实际渲染是否溢出。

<a name="task-21"></a>

## 21 · Animate an explanation · 知识点做动画解释

[Start the task / 亲手做](../catalog/tasks.md#task-21) · [Worked example / 照着做](../workflows/21-explain.md) · [CSV](../workflows/sheets/21.csv) · 3 of 8 · `python3 -ISB research/choose.py --task 21 --all`

- **[HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film/blob/f3e65d397fb7b2d43af7cf809f9befb1b4148f10/README.md#L30-L34)** · Check the terms / 核对条款<br>
  Build a knowledge animation frame by frame. Start with an empty composition and your own evidence graphics.<br>
  逐帧做知识动画，从空工程和自有证据图开始。
- **[HeyChengC/wallstreet-explainer](https://github.com/HeyChengC/wallstreet-explainer/blob/fa9e31243b6effe0f8c9bf4a784ae9a3661f07f7/README.md#L5-L9)** · Check the terms / 核对条款<br>
  Pair narration with charts and footage. Trace each chart to a dated source and clear each clip separately.<br>
  旁白配报道、图表和实拍。各张图表注明来源日期，画面分别核权。
- **[Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer/blob/3bb0679f550e5ae1f3802112223c83268ef04e5e/README.md#L27-L31)** · Check the terms / 核对条款<br>
  Build an explainer from an article. Trace one sentence back to its source before recording narration.<br>
  文章改讲解片，录旁白前先把一句话追溯到原文。

<a name="task-22"></a>

## 22 · Prepare a narrated short · 配音讲解短片

[Start the task / 亲手做](../catalog/tasks.md#task-22) · [Worked example / 照着做](../workflows/22-narration.md) · [CSV](../workflows/sheets/22.csv) · 3 of 4 · `python3 -ISB research/choose.py --task 22 --all`

- **[darkzOGx/youtube-automation-agent](https://github.com/darkzOGx/youtube-automation-agent/blob/33900b02ee17389d39e830b4906d90ca61c54fd8/README.md#L2-L6)** · Project guide / 项目说明<br>
  Review a narrated video scene by scene. Check which features ship in the installed package before planning revisions.<br>
  逐场审旁白片。安排返工前核对已安装版本实际包含的功能。
- **[ddean2009/MoneyPrinterPlus](https://github.com/ddean2009/MoneyPrinterPlus/blob/d2c6f397731586de6cdcfed2e325fa68e74e3959/README.md#L33-L37)** · Project guide / 项目说明<br>
  Separate bulk creation, remixing and publishing. Approve one private export before choosing any destination.<br>
  分开批量制作、混剪和发布。选渠道前先审一个私有导出件。
- **[harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo/blob/5b2e32d0079b566149be7f739900f2526d9436e8/README.md#L6-L10)** · Project guide / 项目说明 · [Later revision / 另有新提交](https://github.com/harry0703/MoneyPrinterTurbo/tree/0cf43870f54b0b67e5e1b78c9e374ec0861bb641)<br>
  Go from topic to narration, footage, subtitles and music. Verify a single claim and its matching shot before expanding.<br>
  从主题做到旁白、画面、字幕和配乐，先核一句事实与它对应的画面。

<a name="task-23"></a>

## 23 · Replace one spoken line · 改一句配音

[Start the task / 亲手做](../catalog/tasks.md#task-23) · [Worked example / 照着做](../workflows/23-voice-repair.md) · [CSV](../workflows/sheets/23.csv) · 4 of 8 · `python3 -ISB research/choose.py --task 23 --all`

- **[buxuku/SmartSub](https://github.com/buxuku/SmartSub/blob/37e79ea6754fa52d86571bacc06e47068c1216fc/README.md#L59-L63)** · Project guide / 项目说明<br>
  Proofread a single subtitle window before dubbing. Keep the editable subtitle file alongside any burned-in version.<br>
  配音前先校对一句的时间窗，压字幕后还要保留可改文件。
- **[getopenscreen/openscreen](https://github.com/getopenscreen/openscreen/blob/211cfab73c777d37fb39f1400e1170b10bd1cb71/README.md#L32-L36)** · Project guide / 项目说明<br>
  Update one section of a screen recording. Compare cursor smoothing with the original click and resulting state.<br>
  换一段录屏。把平滑光标与原始点击及实际结果对着看。
- **[Huanshere/VideoLingo](https://github.com/Huanshere/VideoLingo/blob/7c658ff8ba17542325b0d63bfb99e1e24dc9f798/README.md#L19-L23)** · Project guide / 项目说明<br>
  Align translated speech to word-level timing. Check where the target language needs a pause before locking subtitles.<br>
  按词对齐译制台词。先听目标语言在哪里需要停顿，再锁字幕。
- **[jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans/blob/af20a766f526e000751f4f22370fddcef59c69bd/README.md#L32-L36)** · Project guide / 项目说明 · [Later revision / 另有新提交](https://github.com/jianchang512/pyvideotrans/tree/d08a7a23137c5e59e92fe06a279950cfad3912b3)<br>
  Dub a conversation with distinct roles. Pause for line review when a speaker or language changes.<br>
  给多角色对话配音。换人或换语言时暂停核对单句。

<a name="task-24"></a>

## 24 · Show one room · 用实拍图做单间带看

[Start the task / 亲手做](../catalog/tasks.md#task-24) · [Worked example / 照着做](../workflows/24-one-room.md) · [CSV](../workflows/sheets/24.csv) · 3 of 3 · `python3 -ISB research/choose.py --task 24 --all`

- **[charlesdove977/re-walkthrough-pro](https://github.com/charlesdove977/re-walkthrough-pro/blob/537dbf1ffd9fa3fce4c3a55bb66a714ce9096d1b/README.md#L6-L10)** · Project guide / 项目说明<br>
  Assemble a walkthrough room by room. Keep transitions explicit when the photographs cannot establish a connection.<br>
  按房间逐段带看。照片不能证明空间相连时，用明确剪切。
- **[themadprompterdev/mad-prompters-real-estate-studio](https://github.com/themadprompterdev/mad-prompters-real-estate-studio/blob/18c58f62156885e5dd2795685c6f19c0c7f946c3/README.md#L19-L23)** · Project guide / 项目说明<br>
  Bind a real photograph to each property shot. Check a floor plan before suggesting a route between rooms.<br>
  房产分镜逐格绑定实拍图，描述房间之间的路线前核平面图。
- **[yunfanye/openhouse-3d](https://github.com/yunfanye/openhouse-3d/blob/b6e5d9b40b9f1d2c12775d8fd5e6a370897cb907/README.md#L8-L12)** · Project guide / 项目说明<br>
  Compare a rendered room and its source photos side by side. Check where doors and walls move between views.<br>
  把房间渲染和原照并排，换角度时检查门与墙的位置。

<a name="method"></a>

## How to check the evidence · 怎么核对

The [December 15 directory](../catalog/projects.csv) contains 287 repositories. The separate **130-project** review shares **121** of those, plus **9** other projects. The two totals overlap. We selected these starting points for their documented input and a checkable handoff. Entries are alphabetical within a task. These are editorial suggestions. No project is presented as recommending or integrating MiniH3.

The primary evidence was project guides for 92 entries, code review for 15, a terms check for 12, sample inspection for 6, a local tool check for 4 and an interface guide for 1. The four local checks covered parts of FFmpeg, OpenTimelineIO, PySceneDetect and videomd. None establishes that a third-party production system works from end to end.

[selection.csv](selection.csv) contains the reviewed revision and the head seen on December 19, 2026. Fourteen heads had changed by that observation. The comparison uses the original revision. [sources.csv](sources.csv) has 322 permanent links and digests of the whole source files, not digests of the selected lines. On 20 December 2026 we retrieved the 208 pinned source files. All file digests matched, and every linked line range was present. The local checker verifies table membership, link shape and counts. It does not contact GitHub or confirm the current state of every project.

[12 月 15 日目录](../catalog/projects.csv)收了 287 个项目，另一次深查的 130 个项目中，121 个与目录重合，9 个是另选项目。依据是输入能不能对应手边的素材、到了下一步能不能核对。每项按仓库全名排序。收录不表示这些项目接入或推荐 MiniH3。

主要依据分别是 92 项项目说明、15 项代码阅读、12 项条款核对、6 项样例阅读、4 项本机工具检查、1 项接口说明。本机只核了 FFmpeg、OpenTimelineIO、PySceneDetect 和 videomd 的部分操作。任何一项都不能代替第三方完整生产验收。

[选型表](selection.csv)同时列出本次审阅版本和 2026 年 12 月 19 日观察到的分支提交。当时有 14 个分支的提交已经变化，笔记仍对应原版本。[原文表](sources.csv)有 322 处定位，摘要对应所在文件整体。2026 年 12 月 20 日重新取回了 208 个指定版本的原文件，文件摘要全部一致，322 处引用行号均在对应文件内。脚本在本地核项目、任务、原文链接结构和数量，不请求 GitHub 或判断今天的项目状态。

```sh
python3 -ISB research/choose.py --task 02
python3 -ISB research/choose.py --task 09 --all --zh
python3 -ISB research/choose.py --search H3 --sources
python3 -ISB research/choose.py --method local
python3 -ISB research/choose.py --check
```

[Suggest a correction with a version link / 带版本链接来更正](../CONTRIBUTING.md) · [Make one H3 clip / 用 H3 拍一镜](../START.md) · [中文开通](../START.zh-CN.md)
