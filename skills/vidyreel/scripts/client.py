"""Owner-bound workspace and fixed-origin VidyReel client."""
import fcntl
import getpass
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

from check_intent import check
from workspace import TYPES, project_path, safe, selection, setup

BASE = "https://vidyreel.com/api/v1/"
CONFIG = Path.home() / ".config/vidyreel"
KEY = CONFIG / "project-key"
digest = lambda data: hashlib.sha256(data).hexdigest()


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", value):
        raise ValueError("Invalid remote ID.")
    return value


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class APIError(RuntimeError):
    def __init__(self, status, code):
        self.status = status
        super().__init__(f"VidyReel returned {status} ({code}).")


class API:
    def __init__(self, token):
        if not re.fullmatch(r"vrp_[a-f0-9]{64}", token):
            raise ValueError("Set VIDYREEL_API_KEY or run connect in a private terminal.")
        self.token = token

    def __call__(self, route, method="GET", body=None, key=None, revision=None, output=None):
        if not re.fullmatch(r"[a-z0-9/-]+(?:\?cursor=[a-zA-Z0-9._%~-]+)?", route):
            raise ValueError("Invalid API path.")
        headers = {"Authorization": "Bearer " + self.token}
        if key:
            headers["Idempotency-Key"] = identifier(key)
        if revision is not None:
            headers["If-Match"] = f'"{int(revision)}"'
        if isinstance(body, bytes):
            headers["Content-Type"] = "application/octet-stream"
        elif body is not None:
            body = json.dumps(body, ensure_ascii=False).encode()
            headers["Content-Type"] = "application/json"
        request = urllib.request.Request(BASE + route, method=method, headers=headers, data=body)
        for attempt in range(3):
            try:
                with urllib.request.build_opener(NoRedirect()).open(request, timeout=90) as response:
                    if output is not None:
                        if response.status != 200 or response.headers.get_content_type() != "video/mp4":
                            raise ValueError("Unexpected film response.")
                        sha = hashlib.sha256()
                        while True:
                            chunk = response.read(1024**2)
                            if not chunk:
                                break
                            output.write(chunk)
                            sha.update(chunk)
                        expected = response.headers.get("ETag", "").strip('"')
                        if not output.tell() or output.tell() != int(response.headers.get("Content-Length", output.tell())) or (
                                expected and expected != sha.hexdigest()):
                            raise ValueError("Incomplete film download.")
                        return
                    data = response.read(26 * 1024**2)
                    if route.endswith("/content") and method == "GET":
                        return data
                    return json.loads(data) if data else {}
            except urllib.error.HTTPError as error:
                if method == "GET" and attempt < 2 and error.code in (429, 503):
                    delay = error.headers.get("Retry-After", str(2**attempt))
                    if delay.isdigit() and int(delay) <= 10:
                        time.sleep(int(delay))
                        continue
                try:
                    code = json.loads(error.read(2048))["error"]["code"]
                    if not re.fullmatch(r"[a-z_]{1,60}", code):
                        raise ValueError()
                except (ValueError, KeyError, TypeError):
                    code = "request_failed"
                raise APIError(error.code, code) from None


def write(path, data, before=None):
    safe(path)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    try:
        if before is not None and before() is False:
            raise ValueError("File changed while syncing. Run sync again.")
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def encoded(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()


def credential(connect):
    value = os.environ.get("VIDYREEL_API_KEY")
    if value:
        return API(value), None
    if connect:
        if not os.isatty(0):
            raise ValueError("Run connect yourself in a private terminal, or use VIDYREEL_API_KEY.")
        value = getpass.getpass("VidyReel project key (hidden): ")
        return API(value), value
    if not safe(KEY).exists() or KEY.stat().st_mode & 0o077:
        raise ValueError("Use connect in a private terminal or set VIDYREEL_API_KEY.")
    return API(KEY.read_text().strip()), None


class Workspace:
    def __init__(self, root, api):
        self.root, self.api = root, api
        self.meta = safe(root / ".vidyreel", True)
        self.meta.mkdir(mode=0o700, exist_ok=True)
        self.lock = safe(self.meta / "lock").open("a")
        fcntl.flock(self.lock, fcntl.LOCK_EX)
        self.index = safe(self.meta / "index.json")
        self.state = json.loads(self.index.read_bytes()) if self.index.exists() else {
            "assets": {}, "projects": {}, "hashes": {}, "pending": {}, "removed": []}
        self.report = {"updated": [], "conflicts": [], "edited": [], "missing": [], "removed": [], "pending": []}

    def bind(self):
        me = self.api("me")
        if self.state.setdefault("account", me["accountId"]) != me["accountId"]:
            raise ValueError("This folder belongs to another account. Choose a different workspace.")
        self.save()
        return me

    def save(self):
        write(self.index, encoded(self.state))

    def reconcile(self, path, data):
        key = path.relative_to(self.root).as_posix()
        def local():
            return digest(path.read_bytes()) if safe(path).exists() else None
        current, remote = local(), digest(data)
        previous = self.state["hashes"].get(key)
        if current == remote:
            self.state["hashes"][key] = remote
            return
        if current is None and previous:
            self.report["missing"].append(key)
            return
        if current != previous:
            if remote == previous:
                self.report["edited"].append(key)
                return
            folder = safe(self.meta / "conflicts", True)
            folder.mkdir(mode=0o700, exist_ok=True)
            copy = folder / (digest(key.encode())[:12] + "-" + remote + path.suffix)
            write(copy, data)
            self.report["conflicts"].append([key, str(copy)])
            return
        write(path, data, lambda: local() == current)
        self.state["hashes"][key] = remote
        self.report["updated"].append(key)

    def asset(self, item):
        uid = identifier(item["id"])
        if item["state"] != "ready":
            self.report["pending"].append(uid)
            return None
        name = item["name"]
        original = name
        extension = Path(name).suffix[1:].lower()
        if extension not in TYPES:
            raise ValueError("Unsupported remote asset type.")
        if (Path(name).name != name or name.casefold() == "intent.md" or name.startswith(".")
                or ":" in name or "\\" in name or not name.isprintable() or len(name.encode()) > 240):
            name = uid + "." + extension
        previous = self.state["assets"].get(uid)
        folder = safe(self.root / "assets", True)
        if previous:
            rel = Path(previous["path"])
            if rel.is_absolute() or ".." in rel.parts or rel.parts[0] != "assets":
                raise ValueError("Invalid local asset mapping.")
            for part in rel.parts[1:-1]:
                folder = safe(folder / part, True)
            path = safe(folder / rel.name)
        else:
            path = safe(folder / name)
            if path.exists() and digest(path.read_bytes()) != item["sha256"]:
                folder = safe(folder / uid, True)
                folder.mkdir(exist_ok=True)
                path = safe(folder / name)
        rel = path.relative_to(self.root).as_posix()
        if path.exists() and digest(path.read_bytes()) == item["sha256"]:
            self.state["hashes"][rel] = item["sha256"]
        else:
            data = self.api(f"assets/{uid}/content")
            if len(data) != item["bytes"] or digest(data) != item["sha256"]:
                raise ValueError("Asset verification failed.")
            self.reconcile(path, data)
        self.state["assets"][uid] = {"path": rel, "name": original, "sha256": item["sha256"]}
        return rel

    def film(self, item):
        uid = identifier(item["id"])
        slug = self.state["projects"].setdefault(uid, "film-" + uid)
        folder = project_path(self.root, slug)
        folder.mkdir(exist_ok=True)
        safe(folder / "downloads", True).mkdir(exist_ok=True)
        selected = []
        waiting = False
        for ref in item["assets"]:
            aid = identifier(ref["id"])
            asset = self.state["assets"].get(aid)
            rel = asset["path"] if asset else self.asset(self.api("assets/" + aid))
            if rel:
                if (rel.endswith(("/script.md", "/script.txt")) and
                        uid in self.state.get("submitted", [])):
                    local_script = safe(folder / Path(rel).name)
                    if local_script.exists() and digest(local_script.read_bytes()) == self.state["assets"][aid]["sha256"]:
                        rel = local_script.name
                selected.append({"path": rel, "use": ref["use"]})
            else:
                waiting = True
        if item.get("intent") is not None:
            self.reconcile(folder / "intent.md", item["intent"].encode())
        links = safe(folder / "assets.json")
        if not waiting:
            if links.exists() and links.stat().st_size < 65536:
                try:
                    local = json.loads(links.read_bytes())
                    if isinstance(local, list) and all(isinstance(x, dict) for x in local) and [
                            {"use": "auto", **x} for x in local] == selected:
                        self.state["hashes"][links.relative_to(self.root).as_posix()] = digest(links.read_bytes())
                except ValueError:
                    pass
            self.reconcile(links, encoded(selected))
        self.reconcile(folder / "film.json", encoded({k: item[k] for k in
            ("id", "title", "status", "revision", "mediaAvailable")}))
        for index, prompt in enumerate(item.get("updates", []), 1):
            updates = safe(folder / "updates", True)
            updates.mkdir(exist_ok=True)
            self.reconcile(updates / f"{index}.md", prompt.encode())
        return folder

    def sync(self):
        cursor = self.state.get("cursor")
        while True:
            try:
                page = self.api("sync" + ("?cursor=" + urllib.parse.quote(cursor, safe="") if cursor else ""))
            except APIError as error:
                if error.status != 410 or not cursor:
                    raise
                cursor = None
                continue
            for change in sorted(page["changes"], key=lambda x: x["type"]):
                uid = identifier(change["id"])
                group = change["type"] + "s"
                if change["action"] == "removed":
                    if uid not in self.state["removed"]:
                        self.state["removed"].append(uid)
                    self.report["removed"].append(uid)
                elif group == "assets":
                    self.asset(self.api("assets/" + uid))
                elif group == "projects":
                    self.film(self.api("projects/" + uid))
                self.save()
            cursor = page["nextCursor"]
            self.state["cursor"] = cursor or page["checkpoint"]
            self.save()
            if not cursor:
                break
        self.state["lastSync"] = int(time.time())
        self.save()
        return self.report

    def post(self, route, body, name):
        pending = self.state["pending"]
        fingerprint = digest(encoded([route, body, name]))
        key = "film:" + name if route == "projects" else fingerprint
        entry = pending.setdefault(key, {"fingerprint": fingerprint, "request": str(uuid.uuid4())})
        if entry["fingerprint"] != fingerprint:
            raise ValueError("A previous submission for this folder is unresolved. Check your films and retry the original request before making changes.")
        request = entry["request"]
        self.save()
        try:
            result = self.api(route, "POST", body, key=request)
        except APIError as error:
            if 400 <= error.status < 500 and error.status not in (408, 429):
                pending.pop(key)
                self.save()
            raise
        pending.pop(key)
        return result

    def upload(self, path):
        if (path.name.casefold() == "intent.md" or path.suffix[1:].lower() not in TYPES
                or not 0 < safe(path).stat().st_size <= 25*1024**2):
            raise ValueError("Choose a supported asset up to 25 MiB.")
        data = path.read_bytes()
        if not 0 < len(data) <= 25*1024**2:
            raise ValueError("Choose a supported asset up to 25 MiB.")
        file = {"name": path.name, "bytes": len(data), "sha256": digest(data)}
        item = self.post("assets", file, path.name)
        uid = identifier(item["id"])
        if item["state"] != "ready":
            self.api(f"assets/{uid}/content", "PUT", data)
        if path.parent == self.root / "assets":
            rel = path.relative_to(self.root).as_posix()
            self.state["assets"][uid] = {"path": rel, "name": path.name, "sha256": file["sha256"]}
            self.state["hashes"][rel] = file["sha256"]
        self.save()
        return uid

    def create(self, name, title):
        folder = project_path(self.root, name)
        if name in self.state["projects"].values():
            raise ValueError("This folder is already linked. Use a new folder for a new film.")
        check(folder / "intent.md")
        selection(self.root, name)
        refs = []
        for entry in json.loads((folder / "assets.json").read_text(encoding="utf-8-sig")):
            rel = entry["path"]
            path = (self.root if rel.startswith("assets/") else folder) / rel
            refs.append({"id": self.upload(path), "use": entry.get("use", "auto")})
        body = {"intent": (folder / "intent.md").read_bytes().decode("utf-8-sig"), "title": title, "assets": refs}
        result = self.post("projects", body, name)
        self.state["projects"][identifier(result["id"])] = name
        self.state.setdefault("submitted", []).append(result["id"])
        self.save()
        return result

    def download(self, uid):
        item = self.api("projects/" + identifier(uid))
        if not item["mediaAvailable"]:
            raise ValueError("This film is not ready.")
        folder = self.film(item)
        target = safe(folder / "downloads" / ("film-" + str(int(item["revision"])) + ".mp4"))
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as tmp:
            try:
                self.api("projects/" + uid + "/download", output=tmp)
                tmp.flush()
                try:
                    os.link(tmp.name, target)
                except FileExistsError:
                    import filecmp
                    if not filecmp.cmp(tmp.name, target, shallow=False):
                        raise ValueError("A different download already exists. Move it before retrying.")
            finally:
                Path(tmp.name).unlink(missing_ok=True)
        return {"file": str(target)}
