# 20 · Get editable layers out of a motion brief

[中文](#中文) · [Edit the timing sheet](sheets/20.csv) · [Pick an editable format](../catalog/animation.md) · [Extract timing](../skills/video-breakdown/SKILL.md)

**Worked plan · 5 s · 24 fps**

Get permission to adapt the reference, then ask for the target editor, fonts, aspect ratios and replaceable fields. Name the editable title, image and background separately. The table marks when each change occurs. Actual layers can overlap in the authoring project.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–23 | A title slides into a safe area | Replace a short title with a longer one and inspect overflow. |
| B · 24–71 | A product card rises behind the title | Swap only the artwork and preserve layer order. |
| C · 72–119 | Title and item hold together | Reopen the project on another machine and inspect missing fonts. |

Hand off the native project, dependency list, approved assets and a reference export. Have someone open a copy, change a short title to a long one, replace the image and render again. A timing sheet cannot recover hidden layers from a flattened video.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 20 --out work/review-20
```

Open `work/review-20/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-20).

## 中文

**20 · 动效交付要能改字换图**　剪辑练习 · 5 s · 24 fps

[改时间表](sheets/20.csv) · [挑可编辑格式](../catalog/animation.md) · [提取节拍](../skills/video-breakdown/references/guide.zh.md)

先核对改编授权，再确定目标编辑器、字体、画幅和要替换的字段。标题、商品图、背景分别命名。下表记录变化发生的时间，实际工程里的图层可以重叠。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–23 | 标题滑入安全区 | 短标题换成长标题，查溢出。 |
| B · 24–71 | 商品卡从标题后升起 | 只替换图层里的素材，保留前后关系。 |
| C · 72–119 | 标题和商品一起停稳 | 换机器重开工程，核字体缺失。 |

交付原生工程、依赖清单、获授权素材和对照导出片。让接手者打开副本，短标题换成长标题，再替图重导。单靠时序表无法从压平的视频找回隐藏图层。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 20 --language zh --out work/zh-review-20
```

打开 `work/zh-review-20/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-20)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-20) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
