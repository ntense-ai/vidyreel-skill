import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from stage_example import stage, uses

EXAMPLES = sorted(path.parent for path in (ROOT / "examples").glob("*/*/intent.md"))
SCRIPT = ROOT / "skills/vidyreel/scripts/vidyreel.py"


class Examples(unittest.TestCase):
    def check(self, workspace, film):
        run = subprocess.run([sys.executable, "-B", str(SCRIPT), "--json", "check", str(workspace), film],
                             capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_both_languages_match(self):
        english = {path.name for path in EXAMPLES if path.parent.name == "en"}
        chinese = {path.name for path in EXAMPLES if path.parent.name == "zh-CN"}
        self.assertEqual(english - {"holiday-greeting"}, chinese - {"new-year-greeting"})
        self.assertEqual(len(english), len(chinese))
        self.assertGreaterEqual(len(english), 14)

    def test_every_example_passes_the_check(self):
        with TemporaryDirectory() as temp:
            for example in EXAMPLES:
                with self.subTest(example=example.relative_to(ROOT).as_posix()):
                    listed = {name for name, _ in uses(example)}
                    present = {path.name for path in example.iterdir()} - {"README.md", "intent.md", "cover.jpg"}
                    self.assertEqual(listed, present)
                    readme = (example / "README.md").read_text(encoding="utf-8")
                    linked = set(re.findall(r"^\| \[([^\]]+)\]\(\1\) \|", readme, re.M))
                    self.assertEqual(linked, present | {"intent.md"})
                    brief = (example / "intent.md").read_text(encoding="utf-8")
                    self.assertLessEqual(len(brief), 2000)
                    for name in listed:
                        self.assertIn(name, brief)
                    workspace = Path(temp) / example.parent.name
                    stage(example, workspace)
                    report = self.check(workspace, example.name)
                    self.assertEqual(len(report["assets"]), len(listed))
                    self.assertNotIn("notes", report)

    def test_guides_link_every_example(self):
        for edition, language in (("vidyreel", "en"), ("vidyreel-zh", "zh-CN")):
            guide = (ROOT / "skills" / edition / "references/purposes.md").read_text(encoding="utf-8")
            linked = set(re.findall(rf"/tree/main/examples/{language}/([a-z0-9-]+)\)", guide))
            index = (ROOT / "examples" / language / "README.md").read_text(encoding="utf-8")
            indexed = set(re.findall(r"\]\(([a-z0-9-]+)/README\.md\)", index))
            root_readme = ROOT / ("README.md" if language == "en" else "README.zh-CN.md")
            gallery = root_readme.read_text(encoding="utf-8")
            covers = re.findall(rf'<img src="examples/{language}/([a-z0-9-]+)/cover\.jpg"', gallery)
            folders = {path.name for path in EXAMPLES if path.parent.name == language}
            self.assertCountEqual(covers, folders)
            for folder in folders:
                example = ROOT / "examples" / language / folder
                target = f"examples/{language}/{folder}"
                self.assertIn(f'<a href="{target}/README.md"><img src="{target}/cover.jpg"', gallery)
                self.assertTrue((example / "cover.jpg").is_file())
                self.assertIn("](cover.jpg)", (example / "README.md").read_text(encoding="utf-8"))
            self.assertEqual(linked, folders)
            self.assertEqual(indexed, folders)

    def test_model_names_get_a_note_and_never_fail(self):
        with TemporaryDirectory() as temp:
            workspace = Path(temp) / "films home"
            stage(ROOT / "examples/en/kids-science-moon", workspace, "moon")
            film = workspace / "films/moon"
            brief = film / "intent.md"
            plain = brief.read_text(encoding="utf-8")
            for text, noted in [("Use the R2VA form.", True), ("Rendered with MiniMax.", True),
                                ("subject_definitions: Poppy", True), ("用H3模型来做。", True),
                                ("Catch the H32 bus at 2 pm.", False), ("The path3 file.", False)]:
                with self.subTest(text=text):
                    brief.write_text(plain + "\n" + text, encoding="utf-8")
                    report = self.check(workspace, "moon")
                    self.assertEqual("notes" in report, noted)
                    self.assertNotIn(text, json.dumps(report, ensure_ascii=False))
            brief.write_text(plain, encoding="utf-8")
            (film / "script.md").write_text("Shot 1, T2VA prompt.", encoding="utf-8")
            self.assertEqual(len(self.check(workspace, "moon")["notes"]), 1)
            self.assertIn("script.md", self.check(workspace, "moon")["notes"][0])


if __name__ == "__main__":
    unittest.main()
