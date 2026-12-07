"""Build the VidyReel skill from a fixed list of reviewed files."""
from pathlib import Path
import hashlib
import json
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ("vidyreel", "vidyreel-zh")
FILES = ("SKILL.md", "agents/openai.yaml", "references/purposes.md", "references/prompting.md",
         "references/workspace.md", "scripts/check_intent.py",
         "scripts/vidyreel.py", "scripts/workspace.py", "scripts/client.py", "scripts/updates.py",
         "references/api.md", "references/sync.md")


def build(dest, edition):
    skill = ROOT / "skills" / edition
    sources = {}
    for name in FILES:
        source = skill / name
        if source.resolve() != source or not source.is_file():
            raise ValueError(f"Missing or linked package input: {name}")
        sources[name] = source.read_bytes()
    header = sources["SKILL.md"].decode().split("---", 2)[1]
    if f"name: {edition}" not in header.splitlines():
        raise ValueError(f"Wrong skill name for {edition}")
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', header, re.M)[1]
    for name, data in sources.items():
        if name.endswith(".md"):
            for ref in re.findall(r'\]\(([^)]+)\)', data.decode()):
                if not ref.startswith("https://") and str(Path(name).parent / ref) not in sources:
                    raise ValueError(f"Broken package link: {ref}")
    dest.mkdir(parents=True, exist_ok=True)
    archive = dest / f"{edition}-{version}.zip"
    with zipfile.ZipFile(archive, "w") as out:
        for name, data in sorted(sources.items()):
            entry = zipfile.ZipInfo(edition + "/" + name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            out.writestr(entry, data)
    manifest = {"name": edition, "version": version, "channel": "stable",
                "artifact": archive.name, "sha256": hashlib.sha256(archive.read_bytes()).hexdigest()}
    archive.with_suffix(".json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


if __name__ == "__main__":
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist"
    for name in FILES:
        if name.startswith("scripts/"):
            if len({(ROOT / "skills" / edition / name).read_bytes() for edition in EDITIONS}) != 1:
                raise ValueError(f"Shared script mismatch: {name}. Run python3 tools/sync_scripts.py")
    releases = [build(dest, edition) for edition in EDITIONS]
    if len({item["version"] for item in releases}) != 1:
        raise ValueError("Skill versions differ.")
    print(json.dumps(releases))
