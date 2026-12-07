import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class Preview(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.temp = Path(temp.name)
        self.root = self.temp / "My Films"
        self.scripts = ROOT / "skills/vidyreel/scripts"

    def invoke(self, *args, script="vidyreel.py", success=True):
        result = subprocess.run([sys.executable, "-B", str(self.scripts / script), *args],
                                cwd=self.temp, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result

    def test_boundaries(self):
        file = self.temp / "intent.md"
        for data, valid in [(b"", False), (b" \r\n", False), (b"x\0", False), (b"\xff", False),
                            (b"a"*11999, True), (b"a"*12000, True), (b"a"*12001, False),
                            ("🍀"*12000, True), ("🍀"*12001, False), ("雨"*11998+"\r\n", True),
                            ("雨"*11999+"\r\n", False), ("\ufeff"+"x"*12000, True),
                            ("e\u0301"*6000, True), (b"a"*49000, False)]:
            with self.subTest(size=len(data), valid=valid):
                file.write_bytes(data if isinstance(data, bytes) else data.encode())
                self.invoke(file, script="check_intent.py", success=valid)

    def test_linked_intent(self):
        self.invoke("new", self.root, "garden")
        path = self.root / "films/garden/intent.md"
        source = self.temp / "other.md"
        source.write_text("Private example")
        path.unlink()
        path.symlink_to(source)
        self.invoke(path, script="check_intent.py", success=False)
        self.invoke("check", self.root, "garden", success=False)

    def test_local_commands(self):
        self.invoke("setup", self.root)
        self.invoke("new", self.root, "garden")
        self.invoke("check", self.root, "garden", success=False)
        film = self.root / "films/garden"
        (film / "intent.md").write_text("Private example")
        (self.root / "assets/gate.jpg").write_bytes(b"fixture")
        (self.root / "assets/escape.jpg").symlink_to(film / "intent.md")
        (film / "assets.json").write_text('[{"path":"assets/gate.jpg","use":"place"}]')
        self.assertEqual(json.loads(self.invoke("--json", "films", self.root).stdout)["films"], ["garden"])
        self.assertEqual(json.loads(self.invoke("--json", "assets", self.root).stdout)["assets"], ["assets/gate.jpg"])
        result = self.invoke("--json", "check", self.root, "garden")
        self.assertEqual(json.loads(result.stdout)["assets"], ["assets/gate.jpg (place)"])
        self.assertNotIn("Private example", result.stdout)
        self.invoke("new", self.scripts, "oops", success=False)
        for command in ("create", "download", "sync", "update"):
            self.invoke(command, self.root, "garden", success=False)

    def test_bundle(self):
        def package():
            run = subprocess.run([sys.executable, str(ROOT / "tools/package.py"), str(self.temp)],
                                 cwd=self.temp, capture_output=True, text=True, check=True)
            return json.loads(run.stdout)
        releases = package()
        self.assertEqual(package(), releases)
        self.assertEqual([item["name"] for item in releases], ["vidyreel", "vidyreel-zh"])
        for manifest in releases:
            edition = manifest["name"]
            self.root = self.temp / (edition + "-workspace")
            archive = self.temp / manifest["artifact"]
            self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(), manifest["sha256"])
            with ZipFile(archive) as zipfile:
                self.assertEqual(set(zipfile.namelist()), {edition+"/"+item for item in [
                    "SKILL.md", "agents/openai.yaml", "scripts/vidyreel.py", "scripts/workspace.py",
                    "scripts/check_intent.py", "scripts/client.py", "scripts/updates.py",
                    "references/api.md", "references/sync.md", "references/workspace.md", "references/prompting.md",
                    "references/purposes.md"]})
                zipfile.extractall(self.temp)
            self.scripts = self.temp / edition / "scripts"
            self.assertEqual(json.loads(self.invoke("--json", "version").stdout)["version"], manifest["version"])
            self.invoke("new", self.root, "garden")
            (self.root / "films/garden/intent.md").write_text("花园的早晨。\nKeep this English line.")
            self.invoke("check", self.root, "garden")

    def test_docs(self):
        for path in list(ROOT.glob("*.md")) + list((ROOT / "skills").rglob("*.md")):
            text = path.read_text(encoding="utf-8")
            for link in re.findall(r'\]\(([^)]+)\)', text):
                if not link.startswith("https://"):
                    relative_path = link.partition("#")[0]
                    target = path.parent / relative_path if relative_path else path
                    self.assertTrue(target.is_file(), link)
            for sample in re.findall(r'```json\n(.*?)\n```', text, re.S):
                json.loads(sample)
