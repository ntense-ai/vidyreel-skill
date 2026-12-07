"""Copy one example into a VidyReel workspace as a film that is ready to check."""
import json
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
ROW = re.compile(r"^\| \[([^\]]+)\]\(\1\) \|.*`([a-z_]+)` \|$")


def uses(example):
    """Read each reference file and its use from the table in the example's README.md."""
    rows = [ROW.match(line) for line in (example / "README.md").read_text(encoding="utf-8").splitlines()]
    return [match.groups() for match in rows if match]


def stage(example, workspace, film=None):
    sys.path.insert(0, str(ROOT / "skills/vidyreel/scripts"))
    from workspace import setup
    film = film or example.name
    folder = setup(workspace, film)
    selected = []
    for name, use in uses(example):
        if name in ("script.md", "script.txt"):
            shutil.copyfile(example / name, folder / name)
            selected.append({"path": name, "use": use})
        else:
            shared = workspace / "assets" / film
            shared.mkdir(exist_ok=True)
            shutil.copyfile(example / name, shared / name)
            selected.append({"path": f"assets/{film}/{name}", "use": use})
    shutil.copyfile(example / "intent.md", folder / "intent.md")
    (folder / "assets.json").write_text(json.dumps(selected, indent=2) + "\n", encoding="utf-8")
    return folder


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit("Usage: python3 tools/stage_example.py EXAMPLE_FOLDER WORKSPACE [FILM_NAME]")
    print(stage(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), *sys.argv[3:]))
