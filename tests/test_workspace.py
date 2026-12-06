import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/vidyreel/scripts"))
from workspace import selection, setup


class WorkspaceTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "Video library"
        self.one = setup(self.root, "invite")
        self.two = setup(self.root, "recap")

    def choose(self, folder, *items):
        (folder / "assets.json").write_text(json.dumps([{"path": p, "use": u} for p, u in items]))

    def test_reuse_and_isolation(self):
        shared = self.root / "assets/logo.png"
        shared.write_bytes(b"example")
        (self.one / "script.md").write_text("Lines")
        self.choose(self.one, ("assets/logo.png", "logo"), ("script.md", "script"))
        self.choose(self.two, ("assets/logo.png", "as_is"))
        self.assertEqual(selection(self.root, "invite"), ["assets/logo.png (logo)", "script.md (script)"])
        self.assertEqual(selection(self.root, "recap"), ["assets/logo.png (as_is)"])
        self.assertEqual(list(self.root.rglob("logo.png")), [shared])

    def test_rerun_preserves_work(self):
        for item in ["intent.md", "assets.json", "downloads/film.mp4", "script.md"]:
            (self.one / item).write_bytes(b"keep")
        setup(self.root, "invite")
        for item in ["intent.md", "assets.json", "downloads/film.mp4", "script.md"]:
            self.assertEqual((self.one / item).read_bytes(), b"keep")
        self.assertEqual(selection(self.root, "recap"), [])

    def test_explicit_selection(self):
        for item in ("still.png", "intent.md", "song.wav"):
            (self.root / "assets" / item).write_bytes(b"example")
        (self.root / "assets/link.png").symlink_to(self.root / "assets/still.png")
        for entry in ["intent.md", "assets/intent.md", "assets/../intent.md", "/etc/passwd",
                      "assets/link.png", "assets/missing.wav", "downloads/film.mp4", "films/recap/intent.md"]:
            self.choose(self.one, (entry, "auto"))
            with self.assertRaises(ValueError, msg=entry):
                selection(self.root, "invite")
        for items in [[("assets/song.wav", "logo")], [("assets/still.png", "auto")]*2]:
            self.choose(self.one, *items)
            with self.assertRaises(ValueError):
                selection(self.root, "invite")

    def test_invalid_project(self):
        for name in ("../other", "/tmp", "a/b", ".", ".."):
            with self.assertRaises(ValueError):
                setup(self.root, name)
        (self.root / "films/link").symlink_to(self.one, target_is_directory=True)
        with self.assertRaises(ValueError):
            setup(self.root, "link")
