"""Create and inspect a local VidyReel workspace. No network or credentials."""
import json
import re
from pathlib import Path



def safe(path, directory=False):
    if path.is_symlink() or (path.exists() and not (path.is_dir() if directory else path.is_file())):
        raise ValueError(f"Expected a regular {'directory' if directory else 'file'} at {path}")
    return path


def project_path(root, name):
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,79}", name):
        raise ValueError("Use a short project name such as my-first-film (lowercase letters, numbers, - or _).")
    return safe(safe(root / "films", True) / name, True)


def setup(root, name=None):
    safe(root, True).mkdir(parents=True, exist_ok=True)
    for folder in ("assets", "films"):
        safe(root / folder, True).mkdir(exist_ok=True)
    if name is None:
        return root
    project = project_path(root, name)
    project.mkdir(exist_ok=True)
    safe(project / "downloads", True).mkdir(exist_ok=True)
    for filename in ("intent.md", "assets.json"):
        target = safe(project / filename)
        if not target.exists():
            with target.open("x", encoding="utf-8") as stream:
                if filename == "assets.json":
                    stream.write("[]\n")
    return project


USES = {
    "image": {"auto", "character", "place", "style", "logo", "as_is"},
    "audio": {"auto", "music", "sound", "mood"},
    "text": {"auto", "script", "notes"},
}
TYPES = {ext: kind for kind, extensions in {
    "image": "png jpg jpeg webp", "audio": "mp3 wav m4a aac ogg oga webm", "text": "md txt"
}.items() for ext in extensions.split()}


def selection(root, name):
    project = project_path(safe(root, True), name)
    choices = json.loads(safe(project / "assets.json").read_text(encoding="utf-8-sig"))
    if not isinstance(choices, list) or len(choices) > 20:
        raise ValueError("Use an array of at most 20 selections.")
    selected, names, total = [], set(), 0
    for item in choices:
        if not isinstance(item, dict) or set(item) - {"path", "use"} or not isinstance(item.get("path"), str):
            raise ValueError("Each selection needs a path and an optional use.")
        entry = item["path"]
        parts = entry.split("/")
        if entry in ("script.md", "script.txt"):
            source = project
        elif len(parts) > 1 and parts[0] == "assets":
            source = root
        else:
            raise ValueError("Select a shared assets/ path or this film's script.md or script.txt.")
        if any(p in ("", ".", "..") or '\\' in p or ":" in p or not p.isprintable() for p in parts):
            raise ValueError("Invalid asset path.")
        for part in parts[:-1]:
            source = safe(source / part, True)
        path = safe(source / parts[-1])
        if not path.is_file():
            raise ValueError(f"Missing asset: {entry}")
        key = path.name.casefold()
        if key == "intent.md" or key in names:
            raise ValueError(f"Reserved or duplicate asset filename: {entry}")
        kind = TYPES.get(path.suffix[1:].lower())
        use = item.get("use", "auto")
        if not kind or not isinstance(use, str) or use not in USES[kind]:
            raise ValueError(f"Unsupported file or use for {entry}")
        size = path.stat().st_size
        total += size
        if not 0 < size <= 25 * 1024**2 or total > 100 * 1024**2:
            raise ValueError(f"Check file size and film total at {entry}")
        names.add(key)
        selected.append(f"{entry} ({use})")
    return selected


if __name__ == "__main__":
    # Preserve the original helper's init/new/check commands.
    import sys
    from vidyreel import main
    if sys.argv[1:2] == ["init"]:
        sys.argv[1] = "setup"
    sys.exit(main())
