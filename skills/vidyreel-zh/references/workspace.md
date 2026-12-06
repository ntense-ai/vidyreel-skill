# 工作目录与素材

用户可以说“帮我做一部《花园派对邀请函》，沿用《花园派对回顾》里的花园照片”。同一账号使用一个独立的工作目录。共享素材放在 `assets`，每部短片在 `films` 下各有一个文件夹。下面是添加素材和剧本后的例子。

```text
VidyReel/
├── assets/
│   ├── garden.jpg
│   └── piano.wav
└── films/
    ├── garden-party-invitation/
    │   ├── intent.md
    │   ├── assets.json
    │   ├── script.md
    │   └── downloads/
    └── garden-party-recap/
        ├── intent.md
        ├── assets.json
        └── downloads/
```

## 新建短片

在技能目录下运行以下命令。文件夹名使用 1 至 80 个小写英文字母、数字、连字符或下划线，以字母或数字开头。展示片名可以用中文，如《花园派对邀请函》。

```sh
python3 scripts/vidyreel.py setup ~/VidyReel
python3 scripts/vidyreel.py new ~/VidyReel garden-party-invitation
python3 scripts/vidyreel.py new ~/VidyReel garden-party-recap
```

`new` 会补齐缺失的目录、新建空白创意文件和空素材清单，重复执行会保留现有文件。照片、音频和剧本由用户提供。

## 选择素材

在邀请函的 `assets.json` 中，用照片指定场景，使用钢琴录音作为配乐，按剧本制作。

```json
[
  {"path":"assets/garden.jpg","use":"place"},
  {"path":"assets/piano.wav","use":"music"},
  {"path":"script.md","use":"script"}
]
```

回顾短片可以只参考照片的风格。

```json
[{"path":"assets/garden.jpg","use":"style"}]
```

共享文件路径相对于工作目录。单片剧本 `script.md` 或 `script.txt` 路径相对于该片目录。同一部片的所选文件名必须互不重复。纯文字创意用 `[]`，不要自动附上整个素材库。

| 类型 | 可选用途 |
|---|---|
| 通用 | 自动判断 `auto`（默认） |
| 图片 | 人物外观 `character`、场景 `place`、风格 `style`、标志或产品 `logo`、原样展示 `as_is` |
| 音频 | 配乐 `music`、音效 `sound`、氛围参考 `mood` |
| 文字 | 剧本 `script`、事实或笔记 `notes` |

取消选择时只修改该片清单。为单片修改共享文件时，另存为新文件名。删除共享素材前核实本地和线上引用，并取得用户确认。

## 检查

把创意写入 `intent.md`，需要时写明文件名。

```sh
python3 scripts/vidyreel.py check ~/VidyReel garden-party-invitation
```

检查涵盖文字、路径、名称、格式、用途、大小和数量，只输出所选路径，不打印创意全文。它不会上传、提交或删除任何内容，也不能证明素材内容或线上权限有效。`films ROOT` 和 `assets ROOT` 列出本地项目和支持的素材，忽略符号链接。已连接的目录可能先刷新。仅有本地文件夹不能证明线上已开始制作。
