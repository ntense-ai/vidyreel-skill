"""Manage local and connected VidyReel films."""
import argparse
import json
import os
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
from check_intent import check, notes
from workspace import TYPES, project_path, safe, selection, setup

SKILL = Path(__file__).resolve().parents[1]


def version():
    header = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
    match = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', header, re.M)
    if not match:
        raise ValueError("Missing skill version.")
    return match[1]


def connected(args, root):
    from client import CONFIG, KEY, Workspace, credential, identifier, write
    cmd = args.command
    if cmd == "connect":
        setup(root)
    if cmd == "pause":
        workspace = Workspace(root, None)
        try:
            if not workspace.index.exists():
                raise ValueError("This workspace has no connection.")
            workspace.state["paused"] = True
            workspace.save()
            return {"paused": True}
        finally:
            workspace.lock.close()
    api, secret = credential(cmd == "connect")
    workspace = Workspace(root, api)
    try:
        me = workspace.bind()
        if secret:
            safe(CONFIG, True).mkdir(parents=True, exist_ok=True, mode=0o700)
            write(KEY, secret.encode())
        if cmd in ("resume", "connect"):
            workspace.state["paused"] = False
            workspace.save()
        if cmd in ("sync", "resume", "connect"):
            return {"account": me["accountId"], "sync": workspace.sync()}
        if cmd == "status":
            result = api("projects/" + identifier(args.id) + "/status")
        elif cmd == "download":
            result = workspace.download(args.id)
        elif cmd == "create":
            result = workspace.create(args.name, args.title or args.name[:60])
        elif cmd == "upload":
            result = {"id": workspace.upload(args.path)}
        elif cmd in ("delete-draft", "delete-asset"):
            uid = identifier(args.id)
            route = ("projects/" if cmd == "delete-draft" else "assets/") + uid
            api(route, "DELETE", revision=getattr(args, "revision", None))
            result = {"removed": uid}
        else:
            return workspace.sync()
        if not workspace.state.get("paused"):
            try:
                result["sync"] = workspace.sync()
            except (OSError, ValueError, RuntimeError):
                result["sync"] = "Refresh incomplete. Run sync again."
        return result
    finally:
        workspace.lock.close()


def run(args):
    cmd = args.command
    if cmd == "version":
        return {"version": version()}
    if cmd in ("check-update", "update"):
        from updates import release
        return release(SKILL, version(), getattr(args, "approve", None))
    root = args.root.expanduser().absolute()
    if root.resolve().is_relative_to(SKILL):
        raise ValueError("Choose a workspace outside the installed skill.")
    safe(root, True)
    if cmd not in ("setup", "new", "check", "assets", "films"):
        return connected(args, root)
    meta = safe(root / ".vidyreel", True)
    index = safe(meta / "index.json")
    if cmd != "check" and index.exists() and not json.loads(index.read_bytes()).get("paused"):
        try:
            report = connected(args, root)
            if any(report[k] for k in ("conflicts","edited","missing","removed","pending")):
                print(json.dumps(report), file=sys.stderr)
        except (OSError, ValueError, RuntimeError) as error:
            print(f"Offline copy. Refresh failed: {error}", file=sys.stderr)
    if cmd in ("setup", "new"):
        return {"path": str(setup(root, getattr(args, "name", None)))}
    if cmd == "check":
        folder = project_path(root, args.name)
        report = {"film": args.name, "characters": check(safe(folder / "intent.md")),
                  "assets": selection(root, args.name)}
        advice = [note for name in ("intent.md", "script.md", "script.txt")
                  if (folder / name).is_file() and not (folder / name).is_symlink()
                  for note in notes(folder / name)]
        if advice:
            report["notes"] = advice
        return report
    directory = safe(root / cmd, True)
    if not directory.is_dir():
        raise ValueError("Workspace missing. Run setup for this folder.")
    if cmd == "films":
        return {"films": sorted(p.name for p in directory.iterdir()
                                if not p.is_symlink() and p.is_dir() and not p.name.startswith("."))}
    paths = []
    def onerror(error):
        raise error
    for base, folders, files in os.walk(directory, onerror=onerror, followlinks=False):
        folders[:] = [f for f in folders if not f.startswith(".") and not (Path(base) / f).is_symlink()]
        for name in files:
            path = Path(base) / name
            if (not name.startswith(".") and name.casefold() != "intent.md"
                    and path.suffix[1:].lower() in TYPES and not path.is_symlink() and path.is_file()):
                paths.append(path.relative_to(root).as_posix())
    return {"assets": sorted(paths)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print a JSON result")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, help_text in [("setup", "Create or reuse a workspace"), ("new", "Create or reuse a film"),
                            ("films", "List local film folders"), ("assets", "List shared files"),
                            ("check", "Check the local brief and selections"), ("version", "Show installed version")]:
        sub = commands.add_parser(name, help=help_text)
        if name != "version":
            sub.add_argument("root", type=Path)
        if name in ("new", "check"):
            sub.add_argument("name")
    commands.add_parser("check-update")
    commands.add_parser("update").add_argument("--approve", required=True, metavar="vX.Y.Z")
    for name in ("connect", "sync", "pause", "resume", "create", "status", "upload", "download", "delete-draft", "delete-asset"):
        sub = commands.add_parser(name)
        sub.add_argument("root", type=Path)
        if name in ("status", "download", "delete-draft", "delete-asset"):
            sub.add_argument("id")
        if name == "delete-draft":
            sub.add_argument("revision", type=int)
        if name == "upload":
            sub.add_argument("path", type=Path)
        if name == "create":
            sub.add_argument("name")
            sub.add_argument("--title")
        if name in ("create","delete-draft","delete-asset","upload"):
            sub.add_argument("--confirm", action="store_true", required=True)
    args = parser.parse_args()
    try:
        result = run(args)
    except (KeyError, TypeError, AttributeError):
        message = "Unexpected response or workspace data. Check your skill version and sync again."
        print(json.dumps({"error": message}) if args.json else message, file=sys.stderr)
        return 1
    except (OSError, ValueError, RuntimeError) as exc:
        print(json.dumps({"error": str(exc)}) if args.json else str(exc), file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result))
    else:
        for key, value in result.items():
            if isinstance(value, list):
                print(f"{key} ({len(value)})")
                for item in value:
                    print("  " + json.dumps(item, ensure_ascii=False))
            else:
                print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
