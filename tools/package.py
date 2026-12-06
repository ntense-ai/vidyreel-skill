"""Build the VidyReel skill from a fixed list of reviewed files."""
from pathlib import Path
import hashlib
import json
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/vidyreel"
FILES = ("SKILL.md", "agents/openai.yaml", "references/prompting.md",
         "references/workspace.md", "scripts/check_intent.py",
         "scripts/vidyreel.py", "scripts/workspace.py", "scripts/client.py", "scripts/updates.py",
         "references/api.md", "references/sync.md")


def build(dest):
    sources = {}
    for name in FILES:
        source = SKILL / name
        if source.resolve() != source or not source.is_file():
            raise ValueError(f"Missing or linked package input: {name}")
        sources[name] = source.read_bytes()
    header = sources["SKILL.md"].decode().split("---", 2)[1]
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', header, re.M)[1]
    for name, data in sources.items():
        if name.endswith(".md"):
            for ref in re.findall(r'\]\(([^)]+)\)', data.decode()):
                if not ref.startswith("https://") and str(Path(name).parent / ref) not in sources:
                    raise ValueError(f"Broken package link: {ref}")
    dest.mkdir(parents=True, exist_ok=True)
    archive = dest / f"vidyreel-{version}.zip"
    with zipfile.ZipFile(archive, "w") as out:
        for name, data in sorted(sources.items()):
            entry = zipfile.ZipInfo("vidyreel/" + name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            out.writestr(entry, data)
    manifest = {"name": "vidyreel", "version": version, "channel": "stable",
                "artifact": archive.name, "sha256": hashlib.sha256(archive.read_bytes()).hexdigest()}
    archive.with_suffix(".json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


if __name__ == "__main__":
    print(json.dumps(build(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist")))
