# VidyReel for AI agents

English · [简体中文](README.zh-CN.md)

Choose [English](skills/vidyreel/SKILL.md) (`$vidyreel`) or [Simplified Chinese](skills/vidyreel-zh/SKILL.md) (`$vidyreel-zh`). Each folder is a complete skill. Both support films in any language. For packaged installation, extract the matching ZIP from [Releases](https://github.com/ntense-ai/vidyreel-skill/releases/latest) into your agent’s skills directory, keeping the folder name.

Plan, create and download private films. Keep one shared asset library and a folder for each film.

Tell Claude, Codex or Antigravity

> Install the English VidyReel skill at skills/vidyreel from https://github.com/ntense-ai/vidyreel-skill.git. Show me how to connect my account securely, sync my projects and make my first film.

The skill lives in [skills/vidyreel](skills/vidyreel/SKILL.md). Python 3.9+ on macOS or Linux supports local and connected workflows. Updates use the GitHub CLI. Online commands require the project API and a project key from [your account](https://vidyreel.com/account/api).

## Start from a checkout

Choose a folder name for your film. This example uses `my-first-film`. The display title can be different.

```sh
VR="$PWD/skills/vidyreel/scripts/vidyreel.py"
ROOT="$HOME/VidyReel"
python3 "$VR" setup "$ROOT"
python3 "$VR" new "$ROOT" my-first-film
```

Write the brief in `films/my-first-film/intent.md`. Keep longer scripts in a separate file. See the [workspace guide](skills/vidyreel/references/workspace.md) and [prompt guide](skills/vidyreel/references/prompting.md).

```sh
python3 "$VR" check "$ROOT" my-first-film
python3 "$VR" connect "$ROOT"
python3 "$VR" films "$ROOT"
```

Connect downloads the account’s projects and shared assets into the chosen folder. Enter the key only at the hidden terminal prompt or use VIDYREEL_API_KEY. The saved key is a private local file at `~/.config/vidyreel/project-key`. Revoke keys on the dashboard.

## Verify and package

Run `python3 -B -m unittest discover -s tests` and `python3 tools/package.py`. See [release checks](REVIEW.md).
