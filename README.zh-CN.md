# MiniH3 视频工作流

[English](README.md) · **[注册 MiniH3](https://minih3.dev/sign-up)** → **[建密钥](https://minih3.dev/keys)** → **[做第一条视频](START.zh-CN.md)**

**一张图做 5 秒镜头，约 0.06 美元。** Plus 480p 单次生成，按 [2026 年 12 月 20 日公开价](guides/cost.md#中文)估算，账号费率可能不同。

[让助手做](START.zh-CN.md#agent) · [终端调用](START.zh-CN.md#terminal) · [单图直传 API](guides/api.md#中文) · [免登录估价](guides/cost.md#中文)

**[MiniH3 更新](guides/updates.md#中文)**　视频包 28、电商包 9 开始支持先查版本、同意后更新。[旧包升级](START.zh-CN.md#refresh) · [官方最新说明](https://minih3.dev/api-docs/zh/guides/agents#changelog)

[24 个任务](catalog/tasks.md) · [287 个项目](catalog/README.md) · [技能目录](catalog/skills.md) · [1 美元能试几次？](guides/cost.md#one-dollar-zh)

## 从手里的素材开始

[![Video Skills · MiniH3，海岸灯塔从远景到近景的三镜分镜](assets/video-skills.svg)](catalog/README.md)

| 手里有什么 | 想拿到什么 |
| --- | --- |
| 有权改编的短剧 | [改编一集](guides/remake.md#episode-zh)或[多集共用角色和设定](guides/remake.md#series-zh) |
| 一张商品图 | [做一镜商品展示，核对标签](guides/product-shot.md#中文) |
| 一条授权带货片 | [沿用演示节奏，换成自己的商品](guides/product-swap.md#中文) |
| 一条实拍广告 | [只换开头三秒](guides/hook.md#同一段实拍正文两种进入方式) |
| 剪好的短剧 | [只补中间一镜，保留前后镜和原声](guides/retake.md#先看有没有可用备选) |
| 一段参考片 | [拉成可改的镜表](guides/breakdown.md#中文)或[复刻一个动作](guides/remake.md#中文) |
| 原文或剧本 | [改编成一场戏](guides/adapt.md#中文)或[逐镜做分镜](guides/storyboard.md#中文) |
| 已能操作的 App | [演示新功能](guides/launch.md#最重要的是点击前后) |
| 游戏实机画面 | [剪第一条预告](guides/game.md#让没玩过的人复述一遍) |

**按工序找**　[拉片](guides/breakdown.md#中文) → [改编](guides/adapt.md#中文) → [分镜](guides/storyboard.md#中文) → [复刻](guides/remake.md#中文)。拿到要交的东西就可以停。

**按用途找项目**　[22 类用途](catalog/README.md) · [离线筛选器](catalog/explore.html) · [下载 CSV](catalog/projects.csv) · [调研](research/README.md) · [投稿](CONTRIBUTING.md)

**想先看个例子**　[纸星星的四镜练习](examples/mitten/README.md)附[可编辑镜表](examples/mitten/shots.csv)。

## 只换一秒，能发现多改了一帧吗？

换掉 3 秒测试片的中间 1 秒。两个版本等长、音频相同，第二版却改到了下一镜。

[![第一个版本改了第 24 至 47 帧。第二个版本漏改第 24 帧，多改第 48 帧。](examples/one-shot/cuts-zh.svg)](examples/one-shot/README.md)

[在本机复现](examples/one-shot/README.md) · 使用 Python 和 FFmpeg 自动创建测试图和声音，无需账号或生成额度。

## 从索引里发现了什么？

- [同样搜 product video，商家和软件团队该怎么选？](research/product-video.md) 另核对的 129 个宣传类条目中，62 个主要演示软件界面，7 个主要展示实体商品。
- [哪些项目需要新镜头？](research/survey.md) 分开看剪辑、分析和生成，附可复算的数据。

## 关于收录

这是 **2026 年 12 月 15 日** 的公开文档快照。135 个项目以技能为主，其余为应用、插件、工作流、组件和教程。想按条件筛选，可以点开 [explore.html](catalog/explore.html)，选择 **Download raw file** 后在本地打开。

MiniH3 维护指南和测试样例。社区项目由原作者维护，收录不代表完成实测、接入或获得推荐。使用前请核对各项目的许可、素材去向和服务费用。[补充项目与更正](CONTRIBUTING.md)
