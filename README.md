# VidyReel for AI agents

English · [简体中文](README.zh-CN.md)

Turn an idea, a few photos, a recording or a script into a private film. You say what the film is for, who is in it and how it should feel. VidyReel works out the scenes, the timing, the lyrics and the music. Keep one shared asset library and a folder for each film.

## Install

Tell Claude, Codex, Antigravity or other AI agents:

```text
Install the English VidyReel skill at skills/vidyreel from https://github.com/ntense-ai/vidyreel-skill.git. Show me how to connect my account securely, sync my projects and make my first film.
```

Or install it with the [skills CLI](https://github.com/vercel-labs/skills), which needs Node.js 22.20 or later:

```bash
npx skills add https://github.com/ntense-ai/vidyreel-skill --skill vidyreel
```

For the Simplified Chinese edition:

```bash
npx skills add https://github.com/ntense-ai/vidyreel-skill --skill vidyreel-zh
```

The CLI asks which agents to install the skill for. It installs into the current project by default. Add `-g` to make the skill available in every project. Run `npx skills update` later to get a new version.

You can also extract the matching ZIP from [Releases](https://github.com/ntense-ai/vidyreel-skill/releases/latest) into your agent’s skills directory, keeping the folder name.

Choose [English](skills/vidyreel/SKILL.md) (`$vidyreel`) or [Simplified Chinese](skills/vidyreel-zh/SKILL.md) (`$vidyreel-zh`). Each folder is a complete skill. Both support films in any language.

Python 3.9+ on macOS or Linux supports local and connected workflows. Updates of a ZIP installation use the GitHub CLI. Online commands require the project API and a project key from [your account](https://vidyreel.com/account/api).

## Examples

Each example is one folder with everything a customer gives VidyReel: a short brief in `intent.md` and, where the film needs them, a script, photos and a recording. The `README.md` in each folder explains who the example is for and how to make it your own. The same set is available [in Chinese](examples/zh-CN/README.md), with its own stories.

| Example | What the film is for | Reference files |
|---|---|---|
| [wedding-love-story](examples/en/wedding-love-story/README.md) | A love story to play at a wedding | Photo of the couple, photo of a place, voice recording, narration |
| [proposal-film](examples/en/proposal-film/README.md) | A proposal | Selfie, photo of a pet, voice recording, narration |
| [grandparents-1978](examples/en/grandparents-1978/README.md) | Family history, a recreated memory | One old group photo |
| [my-life-story](examples/en/my-life-story/README.md) | A life story | Two photos at different ages, voice recording, narration |
| [remembering-grandma](examples/en/remembering-grandma/README.md) | Remembering someone who has died | One photo, narration |
| [letter-to-18](examples/en/letter-to-18/README.md) | A letter to the future | One photo, the letter |
| [birthday-song-for-mom](examples/en/birthday-song-for-mom/README.md) | A song as a gift, from an idea only | One photo |
| [holiday-greeting](examples/en/holiday-greeting/README.md) | A holiday greeting that reuses family photos | Two photos |
| [bedtime-story-dragon](examples/en/bedtime-story-dragon/README.md) | A bedtime story with the child as the hero | A child's drawing |
| [short-drama-last-bus](examples/en/short-drama-last-bus/README.md) | A short drama | Dialogue only |
| [kids-science-moon](examples/en/kids-science-moon/README.md) | A science explainer for children | None |
| [small-shop-ad](examples/en/small-shop-ad/README.md) | A short video for a small shop | One product photo |
| [my-own-lyrics](examples/en/my-own-lyrics/README.md) | A music film that sings your own lyrics | Lyrics |
| [my-own-shot-list](examples/en/my-own-shot-list/README.md) | A film that follows your own shot list | Shot list |

The people, stories, photos and recordings in the examples are fictional and AI-generated. See [all examples](examples/en/README.md).

## Start from a checkout

Choose a folder name for your film. This example uses `my-first-film`. The display title can be different.

```sh
VR="$PWD/skills/vidyreel/scripts/vidyreel.py"
ROOT="$HOME/VidyReel"
python3 "$VR" setup "$ROOT"
python3 "$VR" new "$ROOT" my-first-film
```

Write the brief in `films/my-first-film/intent.md`. Keep longer scripts in a separate file. See [what the film is for](skills/vidyreel/references/purposes.md), the [workspace guide](skills/vidyreel/references/workspace.md) and the [brief guide](skills/vidyreel/references/prompting.md).

```sh
python3 "$VR" check "$ROOT" my-first-film
python3 "$VR" connect "$ROOT"
python3 "$VR" films "$ROOT"
```

Connect downloads the account’s projects and shared assets into the chosen folder. Enter the key only at the hidden terminal prompt or use VIDYREEL_API_KEY. The saved key is a private local file at `~/.config/vidyreel/project-key`. Revoke keys on the dashboard.

To try an example as a film in your own workspace, copy it in and check it:

```sh
python3 tools/stage_example.py examples/en/kids-science-moon "$ROOT"
python3 "$VR" check "$ROOT" kids-science-moon
```

## Verify, package and release

Run `python3 -B -m unittest discover -s tests` and `python3 tools/package.py`.

For maintainers:

- The English scripts are the source. After editing them, run `python3 -B tools/sync_scripts.py` so the Chinese skill folder works on its own. Review both language guides together when commands or permissions change.
- Every folder under `examples/en` and `examples/zh-CN` must pass `tests/test_examples.py`. Keep the people and stories fictional and say so in each example. The examples are the reference answers for the [agent checks](evals/README.md).
- To release, run the “Build signed release candidate” workflow from main. Verify the attestation of both ZIP files, then attach both ZIP files and both JSON manifests to a GitHub release with a v-prefixed version tag.
- After publishing, check the new version from a packaged installation with `check-update`. An unapproved version, a changed archive or a missing attestation must leave the existing installation intact.

## Credits

VidyReel’s backend is powered by MiniMax H3 video and MiniMax Music 3. The looks this skill describes draw on the style skills published at [MiniMax-AI/MiniMax-H3](https://github.com/MiniMax-AI/MiniMax-H3/). Thank you to the MiniMax team for publishing them.
