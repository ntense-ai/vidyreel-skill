# VidyReel 中文版

[English](README.md) · 简体中文

**把几张照片、一段录音、一份剧本或一个想法做成私人短片。** AI 助手用 VidyReel 技能帮你写创意说明和剧本。连接账号后，经你确认，助手就能提交给 VidyReel 制作，完成后也能帮你下载。制作短片可以全程通过助手，网页控制台按需使用。

[浏览短片示例](#短片示例) · [下载技能](https://github.com/ntense-ai/vidyreel-skill/releases/latest)

## 安装

把下面这段话复制到 Claude、Codex、Antigravity 或其他支持技能的 AI 助手里。

```text
请从 https://github.com/ntense-ai/vidyreel-skill.git 安装 skills/vidyreel-zh 目录中的中文技能，帮我做第一部短片。先给我看创意说明，等我确认后再用这个技能提交制作。
```

<details>
<summary>用命令行或 ZIP 安装</summary>

使用 [skills 命令行工具](https://github.com/vercel-labs/skills)，需要 Node.js 22.20 或以上版本。

```bash
npx skills add https://github.com/ntense-ai/vidyreel-skill --skill vidyreel-zh
```

安装英文版时使用 `--skill vidyreel`。加上 `-g`，就能在所有项目里使用。以后可运行 `npx skills update` 更新。也可以下载[最新发行版的 ZIP](https://github.com/ntense-ai/vidyreel-skill/releases/latest)，解压到助手的技能目录，保留原文件夹名。

</details>

## 短片示例

点击封面查看每部短片的创意说明及相关素材。封面由 AI 生成，示例视频待制作。

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/wedding-love-story/README.md"><img src="examples/zh-CN/wedding-love-story/cover.jpg" alt="" width="480"><br><strong>婚礼恋爱故事</strong></a><br>
      把相遇到相爱的故事拍成婚礼短片。
    </td>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/proposal-film/README.md"><img src="examples/zh-CN/proposal-film/cover.jpg" alt="" width="480"><br><strong>求婚短片</strong></a><br>
      让家里的猫在求婚短片里帮个忙。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/grandparents-1978/README.md"><img src="examples/zh-CN/grandparents-1978/cover.jpg" alt="" width="480"><br><strong>爷爷奶奶的 1978</strong></a><br>
      用一张老照片重现长辈年轻时的故事。
    </td>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/my-life-story/README.md"><img src="examples/zh-CN/my-life-story/cover.jpg" alt="" width="480"><br><strong>教了一辈子书</strong></a><br>
      用自己的声音给儿孙讲讲这辈子。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/remembering-grandma/README.md"><img src="examples/zh-CN/remembering-grandma/cover.jpg" alt="" width="480"><br><strong>外婆的菜园</strong></a><br>
      从外婆常做的几件小事里想起她。
    </td>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/letter-to-18/README.md"><img src="examples/zh-CN/letter-to-18/cover.jpg" alt="" width="480"><br><strong>给十八岁的你</strong></a><br>
      把女儿一岁时的样子留给十八岁的她。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/birthday-song-for-mom/README.md"><img src="examples/zh-CN/birthday-song-for-mom/cover.jpg" alt="" width="480"><br><strong>给妈妈的生日歌</strong></a><br>
      把几件记得最清楚的小事唱给妈妈听。
    </td>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/new-year-greeting/README.md"><img src="examples/zh-CN/new-year-greeting/cover.jpg" alt="" width="480"><br><strong>春节拜年</strong></a><br>
      用两张家人的照片做一段拜年短片。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/bedtime-story-dragon/README.md"><img src="examples/zh-CN/bedtime-story-dragon/cover.jpg" alt="" width="480"><br><strong>朵朵和怕黑的小龙</strong></a><br>
      让孩子画的小龙走进她自己的睡前故事。
    </td>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/kids-science-moon/README.md"><img src="examples/zh-CN/kids-science-moon/cover.jpg" alt="" width="480"><br><strong>月亮为什么会变形状？</strong></a><br>
      用纸艺动画回答孩子的一个问题。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/short-drama-last-bus/README.md"><img src="examples/zh-CN/short-drama-last-bus/cover.jpg" alt="" width="480"><br><strong>末班车</strong></a><br>
      用几句对白拍一部雨夜短剧。
    </td>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/small-shop-ad/README.md"><img src="examples/zh-CN/small-shop-ad/cover.jpg" alt="" width="480"><br><strong>小店上新</strong></a><br>
      用一张产品照片拍一段陶器店上新视频。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/my-own-lyrics/README.md"><img src="examples/zh-CN/my-own-lyrics/cover.jpg" alt="" width="480"><br><strong>回塘下</strong></a><br>
      用自己写的歌词做一部音乐短片。
    </td>
    <td width="50%" valign="top">
      <a href="examples/zh-CN/my-own-shot-list/README.md"><img src="examples/zh-CN/my-own-shot-list/cover.jpg" alt="" width="480"><br><strong>最后一天</strong></a><br>
      照着自己写的分镜拍一部毕业纪念短片。
    </td>
  </tr>
</table>

[安装 VidyReel](#安装) · [中文示例索引](examples/zh-CN/README.md) · [英文短片示例](README.md#film-samples)

## 技能说明

用 `$vidyreel-zh` 指定[中文技能](skills/vidyreel-zh/SKILL.md)，用 `$vidyreel` 指定[英文技能](skills/vidyreel/SKILL.md)。两个版本都能制作任意语言的短片。技能支持 macOS、Linux 和 Python 3.9 以上版本（含 3.9）。创意说明可以先在本地写。准备提交制作时，用 [VidyReel 项目密钥](https://vidyreel.com/account/api)连接账号。AI 助手和维护者可查阅 [AGENTS.md](AGENTS.md)。

## 致谢

VidyReel 的后端由 MiniMax H3 视频模型和 MiniMax Music 3 提供支持。本技能介绍的画面风格参考了 [MiniMax-AI/MiniMax-H3](https://github.com/MiniMax-AI/MiniMax-H3/) 公开的风格技能。感谢 MiniMax 团队的分享。
