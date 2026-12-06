# VidyReel for AI agents

Plan, create and download private films. Keep one shared asset library and a folder for each film.

Tell Claude, Codex or Antigravity

> Install the VidyReel skill from https://github.com/ntense-ai/vidyreel-skill.git. Show me how to connect my account securely, sync my projects and make my first film.

The skill lives in [skills/vidyreel](skills/vidyreel/SKILL.md). Python 3.9+ on macOS or Linux supports local and connected workflows. Updates use the GitHub CLI. Online commands require the project API and a project key from [your account](https://vidyreel.com/account/api).

## Start from a checkout

```sh
VR="$PWD/skills/vidyreel/scripts/vidyreel.py"
ROOT="$HOME/VidyReel"
python3 "$VR" setup "$ROOT"
python3 "$VR" new "$ROOT" garden-invite
```

Write the brief in `films/garden-invite/intent.md`. Keep longer scripts in a separate file. See the [workspace guide](skills/vidyreel/references/workspace.md) and [prompt guide](skills/vidyreel/references/prompting.md).

```sh
python3 "$VR" check "$ROOT" garden-invite
python3 "$VR" connect "$ROOT"
python3 "$VR" films "$ROOT"
```

Connect downloads the account’s projects and shared assets into the chosen folder. Enter the key only at the hidden terminal prompt or use VIDYREEL_API_KEY. The saved key is a private local file at `~/.config/vidyreel/project-key`. Revoke keys on the dashboard.

## Verify and package

Run `python3 -B -m unittest discover -s tests` and `python3 tools/package.py`. See [release checks](REVIEW.md).
