<a name="en"></a>

# Can I reuse the edit point from my draft?

[中文](#zh) · [Set up MiniH3](../../START.md#account) · [Check Plus](../../START.md#check-plus) · [Agent](../../START.md#agent) · [Lookup and billing](../../START.md#recover) · [Updates](../../guides/updates.md)

**[Play the muted comparison](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/timing.mp4)** · 6.54s · 1.0 MB · [Charges](costs.csv)

<a href="https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/timing.mp4"><img src="timing.jpg" alt="Two takes of the same fictional adult model. A already shows the yellow jacket while B still shows a white T-shirt" width="414"></a>

**At 2.25 s, only one person has the jacket on.** Pause at 2.25 s. The jacket appears at frame 47 in A and frame 69 in B. The difference is 22 frames, about 0.92 s. Both have 157 frames. B fades in from black and crops the hair during the jump. We kept those flaws in view.

**MiniH3 services used in this clip cost $0.162.** Both requests were 6 s. A at 480p cost $0.072. B at 768p cost $0.090. Ordering both cost $0.162. Only the requested resolution changed. This single pair cannot predict the direction or size of a timing shift.

### Try it with your own material

**[Use my material](../../examples/make.md#outfit)**　Estimated $0.162. Review before upload or payment.

```text
Use my authorized adult portrait and
jacket together for two 6s takes, then
compare the change at 480p and 768p with
outfit, show the MiniH3 total and uploads
first, then wait for my approval before
making the clip and verifying the bill.
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

For the first take alone, copy this instead. Estimated $0.072.

> Use my authorized adult model photo first and my jacket image second. Quote one vertical 6 s Plus draft at 480p with a small jump into the jacket. Ask before uploading or charging. Stop after the draft. If I approve another take at 768p, keep the same brief and seed, then show both change frames.

Give the brief to your [configured agent](../../START.md#agent). We used `minimax-h3-ref2va-plus`. Only use media you have permission to upload. [Set the key privately](../../START.md#key) and inspect the files and metadata first. Accepted video requests incur a charge. On interruption, [look up the original](../../START.md#recover) using the saved receipt before any retry.

Use [image upload](https://minih3.dev/api-docs/en/upload) for each authorized input. Put the model first and jacket second in `images` on the [video request](https://minih3.dev/api-docs/en/create_video#materials). Confirm the order before submitting. Use the same seed for both takes. Keep temporary links out of chat and Git. Ask your agent to use the [official generation API](https://minih3.dev/api-docs/en/create_video) for a fixed seed or two inputs. The older single-photo command has no seed setting. The [case skill](../../skills/minih3-case/SKILL.md) handles the seed and ordered photos.

Keep both feet and the top of the head in frame. Recheck the cut before timing captions or music. This is an AI styling example. It cannot establish how a garment fits a real customer.

[Back to the workflow](../../guides/cost.md) · [All six](README.md) · [Usage rights](../../RIGHTS.md)

Charges on 23 December 2026 exclude the reference artwork and local editing. MiniH3 generated the fictional AI footage. We cut, arranged and compressed these previews locally. Display only.

---

<a name="zh"></a>

## 试拍定好的换装点，重拍后还能用吗？

[English](#en) · [开通并建密钥](../../START.zh-CN.md#account) · [查 Plus 权限](../../START.zh-CN.md#check-plus) · [让 AI 智能体做](../../START.zh-CN.md#agent) · [查单和核账](../../START.zh-CN.md#recover) · [更新](../../guides/updates.md#中文)

**[播放去声对照](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/timing.mp4)** · 6.54 秒 · 1.0 MB · [分项用量](costs.csv)

<a href="https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/comparisons/timing.mp4"><img src="timing.jpg" alt="同一位虚构成年模特，左侧已穿上黄夹克，右侧还穿着白上衣" width="414"></a>

**2.25 秒时，只有一边已穿上夹克。** 停在 2.25 秒。A 在第 47 帧换上夹克，B 要到第 69 帧，相差 22 帧，约 0.92 秒。两条都是 157 帧。B 开头从黑色淡入，跳起时还裁到头发。这里保留了这些问题。

**画面所用的 MiniH3 服务共 $0.162。** 两次都订 6 秒。A 的 480p 实扣 $0.072，B 的 768p 实扣 $0.090。两条合计 $0.162。只改了请求分辨率，不能据这一次预测下次会提前还是延后。

### 用你的素材试一次

**[用我的素材做](../../examples/make.zh-CN.md#outfit)**　预计 $0.162，上传和生成前先确认。

```text
用已授权的成年模特照和夹克图一起做两条 6 秒换装，
比较 480p 和 768p 的换装时刻，
按 outfit 先报 MiniH3 总价和上传内容，
等我确认再做，交片并核对实扣。
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

只想先做一条时，复制下面这句，第一条估 $0.072。

> 第一张是已授权的成年模特图，第二张是夹克图。先报一条 480p、6 秒竖版 Plus 试拍的价格，轻跳一下换上夹克。上传扣费前询问。试拍后先停。若我再批准 768p，保留拍法与种子，交两条换装发生的帧号。

把上面这段交给[已配置的 AI 智能体](../../START.zh-CN.md#agent)。视频都用 `minimax-h3-ref2va-plus`。只交有权上传的素材。先[在本地设置密钥](../../START.zh-CN.md#key)，上传前检查文件及元数据。视频受理后扣费。超时先[查原单](../../START.zh-CN.md#recover)，保留原回执，别换键重发。

两张获授权的图要分别[上传](https://minih3.dev/api-docs/zh/upload)。[视频请求](https://minih3.dev/api-docs/zh/create_video#materials)里的 `images` 先放人像再放夹克，提交前再核一次顺序。两次使用相同种子。临时链接只在请求里使用。固定种子或用两张图，请让智能体按[官方生成接口](https://minih3.dev/api-docs/zh/create_video)办理。旧的单图命令不能指定种子。[案例技能](../../skills/minih3-case/SKILL.md)可以按案例设置种子和图片顺序。

先检查头顶、双脚和口袋，再按新片动作调整字幕和音乐。AI 换装展示无法判断顾客真实穿着是否合身。

[回到对应工作流](../../guides/cost.md#中文) · [全部六例](README.zh-CN.md) · [文件使用范围](../../RIGHTS.md#中文)

2026 年 12 月 23 日的实扣，不含参考图和本地后期。虚构的 AI 画面由 MiniH3 生成，预览在本地剪辑、排版和压缩，仅供展示。
