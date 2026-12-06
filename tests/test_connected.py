import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import uuid
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/vidyreel/scripts"))
import client
import updates
from workspace import setup


class Connected(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = setup(Path(tmp.name))
        self.asset, self.film = str(uuid.uuid4()), str(uuid.uuid4())
        self.text, self.data = "Keep this line.\r\n", b"Example."
        self.changes = [{"id": self.film, "type": "project", "action": "upsert"},
                        {"id": self.asset, "type": "asset", "action": "upsert"}]
        self.requests = []
        self.ws = client.Workspace(self.root, self.request)
        self.addCleanup(self.ws.lock.close)
        self.ws.bind()

    def request(self, route, method="GET", body=None, **kwargs):
        self.requests.append((route, method, body, kwargs))
        if route == "me":
            return {"accountId": "first"}
        if route.startswith("sync"):
            return {"changes": self.changes, "checkpoint": "next", "nextCursor": None}
        if route == "assets/" + self.asset:
            return {"id": self.asset, "name": "script.md", "bytes": len(self.data),
                    "sha256": client.digest(self.data), "state": "ready"}
        if route.endswith("/content"):
            return self.data
        if route == "projects/" + self.film:
            return {"id": self.film, "intent": self.text, "revision": 1, "title": "../../escape",
                    "assets": [{"id": self.asset, "use": "script"}], "status": "ready", "mediaAvailable": True}
        if route == "projects":
            return {"id": self.film, "status": "queued"}
        raise AssertionError(route)

    def test_uncertain_create_is_bound_to_folder(self):
        with patch.object(self.ws, "api", side_effect=TimeoutError) as api:
            with self.assertRaises(TimeoutError):
                self.ws.post("projects", {"intent": "first"}, "my-film")
            key = api.call_args.kwargs["key"]
            with self.assertRaises(ValueError):
                self.ws.post("projects", {"intent": "edited"}, "my-film")
            self.assertEqual(api.call_count, 1)
        self.ws.post("projects", {"intent": "first"}, "my-film")
        self.assertEqual(self.requests[-1][-1]["key"], key)

    def test_sync_and_conflicts(self):
        self.ws.sync()
        folder = self.root / "films" / ("film-" + self.film)
        prompt = folder / "intent.md"
        self.assertEqual(prompt.read_bytes(), self.text.encode())
        self.assertEqual((self.root / "assets/script.md").read_bytes(), self.data)
        prompt.write_text("Local revision")
        self.text = "Remote revision"
        result = self.ws.sync()
        self.assertEqual(prompt.read_text(), "Local revision")
        self.assertEqual(Path(result["conflicts"][0][1]).read_text(), self.text)
        self.assertEqual(sum(path.endswith("/content") for path, *_ in self.requests), 1)
        self.assertTrue(all(method == "GET" for _, method, *_ in self.requests))
        self.changes[0]["action"] = "removed"
        self.ws.sync()
        self.assertTrue(prompt.exists())
        self.ws.api = lambda _: {"accountId": "other"}
        with self.assertRaises(ValueError):
            self.ws.bind()

    def test_submission_keeps_crlf_and_reuses_key(self):
        folder = setup(self.root, "garden")
        (folder / "intent.md").write_bytes(b"\xef\xbb\xbf" + self.text.encode())
        def timeout(*args, **kwargs):
            self.request(*args, **kwargs)
            raise TimeoutError()
        self.ws.api = timeout
        with self.assertRaises(TimeoutError):
            self.ws.create("garden", "Title")
        self.ws.api = self.request
        self.ws.create("garden", "Title")
        self.assertEqual(self.requests[-1][-1]["key"], self.requests[-2][-1]["key"])
        self.assertEqual(self.requests[-1][2]["intent"], self.text)
        with self.assertRaises(ValueError):
            self.ws.create("garden", "Title")

    def test_verification_and_link_rejection(self):
        asset = self.request("assets/" + self.asset)
        self.data = b"bad"
        with self.assertRaises(ValueError):
            self.ws.asset(asset)
        (self.root / "assets/script.md").symlink_to(self.root / "outside")
        with self.assertRaises(ValueError):
            self.ws.asset(asset)
        self.assertFalse((self.root / "outside").exists())

    def test_approved_update_verifies_before_swap(self):
        skill = self.root / "vidyreel"
        skill.mkdir()
        (skill / "SKILL.md").write_text("original")
        calls = []
        def gh(*args):
            calls.append(args[0])
            if args[1] == "view":
                return b'{"tagName":"v0.3.0"}'
            if args[1] == "download":
                with ZipFile(Path(args[-1]) / "vidyreel-0.3.0.zip", "w") as archive:
                    archive.writestr("vidyreel/SKILL.md",'---\nname: vidyreel\n  version: "0.3.0"\n---')
                    archive.writestr("vidyreel/scripts/vidyreel.py", "")
        with patch.object(updates, "gh", gh):
            with self.assertRaises(ValueError):
                updates.release(skill, "0.2.0", "v0.2.1")
            self.assertEqual((skill / "SKILL.md").read_text(), "original")
            result = updates.release(skill, "0.2.0", "v0.3.0")
            self.assertEqual(calls[-1], "attestation")
            self.assertEqual((Path(result["backup"]) / "SKILL.md").read_text(), "original")

    def test_chinese_update_isolated_and_verified(self):
        skill = self.root / "vidyreel-zh"
        skill.mkdir()
        current = skill / "SKILL.md"
        current.write_text("original")
        english = self.root / "vidyreel"
        english.mkdir()
        (english / "SKILL.md").write_text("English")
        def gh(*args):
            if args[1] == "view":
                return b'{"tagName":"v0.4.0"}'
            if args[1] == "download":
                name = args[args.index("--pattern") + 1]
                self.assertEqual(name, "vidyreel-zh-0.4.0.zip")
                with ZipFile(Path(args[-1]) / name, "w") as archive:
                    folder = "vidyreel" if case == "wrong root" else "vidyreel-zh"
                    identity = "vidyreel" if case == "wrong name" else folder
                    archive.writestr(folder + "/SKILL.md", f'---\nname: {identity}\nmetadata:\n  version: "0.4.0"\n---')
                    archive.writestr(folder + "/scripts/vidyreel.py", "")
            if args[0] == "attestation" and case == "unverified":
                raise RuntimeError("Verification failed")
        with patch.object(updates, "gh", gh):
            for case in ("wrong root", "wrong name", "unverified"):
                with self.subTest(case=case), self.assertRaises((ValueError, RuntimeError)):
                    updates.release(skill, "0.3.0", "v0.4.0")
                self.assertEqual(current.read_text(), "original")
            case = "approved"
            result = updates.release(skill, "0.3.0", "v0.4.0")
            self.assertEqual(Path(result["backup"]).name, ".vidyreel-zh-backup-0.3.0")
            self.assertEqual((Path(result["backup"]) / "SKILL.md").read_text(), "original")
            self.assertIn("name: vidyreel-zh", current.read_text())
            self.assertEqual((english / "SKILL.md").read_text(), "English")
