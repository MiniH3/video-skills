# The storyboard got into the shot · 分镜图自己出镜了

[中文](#中文) · [Try a four-shot scene](../examples/mitten/README.md) · [Storyboard skill](../skills/video-storyboard/SKILL.md) · [MiniH3 setup](../START.md#account) · [Current workflow](../guides/workflow.md#shots)

We wanted H3 to know where two people should stand. In one early comparison the placement got closer when we supplied a storyboard. In later episode work, parts of a board appeared in the finished picture. Both observations matter. A shot that puts the actors in place can still be unusable.

## One change worth testing

We reviewed our team's August–September 2026 H3 experiment notes. The team archived **189 generated videos**. For one comparison we selected one episode from each of five productions and made two versions per episode, **ten full-episode runs**. The question was narrow. Would visual directions be spoken aloud?

| Dialogue | Visual directions in Chinese | The same directions translated into English |
| --- | ---: | ---: |
| One episode with Chinese dialogue | 4 attributed instances | 0 |
| Four episodes with English dialogue | 0 | 0 |

The dialogue itself stayed in its original language. Other settings were held constant within each episode. The four other episodes didn't exhibit the failure in the first place. We have a reason to try a controlled rewrite on an affected scene. We don't have evidence for translating every script. The numbers count observed incidents in team notes, not an accuracy rate, a count of hours or a benchmark of today's MiniH3 API. Private footage was not independently replayed for this article.

## A test you can actually judge

Use the [original mitten scene](../examples/mitten/shots.csv). The following exercise is a new teaching example. It does not reconstruct any of the five productions.

1. **Record the failure first.** In shot B, Nell is on screen and silent. Ivo is behind the curtain. The only audible line should be “Found it?” If your first take is already clean, keep it. You have no fault to measure in that version.
2. **Change one thing.** Keep the line, voice, reference order, model, duration, framing and seed where supported. Separate action from speech. In a second take change only the language of the visual directions. For a placement test, instead change only the board, keeping placement hints out of the text in both versions.
3. **Score each dimension independently.** Listen without video. Write down the actual words, speaker and time. Watch without sound. Check who moves, the position of the basket, and whether a grid, paper edge or caption leaked into the picture. Then watch both together.
4. **Check the edit.** Shot C keeps the same hand. The star first appears in D. Do not carry someone into a new shot just because a previous clip ended on them. A reference image is guidance. For a required first and last frame, [check the model's actual input mode](https://minih3.dev/api-docs/en/guides/models).
5. **Report one useful difference.** Use the [worksheet](drama-check.csv). Record an unaffected example too. If different voices or different times changed between takes, write down the confound. A quote, a successful job or a clean syntax check says nothing about the performance.

**Common trap** · Two versions of a character can share a display name. Give the actor, appearance variant, speaker and reference a stable ID. Check the actual order of uploaded pictures against every `<Picture N>` in the request. Read the binding back before you pay.

[Share a redacted finding](../CONTRIBUTING.md) · [Check the cost of a second attempt](../guides/cost.md) · [What's new](../guides/updates.md)

## 中文

[四镜原创练习](../examples/mitten/README.md) · [分镜技能](../skills/video-storyboard/references/guide.zh.md) · [开通](../START.zh-CN.md#account) · [当前分镜流程](../guides/workflow.md#shots)

我们想让 H3 理解两个人该站在哪。早期一次同场对比，加了分镜图，站位更接近预期。后来做整集，分镜图自己也进了成片。验收要问两遍。人摆对了吗？板纸、格线或标注有没有跟着拍进去？

### 只有一集出现了可比较的问题

按团队 2026 年 8 月至 9 月的 H3 实验记录，共归档 **189 条生成视频**。其中一轮从五部剧各选一集，每集做两版，**共十条整集对照**。这次只看有多少处能归因于画面描述被念出了声。

| 对白 | 中文画面描述 | 同一段画面描述译成英文 |
| --- | ---: | ---: |
| 一集中文对白 | 4 处 | 0 处 |
| 另四集英文对白 | 0 处 | 0 处 |

两版保留原来的对白语言，同一集其他配置保持一致。另四集原来就没发生这个问题。遇到类似故障时值得做一次受控比较，没有理由让所有剧本一律英译。数字是团队记录里的事件数，不能推算个人工时、总体成功率或当前 MiniH3 API 的表现。写这篇时没有重新独立播放内部剧集。

### 用一场原创戏试

拿[手套和纸星星](../examples/mitten/shots.csv)练习。这个例子是新写的，和历史剧集无关。

1. **先听出错在哪。** B 镜只看见小宁，小宁不说话。阿禾在帘后，应该只听到“找到了吗？”第一版没问题就留着。没有复现故障，不能声称修好了它。
2. **每轮只动一个因素。** 固定台词、声音、参考图顺序、模型、时长和机位，支持时固定种子。动作和对白分开。第二版只换画面描述的语言。若这一轮测站位，就只换分镜图，两版正文都去掉重复的站位提示。
3. **声音和画面分开验。** 先闭眼听，记实际说出的字、说话人、时点。再静音看，核对谁在动、衣篮在哪，画面里有没有板纸边缘、格线和文字。最后合起来看。
4. **接起来看。** C 镜还是同一只手，D 镜星星才第一次出现。切换镜头时别把上一镜的人硬带过来。参考图起引导作用。需要首尾帧约束时，先查[模型输入模式](https://minih3.dev/api-docs/zh/guides/models)。
5. **交一条可复查的差异。** 填[验收表](drama-check.csv)，把没出问题的样本也留下。两次同时换了声音或时长就注明。拿到报价、任务成功或结构检查通过，都不能替人验表演。

**同名陷阱**　角色、造型变体、说话人和参考素材分别给稳定编号。发送前按实际图片顺序逐个对照 `<Picture N>`，先把谁对应哪张图读回来。

[分享脱敏发现](../CONTRIBUTING.md#中文) · [估算再试一次的费用](../guides/cost.md#中文) · [版本更新](../guides/updates.md#中文)
