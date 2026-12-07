"""Check a local VidyReel intent without printing or transmitting its contents."""
import argparse
import os
import re
import stat
import sys
from pathlib import Path

LIMIT = 12_000
BACKEND = re.compile(
    r"minimax|(?<![a-z0-9])(?:h3|(?:r|t|i|fl|l)2va)(?![a-z0-9])|integrated_multimodal_description"
    r"|subject_definitions|retention_analysis|overall_soundscape|non_diegetic_music", re.I)
NOTE = ("{} names a video or music model or uses a model's prompt fields. "
        "Remove them unless the customer wrote those words.")


def notes(path):
    """Advise on wording without quoting the file. An unreadable file gives no advice."""
    try:
        flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
        with os.fdopen(os.open(path, flags), "rb") as stream:
            if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                return []
            text = stream.read(1 << 20).decode("utf-8", "ignore")
    except OSError:
        return []
    return [NOTE.format(path.name)] if BACKEND.search(text) else []


def check(path):
    if path.name != "intent.md":
        raise ValueError("Choose the file named intent.md.")
    if path.parent.is_symlink() or path.is_symlink() or not path.is_file():
        raise ValueError("Choose a regular intent.md file in a real film folder.")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    with os.fdopen(os.open(path, flags), "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError("Choose a regular intent.md file.")
        raw = stream.read(4 * LIMIT + 4)
    if len(raw) > 4 * LIMIT + 3:
        raise ValueError("Brief too long. Put the full script in script.md or script.txt.")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise ValueError("Save intent.md as UTF-8.") from None
    if not text.strip() or "\x00" in text:
        raise ValueError("Provide a nonblank brief without NUL characters.")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text):,} characters exceed {LIMIT:,}. Put the script in script.md or script.txt.")
    return len(text)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    path = parser.parse_args().path
    try:
        count = check(path)
    except (OSError, ValueError) as error:
        print(error if isinstance(error, ValueError) else "Cannot read intent.md.", file=sys.stderr)
        sys.exit(1)
    print(f"Valid intent.md ({count:,} of {LIMIT:,} characters).")
    for note in notes(path):
        print(f"Note: {note}")
