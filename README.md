# VidyReel for AI agents

English · [简体中文](README.zh-CN.md)

**Make a private film from a few photos, a voice note, a script or an idea.** The VidyReel skill helps your AI assistant write the brief and any script. Once your account is connected, the assistant can submit the film to VidyReel with your approval and download it when ready. The web dashboard is optional for making films.

[Browse the film samples](#film-samples) · [Download the skill](https://github.com/ntense-ai/vidyreel-skill/releases/latest)

## Install

Copy this into Claude, Codex, Antigravity or another AI agent that supports skills.

```text
Install the English VidyReel skill at skills/vidyreel from https://github.com/ntense-ai/vidyreel-skill.git. Help me make my first film. Show me the brief and wait for my approval before using the skill to submit the film.
```

<details>
<summary>CLI and ZIP installation</summary>

Use the [skills CLI](https://github.com/vercel-labs/skills) with Node.js 22.20 or later.

```bash
npx skills add https://github.com/ntense-ai/vidyreel-skill --skill vidyreel
```

Use `--skill vidyreel-zh` for Simplified Chinese. Add `-g` to install for all projects, or run `npx skills update` to update later. You can also extract the matching [release ZIP](https://github.com/ntense-ai/vidyreel-skill/releases/latest) into your agent’s skills directory. Keep the folder name.

</details>

## Film samples

Open a cover to see the film brief and any scripts or reference files. The covers are AI-generated concept art. Sample videos are planned.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/en/wedding-love-story/README.md"><img src="examples/en/wedding-love-story/cover.jpg" alt="" width="480"><br><strong>Wedding love story</strong></a><br>
      Turn the story of how you met into a film for your reception.
    </td>
    <td width="50%" valign="top">
      <a href="examples/en/proposal-film/README.md"><img src="examples/en/proposal-film/cover.jpg" alt="" width="480"><br><strong>A proposal film</strong></a><br>
      A surprise proposal with an animated cameo from a pet.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/en/grandparents-1978/README.md"><img src="examples/en/grandparents-1978/cover.jpg" alt="" width="480"><br><strong>Grandad and Nan, 1978</strong></a><br>
      Bring a family story to life from one old photo.
    </td>
    <td width="50%" valign="top">
      <a href="examples/en/my-life-story/README.md"><img src="examples/en/my-life-story/cover.jpg" alt="" width="480"><br><strong>My life story</strong></a><br>
      Tell the story of a working life in your own voice.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/en/remembering-grandma/README.md"><img src="examples/en/remembering-grandma/cover.jpg" alt="" width="480"><br><strong>Remembering Gran</strong></a><br>
      Remember someone through the ordinary things they loved.
    </td>
    <td width="50%" valign="top">
      <a href="examples/en/letter-to-18/README.md"><img src="examples/en/letter-to-18/cover.jpg" alt="" width="480"><br><strong>A letter to my daughter at eighteen</strong></a><br>
      Save a moment from today for her eighteenth birthday.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/en/birthday-song-for-mom/README.md"><img src="examples/en/birthday-song-for-mom/cover.jpg" alt="" width="480"><br><strong>A birthday song for Mum</strong></a><br>
      Turn a few favourite memories into a song for her.
    </td>
    <td width="50%" valign="top">
      <a href="examples/en/holiday-greeting/README.md"><img src="examples/en/holiday-greeting/cover.jpg" alt="" width="480"><br><strong>A family Christmas greeting</strong></a><br>
      Make a festive message with two family photos.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/en/bedtime-story-dragon/README.md"><img src="examples/en/bedtime-story-dragon/cover.jpg" alt="" width="480"><br><strong>Daisy and the little dragon</strong></a><br>
      Bring a child’s crayon drawing into their bedtime story.
    </td>
    <td width="50%" valign="top">
      <a href="examples/en/kids-science-moon/README.md"><img src="examples/en/kids-science-moon/cover.jpg" alt="" width="480"><br><strong>Why does the Moon change shape?</strong></a><br>
      Make a paper-cut science explainer from a question.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/en/short-drama-last-bus/README.md"><img src="examples/en/short-drama-last-bus/cover.jpg" alt="" width="480"><br><strong>The Last Bus</strong></a><br>
      Build a quiet rainy-night drama from a few lines of dialogue.
    </td>
    <td width="50%" valign="top">
      <a href="examples/en/small-shop-ad/README.md"><img src="examples/en/small-shop-ad/cover.jpg" alt="" width="480"><br><strong>New at the pottery shop</strong></a><br>
      Make a short product video from one photo.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/en/my-own-lyrics/README.md"><img src="examples/en/my-own-lyrics/cover.jpg" alt="" width="480"><br><strong>Back to Millbrook</strong></a><br>
      Make a music film with lyrics you wrote yourself.
    </td>
    <td width="50%" valign="top">
      <a href="examples/en/my-own-shot-list/README.md"><img src="examples/en/my-own-shot-list/cover.jpg" alt="" width="480"><br><strong>Last Day</strong></a><br>
      Turn your own shot list into a graduation keepsake.
    </td>
  </tr>
</table>

[Install VidyReel](#install) · [English example index](examples/en/README.md) · [Simplified Chinese samples](README.zh-CN.md#短片示例)

## Skill guide

Use `$vidyreel` for [English](skills/vidyreel/SKILL.md) or `$vidyreel-zh` for [Simplified Chinese](skills/vidyreel-zh/SKILL.md). Either edition can make films in any language. The skill runs on macOS or Linux with Python 3.9+. You can draft a film locally. To submit it, connect using a [VidyReel project key](https://vidyreel.com/account/api). See [AGENTS.md](AGENTS.md) for agent and maintainer instructions.

## Credits

VidyReel’s backend is powered by MiniMax H3 video and MiniMax Music 3. The looks this skill describes draw on the style skills published at [MiniMax-AI/MiniMax-H3](https://github.com/MiniMax-AI/MiniMax-H3/). Thank you to the MiniMax team for publishing them.
