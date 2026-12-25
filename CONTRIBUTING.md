# Suggest a project or a correction · 推荐项目或更正

[Home](README.md) · [中文首页](README.zh-CN.md) · [Index](catalog/README.md)

Issues here are public. For private account, billing and delivery questions, use [MiniH3 support](https://minih3.dev/support).

**[Tell us about a shot](https://github.com/MiniH3/video-skills/issues/new?template=shot.md)** · [Suggest a project or a correction](https://github.com/MiniH3/video-skills/issues/new?template=project.md)

We can learn from a failed take without seeing private footage. The [lamp example](examples/field-test/README.md) describes the goal, the failed check and what remained uncertain. One observation with a frame number is useful. You do not need a second paid attempt.

A correction to a single step is welcome. Open an issue or propose a small change to a guide. For a new entry, include the following.

1. **Task.** What does the creator have, and what should they be able to take away?
2. **Original source.** Link to the author's repository and the exact documentation or example that supports the description. Mention your relationship to the project.
3. **Requirements.** Call out uploads, accounts, hardware, model access or fees where known.
4. **Limits.** Give one useful check and one situation where the project may be a poor fit. For a test report, include the version, inputs you may share and steps to reproduce.

We group projects by deliverable and sort entries alphabetically within each group. Corrections to a historical observation should identify the date and, when available, the relevant commit. A new release can be documented separately. No backlink, payment or MiniH3 integration is required. Please leave credentials, personal data and private footage out of public submissions.

## When MiniH3 changes

Use the [live pack list](https://minih3.dev/skill/latest.json), [official changelog](https://minih3.dev/api-docs/en/guides/agents#changelog), the affected endpoint documentation and [public prices](https://minih3.dev/api/pricing). Use the rolling official downloads. Keep release archives and credentials out of this repository.

1. Tell readers who needs to act, what old installations need and where to resume. Update both home pages, [the first clip](START.md), [release notes](guides/updates.md) and every affected guide, example and estimate. Date the review separately from the project-index snapshot.
2. Start from a direct guide link as well as the home page. Check the mobile path from sign-up to the first result. Separate price checks from paid submissions. Include recovery after a lost response. Identify which steps were actually run. A third-party app needs independent verification.
3. Run `python3 -ISB tools/test_h3_cost.py` and `python3 -ISB research/recount.py` from a clean checkout. Check links and anchors in both languages. Never incur charges or upload private media just to submit a documentation change.

## 中文

这里的 Issue 公开可见。涉及账号、扣费或取片的私人问题，请登录 [MiniH3 客服](https://minih3.dev/support) 提问。

**[说说你的一镜](https://github.com/MiniH3/video-skills/issues/new?template=shot.md)** · [推荐项目或更正](https://github.com/MiniH3/video-skills/issues/new?template=project.md)

可以只用文字说一处没拍好的地方，写下发生在哪一帧，不必为了投稿付费重试。参考[灯具试片](examples/field-test/README.zh-CN.md)里的目标、退回原因和未解问题。

欢迎指出一个步骤、一处分类或一条链接的问题。提议新项目时，请说明使用者、输入和具体交付，附原仓库和可核对的说明位置，标明你和项目的关系。说明必要的上传、账号、硬件及费用，举一个适用和不适用的情况。实测请附版本和可公开的复现步骤。

按交付结果分组，组内按仓库全名排序。历史版本与新版分开记录。收录无需回链、付费或接入服务。请勿提交凭据、个人信息或私人素材。

### MiniH3 更新时

先核对[当前包清单](https://minih3.dev/skill/latest.json)、[官方更新记录](https://minih3.dev/api-docs/zh/guides/agents#changelog)、对应接口说明和[公开价格](https://minih3.dev/api/pricing)。只链接官网持续更新的下载入口，仓库内不放安装包副本和密钥。

1. 说清谁需要改、旧版怎么升级、从哪一步继续。同步中英文首页、[首次使用](START.zh-CN.md)、[更新说明](guides/updates.md#中文)和受影响的指南、示例与估价。核对日期和项目调研日期分开。
2. 从首页和单篇直达分别验证手机版操作，检查开通、估价、付费边界、结果和断线恢复。标清哪些步骤亲自跑过。第三方应用需要单独验证。
3. 在干净目录运行上方两项离线检查，核对双语链接和锚点。文档贡献无需为此付费或上传私人素材。

## Keep the seven standalone skills in sync · 核对七个独立技能

The editable Python modules live in `tools/vkit/`. A project installer can take just one skill directory, so each production skill includes the public Python sources it needs, LICENSE and NOTICE.txt. To update them, use `python3 -ISB tools/export_skills.py --all --out work/export-next` in a fresh directory. Copy only the matching generated runtime files and notices back into their skill folders. Run the export test and review the changes. Keep credentials and the paid job client out of each skill.

共享程序在 `tools/vkit/` 维护。单装时只会拿到用户选中的目录，每个制作技能随附所需的公开源码与许可文件。先用上方命令另行导出，只把对应的运行文件和许可说明放回各技能目录，运行导出测试并核对差异。独立技能不打包密钥或付费提交客户端。

## Check a change · 复查提交

[Shot template / 一镜模板](.github/ISSUE_TEMPLATE/shot.md) · [Project template / 推荐模板](.github/ISSUE_TEMPLATE/project.md) · [Test coverage and optional readers / 测试范围和可选读回](tests/README.md)

Use a clean checkout with Python 3.10+, FFmpeg and ffprobe. Choose a fresh output directory. These checks require no MiniH3 credentials.

在干净副本里备好 Python 3.10 以上版本、FFmpeg 和 ffprobe。使用新目录。以下检查无需 MiniH3 凭据。

```sh
python3 -ISB research/choose.py --check
python3 -ISB examples/field-test/verify.py
python3 -ISB workflows/timeline.py --library --out work/rebuilt
python3 -ISB tests/run.py work/test-run
```

If you edit a timing sheet, rebuild [the reviewer](workflows/review.html) and compare the relevant cue in both languages. Add a [rights entry](rights.csv) for each new original file you are entitled to license. [See the license scope](RIGHTS.md). Keep the media rights separate.

改过时间表请重建[审片页](workflows/review.html)，核对两种语言的对应标记。给有权授权的新增原创文件补[逐文件记录](rights.csv)，按[使用范围](RIGHTS.md#中文)标明许可。媒体权利单列。
