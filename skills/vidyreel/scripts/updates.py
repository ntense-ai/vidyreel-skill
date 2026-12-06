"""Verify an approved release independently of the customer's project key."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from zipfile import ZipFile

REPO = "ntense-ai/vidyreel-skill"


def gh(*args):
    env = {k: v for k, v in os.environ.items() if k != "VIDYREEL_API_KEY"}
    env.update(GH_HOST="github.com", GH_PROMPT_DISABLED="1")
    result = subprocess.run(["gh", *args], env=env, capture_output=True, timeout=120)
    if result.returncode:
        raise RuntimeError("GitHub release lookup or provenance verification failed.")
    return result.stdout


def release(skill, installed, approved=None):
    latest = json.loads(gh("release", "view", "--repo", REPO, "--json", "tagName"))["tagName"]
    if not re.fullmatch(r"v\d+\.\d+\.\d+", latest):
        raise ValueError("Unexpected release tag.")
    newer = tuple(map(int, latest[1:].split("."))) > tuple(map(int, installed.split(".")))
    if approved is None:
        return {"installed": installed, "latest": latest, "available": newer}
    if approved != latest or not newer:
        raise ValueError("Check the current release and approve its exact tag.")
    if skill.parent.name == "skills" and (skill.parent.parent / "tools/package.py").is_file() and (skill.parent.parent / ".git").exists():
        raise ValueError("Use the packaged installation for updates. The source checkout is preserved.")
    edition = skill.name
    if edition not in ("vidyreel", "vidyreel-zh"):
        raise ValueError("Keep the original skill directory name when updating.")
    backup = skill.with_name(f".{edition}-backup-{installed}")
    if backup.exists() or backup.is_symlink():
        raise ValueError("A backup already exists.")
    with tempfile.TemporaryDirectory(dir=skill.parent) as temp:
        archive = Path(temp) / f"{edition}-{latest[1:]}.zip"
        gh("release", "download", latest, "--repo", REPO, "--pattern", archive.name, "--dir", temp)
        gh("attestation", "verify", str(archive), "--repo", REPO, "--signer-workflow",
           REPO + "/.github/workflows/release.yml", "--source-ref", "refs/heads/main")
        new = Path(temp) / edition
        with ZipFile(archive) as bundle:
            if sum(i.file_size for i in bundle.infolist()) > 10*1024**2:
                raise ValueError("Unexpected release size.")
            for item in bundle.infolist():
                parts = item.filename.split("/")
                if (len(parts)<2 or parts[0]!=edition or any(p in ("", ".", "..") or "\\" in p for p in parts)
                        or item.external_attr >> 28 == 10):
                    raise ValueError("Unsafe release path.")
                target = Path(temp).joinpath(*parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as stream:
                    stream.write(bundle.read(item))
        header = (new / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1].splitlines()
        if (f"name: {edition}" not in header or f'  version: "{latest[1:]}"' not in header
                or not (new/"scripts/vidyreel.py").is_file()):
            raise ValueError("Release version or entry point mismatch.")
        skill.rename(backup)
        try:
            new.rename(skill)
        except BaseException:
            backup.rename(skill)
            raise
    return {"installed": latest, "backup": str(backup)}
