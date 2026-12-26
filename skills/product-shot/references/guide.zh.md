# 商品一镜

[开通与限额](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#account) · [本任务的 MiniH3 调用步骤](https://github.com/MiniH3/video-skills/blob/main/guides/product-shot.md#中文) · [案例](https://github.com/MiniH3/video-skills/blob/main/examples/field-test/README.zh-CN.md) · [版本更新](https://github.com/MiniH3/video-skills/blob/main/guides/updates.md#中文) · [上传前免费核对 Plus 权限](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md#check-plus)

**把这一句交给 AI 智能体，先看总价**　[从鞋扣拉到全鞋 $0.075](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#detail) · [最后一帧留住商品 $0.060](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#paint) · [两款鞋，同一拍法 $0.180](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#splash) · [标签还能读吗？ $0.060](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#label) · [方图别裁掉零件 $0.060](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#frame)。只在需要新拍时，另行确认使用[案例技能](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case)。原技能不新增付费调用。

需要 H3 生成时先定构图、标签、颜色和末秒要求，获准后用下方 MiniH3 命令提交自有图片。取回后用 `--existing` 对照。静图推近属于剪辑，不能作为 H3 生成结果交付。

以下命令只在本机处理。确需使用服务时，另外通过可信客户端操作。先确认素材权限、上传清单、报价和限额。凭据放在密钥管理器，任务记录私下保存。提交失联先查原单。交付时分清本地工作、API 返回和还需人工核对的事项。

用户同意付费后，说明来源和版本标记供汇总用量与扣费，可关闭。若 `python3 -ISB scripts/run.py --version` 显示 `0.2.1` 且官方客户端支持，仅为本次提交设置 `MINIH3_SOURCE=github-video-skills` 和 `MINIH3_SOURCE_VERSION=0.2.1`。免费计划、上传、查询、本地操作、版本不符或用户关闭标记（`MINIH3_NO_SOURCE=1`）时省略。官方包自行报告其版本，不另发请求，不为补标重交。

从一张有权编辑的商品图开始。先核商品数量、颜色、轮廓、包装刻字和配件位置。目标仅为正面轻推时，直接裁切原图。要看背面、内部、灯光变化或真实使用效果时，需要相应实拍、补充视图或可信模型。日常使用只需 Python 3.10+、FFmpeg、ffprobe。

下例的输入是 1296 × 2304 的示例图。`--protect` 按原图像素写左、上、右、下四个边界，右边和下边不含端点。新图必须重新量。输出保持原画幅和偶数边长。

## 先在图上画框

```sh
python3 -I -B scripts/run.py lamp.png --mark --width 540 --rights owned --lock "保留刻字、旋钮、提手、底足" --language zh --out mark
```

打开 `mark/index.html`，用手指或鼠标框住所有需要保留的细节，也可输入四边像素。取景以显示方向为准。选择推近幅度或输入倍数，检查虚线的位置。「按保留区取景」会试出几何上限，实际拍法可以更克制。图和输出一样大时只允许静止。保存 `framing.json` 后，沿用同一张图、可用范围与保留项。

```sh
python3 -I -B scripts/run.py lamp.png --framing framing.json --rights owned --lock "保留刻字、旋钮、提手、底足" --language zh --out framed
```

取景页含本地预览图，下载的设置含源图摘要、权限声明和保留项，不要公开分享。输出尺寸与运动参数已在设置中，出片前会按原图重新检查裁切与取整余量。

## 已明确像素坐标时直接出片

```sh
python3 -I -B scripts/run.py lamp.png --rights owned --width 540 --frames 96 --fps 24 --zoom 1.085 --protect 224,301,1084,2080 --lock "保留刻字、旋钮、提手、底足" --language zh --out shot-v1
```

若裁切碰到商品，缩小推近幅度或保持静帧。已有候选用 `--existing take.mp4 --existing-rights owned`，去掉裁切、运动、尺寸与时长参数。打开输出目录的 `index.html`，对照原图及首中尾帧，播放检查边缘抖动、文字和色偏。复核质量与是否采用分别记录。现有候选的播放版经过转码，验真仍需保留原件。单图轻推不能被宣传为三维重建或真实商品演示。

## 保存审片意见

用 `python3 -I -B scripts/run.py --check --language zh` 检查本地能力。每次使用新的输出目录。

核对画面和声音后在比较页下载 `decision-*.json`，以下用 `saved.json` 代指该文件。目录里的 `decision.json` 是初始模板。没有人作决定就保留待审。

```sh
python3 -I -B scripts/run.py --review shot-v1/comparison.json --decision saved.json --out recorded
```

若字幕独立保存在上级目录，加 `--captions` 指定同一份字幕。保持比较目录完整，查看 `receipt.json` 的实际核对项。`record_only` 为真表示本次只核了记录。通过技术检查、决定采用和授权发布分别记录。
