# VidyReel 中文版

[English](README.md) · 简体中文

把一句想法、几张照片、一段录音或一份剧本变成一部私人短片。你只要讲清这部短片是做什么用的、里面有谁、想要什么感觉。场景、节奏、歌词和音乐由 VidyReel 来安排。用中文讨论创意，也可以指定其他语言的旁白、对白和字幕。

## 安装

向 Claude、Codex、Antigravity 或其他 AI 助手发送这段话：

```text
请从 https://github.com/ntense-ai/vidyreel-skill.git 安装 skills/vidyreel-zh 目录中的中文技能，帮我创建第一部短片。先在本地写创意，等我确认后再开始制作。
```

也可以用 [skills 命令行工具](https://github.com/vercel-labs/skills)安装，需要 Node.js 22.20 或更高版本：

```bash
npx skills add https://github.com/ntense-ai/vidyreel-skill --skill vidyreel-zh
```

安装英文版：

```bash
npx skills add https://github.com/ntense-ai/vidyreel-skill --skill vidyreel
```

工具会问你要装到哪些助手里。默认装在当前项目里，加上 `-g` 就可以在所有项目里使用。以后运行 `npx skills update` 获取新版本。

还可从[最新发行版](https://github.com/ntense-ai/vidyreel-skill/releases/latest)下载 `vidyreel-zh-版本号.zip`，解压到助手的技能目录。保留 `vidyreel-zh` 文件夹名。用 `$vidyreel-zh` 指定中文版，用 `$vidyreel` 指定[英文版](skills/vidyreel/SKILL.md)。两者可单独安装，使用同一套命令和项目格式。

AI 助手可以阅读 [AGENTS.md](AGENTS.md)（英文），了解怎么使用这个项目。

## 示例

每个示例是一个文件夹，里面是用户交给 VidyReel 的全部内容：一份简短的创意 `intent.md`，需要时再加剧本、照片和录音。文件夹里的 `README.md` 说明这个示例适合谁、怎么改成你自己的。同一组示例也有[英文版](examples/en/README.md)，故事不同。

| 示例 | 用途 | 参考文件 |
|---|---|---|
| [wedding-love-story](examples/zh-CN/wedding-love-story/README.md) | 婚礼上播放的恋爱故事 | 合影、地点照片、录音、旁白稿 |
| [proposal-film](examples/zh-CN/proposal-film/README.md) | 求婚短片 | 自拍、宠物照片、录音、旁白稿 |
| [grandparents-1978](examples/zh-CN/grandparents-1978/README.md) | 家庭历史，重现一段往事 | 一张多人老照片 |
| [my-life-story](examples/zh-CN/my-life-story/README.md) | 个人自传 | 两张不同年纪的照片、录音、旁白稿 |
| [remembering-grandma](examples/zh-CN/remembering-grandma/README.md) | 纪念亲人 | 一张照片、旁白稿 |
| [letter-to-18](examples/zh-CN/letter-to-18/README.md) | 给未来的信 | 一张照片、信的全文 |
| [birthday-song-for-mom](examples/zh-CN/birthday-song-for-mom/README.md) | 一首歌当礼物，只给想法 | 一张照片 |
| [new-year-greeting](examples/zh-CN/new-year-greeting/README.md) | 节日拜年，重复使用家人的照片 | 两张照片 |
| [bedtime-story-dragon](examples/zh-CN/bedtime-story-dragon/README.md) | 孩子当主角的睡前故事 | 一张孩子的画 |
| [short-drama-last-bus](examples/zh-CN/short-drama-last-bus/README.md) | 短剧 | 只有对白 |
| [kids-science-moon](examples/zh-CN/kids-science-moon/README.md) | 儿童科普 | 没有 |
| [small-shop-ad](examples/zh-CN/small-shop-ad/README.md) | 小店上新的短视频 | 一张产品照片 |
| [my-own-lyrics](examples/zh-CN/my-own-lyrics/README.md) | 音乐短片，歌词照自己写的唱 | 歌词 |
| [my-own-shot-list](examples/zh-CN/my-own-shot-list/README.md) | 照自己的分镜拍 | 分镜 |

示例里的人物、故事、照片和录音都是虚构的，由 AI 生成。查看[全部示例](examples/zh-CN/README.md)。

## 在本地开始

支持 macOS 或 Linux 和 Python 3.9 以上版本（含 3.9）。在仓库根目录执行以下命令。示例文件夹名 `my-first-film` 可自行更换，片名可以用中文。

```sh
VR="$PWD/skills/vidyreel-zh/scripts/vidyreel.py"
ROOT="$HOME/VidyReel"
python3 "$VR" setup "$ROOT"
python3 "$VR" new "$ROOT" my-first-film
```

请把创意写入 `films/my-first-film/intent.md`。例如，“小雨滴顺着荷叶滑进池塘，涟漪里映出一轮月亮。只听见雨声。”长剧本另存为单独文件。参阅[这部短片是做什么用的](skills/vidyreel-zh/references/purposes.md)、[工作目录与素材](skills/vidyreel-zh/references/workspace.md)和[短片创意指南](skills/vidyreel-zh/references/prompting.md)。

```sh
python3 "$VR" check "$ROOT" my-first-film
```

想把某个示例放进自己的工作目录试一试，可以这样复制并检查：

```sh
python3 tools/stage_example.py examples/zh-CN/kids-science-moon "$ROOT"
python3 "$VR" check "$ROOT" kids-science-moon
```

## 连接账号

本地检查不上传文件。要同步线上项目，请在[账号页面](https://vidyreel.com/account/api)创建项目密钥，确认私有下载目录后在自己的终端运行以下命令。

```sh
python3 "$VR" connect "$ROOT"
python3 "$VR" films "$ROOT"
```

只在隐藏输入提示中输入密钥，切勿发送到聊天中。密钥保存在 `~/.config/vidyreel/project-key`，也可通过密钥管理器配置 `VIDYREEL_API_KEY`。两个版本共用此凭据。连接后将同步项目与共享素材。用 ZIP 安装的版本可使用 GitHub CLI 检查和验证更新。详见[中文技能说明](skills/vidyreel-zh/SKILL.md)。

## 致谢

VidyReel 的后端由 MiniMax H3 视频模型和 MiniMax Music 3 提供支持。本技能介绍的画面风格参考了 [MiniMax-AI/MiniMax-H3](https://github.com/MiniMax-AI/MiniMax-H3/) 公开的风格技能。感谢 MiniMax 团队的分享。
