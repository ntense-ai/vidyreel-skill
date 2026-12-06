# Your VidyReel workspace

Ask the skill to “start a film called Garden party invitation and use the same garden photo as Garden party recap”. The skill keeps the picture in Assets and adds it to the new film's selection. You can write the whole idea in plain language.

Use one workspace per account outside the skill installation. The two top-level folders match the dashboard's **Assets** and **My films**. Here is a populated example.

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

Connected workspaces refresh dashboard films automatically when opened. Local workspaces stay offline until connected.

## New film

Run from the skill directory with Python 3.9 or later. Use a short folder name in lowercase letters, digits, hyphens and underscores. The display title can be different.

```sh
python3 scripts/vidyreel.py setup ~/VidyReel
python3 scripts/vidyreel.py new ~/VidyReel garden-party-invitation
python3 scripts/vidyreel.py new ~/VidyReel garden-party-recap
```

The first command is optional. New film creates missing folders, a blank intent and an empty selection. Repeating it preserves existing files. The example pictures, recordings and optional script are supplied by the customer.

## Assets and “Use it as”

Choose the files first or skip this step. Keep reusable pictures, audio and text under the shared assets folder. Subfolders are fine. A script specific to one film can also live next to its intent as script.md or script.txt. The skill maintains each film's assets.json from the customer's choices. An empty list `[]` means a text-only film. Never attach the entire library.

For Garden party invitation the selection might be

```json
[
  {"path":"assets/garden.jpg","use":"place"},
  {"path":"assets/piano.wav","use":"music"},
  {"path":"script.md","use":"script"}
]
```

For Garden party recap the same picture could guide the style

```json
[{"path":"assets/garden.jpg","use":"style"}]
```

Shared paths start at the workspace root. The optional script path starts in the film folder. Use a distinct filename for every selection within a film. The skill translates the customer's words using the dashboard choices below.

| Kind | Use it as |
|---|---|
| Any | Let VidyReel decide (`auto`, the default) |
| Image | Character look (`character`), Place or background (`place`), Style to follow (`style`), Logo or product (`logo`), Show it as it is (`as_is`) |
| Audio | Music to use (`music`), Sound to use (`sound`), Mood to follow (`mood`) |
| Text | Script to follow (`script`), Facts and notes (`notes`) |

Remove a selection by editing only that film's list. Preserve the shared file and other films. When changing a file for one film, give the changed copy a new name. Check local references and the dashboard's current usage before any requested library deletion. A file that appears unused locally may be in another online film.

## Check the local film

Write the free-form brief in intent.md. Mention the selected filenames where useful. Run the check before sharing your brief.

```sh
python3 scripts/vidyreel.py check ~/VidyReel garden-party-invitation
```

The check reads the brief and validates paths, names, file types, uses, sizes and counts locally. It prints selected paths without the brief. It cannot certify file contents or online permissions. It never uploads, submits or deletes anything.

Use `films ROOT` and `assets ROOT` to inspect local folders and supported shared files. The listings exclude symbolic links. A local folder does not imply that a film exists online. Leave downloaded copies inside the associated film folder. Keep the same folder throughout the project.
