# VidyReel 中文版

[English](README.md) · 简体中文

把一句想法、照片、录音或剧本变成短片。用中文讨论创意，也可以指定其他语言的旁白、对白和字幕。

## 安装

向支持技能的助手发送这段话。

> 请从 https://github.com/ntense-ai/vidyreel-skill.git 安装 skills/vidyreel-zh 目录中的中文技能，帮我创建第一部短片。先在本地写创意，等我确认后再开始制作。

也可从[最新发行版](https://github.com/ntense-ai/vidyreel-skill/releases/latest)下载 `vidyreel-zh-版本号.zip`，解压到助手的技能目录。保留 `vidyreel-zh` 文件夹名。用 `$vidyreel-zh` 指定中文版，用 `$vidyreel` 指定[英文版](skills/vidyreel/SKILL.md)。两者可单独安装，使用同一套命令和项目格式。

## 在本地开始

支持 macOS 或 Linux 和 Python 3.9 以上版本（含 3.9）。在仓库根目录执行以下命令。示例文件夹名 `my-first-film` 可自行更换，片名可以用中文。

```sh
VR="$PWD/skills/vidyreel-zh/scripts/vidyreel.py"
ROOT="$HOME/VidyReel"
python3 "$VR" setup "$ROOT"
python3 "$VR" new "$ROOT" my-first-film
```

请把创意写入 `films/my-first-film/intent.md`。例如，“小雨滴顺着荷叶滑进池塘，涟漪里映出一轮月亮。只听见雨声。”长剧本另存为单独文件。参阅[工作目录与素材](skills/vidyreel-zh/references/workspace.md)和[短片创意指南](skills/vidyreel-zh/references/prompting.md)。

```sh
python3 "$VR" check "$ROOT" my-first-film
```

## 连接账号

本地检查不上传文件。要同步线上项目，请在[账号页面](https://vidyreel.com/account/api)创建项目密钥，确认私有下载目录后在自己的终端运行以下命令。

```sh
python3 "$VR" connect "$ROOT"
python3 "$VR" films "$ROOT"
```

只在隐藏输入提示中输入密钥，切勿发送到聊天中。密钥保存在 `~/.config/vidyreel/project-key`，也可通过密钥管理器配置 `VIDYREEL_API_KEY`。两个版本共用此凭据。连接后将同步项目与共享素材。打包安装的版本可使用 GitHub CLI 检查和验证更新。详见[中文技能说明](skills/vidyreel-zh/SKILL.md)。
