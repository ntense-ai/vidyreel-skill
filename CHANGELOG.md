# Changes

## 0.4.2

- The project and example READMEs explain how the skill helps draft film content and submits approved films from the AI assistant once the customer connects their account. The web dashboard is optional for this workflow.

中英文首页和示例说明了如何用技能准备短片内容，连接账号后由助手在你确认时提交制作。制作短片可以在助手里完成，网页控制台按需使用。

## 0.4.1

- The English and Simplified Chinese READMEs now open with an agent install prompt and show a 14-film sample gallery each. Every cover opens its example brief and files.

中英文首页新增可复制的安装提示和短片封面，每种语言各十四个示例。点击封面即可查看创意说明和素材。

## 0.4.0

- The skill now starts from what the film is for. A new guide, “What the film is for”, covers wedding love stories, proposals, family history, life stories, remembrance, letters to the future, songs as gifts, greetings, children's stories, short dramas, explainers and small-shop videos. It says what to ask for each one.
- Customers describe content and feeling. They are not asked for shots, timing, lyrics or music terms. A customer who has written their own lyrics, shot list or detailed prompt has that text kept unchanged.
- One ordinary photo is enough for a person, a pet or an object. A photo can hold several people, and the brief says which of them appear. Characters can also be described in words with no photo.
- A list of looks customers can ask for in their own words, such as 3D animation, papercraft and paper collage.
- Fourteen complete examples in English and fourteen in Chinese, each with a brief and its reference files. `tools/stage_example.py` copies one into a workspace.
- The local check adds a note when a brief or script names a video or music model. The check still passes.
- Install with `npx skills add https://github.com/ntense-ai/vidyreel-skill --skill vidyreel`.
- Credits: VidyReel's backend is powered by MiniMax H3 video and MiniMax Music 3.

技能现在先问清短片的用途。新增“这部短片是做什么用的”指南，覆盖婚礼恋爱故事、求婚、家庭历史、个人自传、纪念亲人、给未来的信、歌曲礼物、节日祝福、孩子的故事、短剧、科普和小店视频。用户只需要讲内容和感觉，不需要写分镜、节奏、歌词或音乐术语；用户自己写好的歌词、分镜或详细提示词会原样保留。一张普通照片就够了，合影里可以只选其中几个人，也可以完全不用照片。新增中英文各十四个完整示例，并支持用 `npx skills add` 安装。

## 0.3.0

- Install English (`vidyreel`) or Simplified Chinese (`vidyreel-zh`) independently. Each has its own instructions, guides and agent metadata. Both use the same commands and private workspace format.
- Updates keep the installed language and a separate backup for each edition. English installations retain the original archive name.
- The quick start now explains how to choose a project folder name.

新增可单独安装的简体中文技能，包含中文操作说明、创意示例和同步指南。更新时保留原语言版本和独立备份。两种版本都可以制作任意语言的短片。

## 0.2.0

Adds project key setup, automatic workspace sync, film submission, status and downloads, asset management and verified updates with approval.

## 0.1.0 — Offline preview, unreleased

- Organize reusable assets and create one local folder per film.
- Describe what to keep, borrow or change from each reference, with examples for dialogue, sound and visible text.
- Write and check a private intent with optional script and asset selections.
- List local films and shared files, report the installed version and return JSON for automation.
- Bundle only offline instructions and helpers. Account access, automatic sync and online creation remain design proposals.
