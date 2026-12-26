# 24 · Show one room without inventing a doorway

[中文](#中文) · [Edit the timing sheet](sheets/24.csv) · [Compare the stills](../catalog/property.md) · [Inspect the final frames](../tools/README.md#inspect)

**[Related shoot · Dress an empty room](../examples/make.md#room)** · **[实拍参考 · 空房铺地毯](../examples/make.zh-CN.md#room)** · $0.105 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。

**Worked plan · 8 s · 24 fps**

Use two authorized views of the same room and a cropped detail from the first. Remove addresses, faces and reflections that disclose occupants. Mark two fixed landmarks visible from both angles. Disclose the capture date and any staging that matters to the viewer.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–71 | Show the window wall from the entrance | Mark the left window edge and the table position. |
| B · 72–143 | Cut to the reverse view from the window | Verify the shared table and number of doors against the source. |
| C · 144–191 | Hold a verified close detail | Use a crop of the first photo and preserve wall geometry. |

Cut between the real views. Match window edge, table and door count to the source photos. If you cannot verify a connection, stop at the cut. Invented walk-throughs, added windows and unsupported dimensions can mislead a viewer about the room.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 24 --out work/review-24
```

Open `work/review-24/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-24).

## 中文

**24 · 同一房间两张图，不虚构通道**　剪辑练习 · 8 s · 24 fps

[改时间表](sheets/24.csv) · [查看看房项目](../catalog/property.md) · [抽查成片帧](../tools/README.md#inspect)

用同一房间两张授权实拍，另从第一张取局部。先去掉地址、人脸和暴露住户的反光。找两个在两侧都能认出的固定物。交代拍摄日期和影响判断的布置情况。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–71 | 从入口看窗边墙面 | 标出窗户左缘和桌子位置。 |
| B · 72–143 | 切到从窗边回看入口 | 对原照核同一张桌子和门的数量。 |
| C · 144–191 | 停在可核实的细节 | 取第一张实拍局部，保留墙体几何。 |

从一个真实机位切到另一个。对原照核窗边、桌子和门的数量。无法核实连通关系时就留在切点。虚构走动路线、新增窗户和没依据的尺寸会误导看房者。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 24 --language zh --out work/zh-review-24
```

打开 `work/zh-review-24/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-24)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-24) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
