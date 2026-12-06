"""Refresh the standalone Chinese skill from the canonical English helpers."""
from pathlib import Path
from package import FILES, ROOT

if __name__ == "__main__":
    for name in FILES:
        if name.startswith("scripts/"):
            source = ROOT / "skills/vidyreel" / name
            target = ROOT / "skills/vidyreel-zh" / name
            if source.resolve() != source or target.resolve() != target:
                raise ValueError(f"Refusing linked script: {name}")
            target.write_bytes(source.read_bytes())
