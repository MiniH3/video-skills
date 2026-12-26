# 05 · Keep the reveal out of the dialogue

[中文](#中文) · [Edit the timing sheet](sheets/05.csv) · [Build the scene](../examples/mitten/README.md) · [Start with your own story](../guides/workflow.md#text)

**[Related shoot · Delay the reveal](../examples/make.md#star)** · **[实拍参考 · 藏好手套里的星星](../examples/make.zh-CN.md#star)** · $0.180 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。

**Worked plan · 12 s · 24 fps**

Use the original three-paragraph scene. Nell is searching, Ivo asks one question and a star falls out. Cut a line that names the star early. Keep the question because it makes the viewer share the search.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–47 | The dryer falls silent | Use a concrete sound cue instead of explaining the room. |
| B · 48–119 | Nell lifts one mitten. Ivo asks from offscreen. | Only Ivo says “Found it?” Keep the object unnamed. |
| C · 120–191 | Turn the mitten inside out | Do not reveal the star prematurely. |
| D · 192–287 | A paper star lands | Hold the payoff. Read the draft line aloud separately. |

The code writes a filled rewrite and a mapping back to the source paragraphs. Try moving the B/C boundary two frames later on a copy of the sheet. Keep the last reveal at 192. Read the line aloud before marking its timing as measured.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 05 --out work/review-05
python3 -ISB examples/mitten/build.py --out work/mitten-script
```

Open `work/review-05/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-05).

## 中文

**05 · 改成一场戏，别让台词提前揭底**　剪辑练习 · 12 s · 24 fps

[改时间表](sheets/05.csv) · [跑通四镜练习](../examples/mitten/README.md#中文) · [用自己的文字改编](../guides/workflow.md#text)

读三段原文。小宁在找东西，阿禾问了一句，最后才掉出星星。删去提前说出谜底的词，保留问句，让观众跟着找。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–47 | 烘干机停下 | 用具体的声音交代环境。 |
| B · 48–119 | 小宁拎起一只手套，阿禾画外问话。 | 只有阿禾说“找到了吗”，别说出要找的东西。 |
| C · 120–191 | 把手套翻过来 | 不提前露出纸星星。 |
| D · 192–287 | 纸星星落下 | 留出看清谜底的时间，另做台词试读。 |

程序写出填好的改编稿和原文段落对应表。另存一份时间表，把 B、C 交界后移两帧，揭晓仍固定在第 192 帧。先实际读完那句台词，才能填实测时长。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 05 --language zh --out work/zh-review-05
python3 -ISB examples/mitten/build.py --language zh --out work/zh-mitten-script
```

打开 `work/zh-review-05/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-05)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-05) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
