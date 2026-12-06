"""Check a local VidyReel intent without printing or transmitting its contents."""
import argparse
import os
import stat
import sys
from pathlib import Path

LIMIT = 12_000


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
    try:
        count = check(parser.parse_args().path)
    except (OSError, ValueError) as error:
        print(error if isinstance(error, ValueError) else "Cannot read intent.md.", file=sys.stderr)
        sys.exit(1)
    print(f"Valid intent.md ({count:,} of {LIMIT:,} characters).")
