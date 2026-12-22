import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate-skills.sh"

SKILL = """---
name: agora
description: Test skill.
license: MIT
metadata:
  author: agora
  version: '1.0.0'
---

# Agora

[ConvoAI](references/conversational-ai/README.md#v3-gotchas)
"""

README = """# ConvoAI

See [API versions](api-versions.md) and [notes](notes.md).

## V3 gotchas
"""


class ValidateSkillsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        (self.repo / "scripts").mkdir()
        shutil.copy(SCRIPT, self.repo / "scripts")
        self.write("SKILL.md", SKILL)
        self.write("references/conversational-ai/README.md", README)
        self.write("references/conversational-ai/api-versions.md", "# API versions\n")
        self.write("references/conversational-ai/notes.md", "# Notes\n\n> **Version: V2.** Old API.\n")

    def write(self, relative, text):
        path = self.repo / "skills" / "agora" / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def run_validator(self):
        return subprocess.run(
            ["bash", str(self.repo / "scripts" / "validate-skills.sh")],
            capture_output=True,
            text=True,
            check=False,
        )

    def assert_fails_with(self, message):
        result = self.run_validator()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(message, result.stdout)

    def test_valid_tree_passes(self):
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_broken_anchor_fails(self):
        self.write("SKILL.md", SKILL.replace("#v3-gotchas", "#missing"))
        self.assert_fails_with("broken anchor")

    def test_heading_inside_code_fence_is_not_an_anchor(self):
        self.write(
            "references/conversational-ai/README.md",
            README.replace("## V3 gotchas", "```bash\n## V3 gotchas\n```"),
        )
        self.assert_fails_with("broken anchor")

    def test_unlinked_file_fails(self):
        self.write("references/orphan.md", "# Orphan\n")
        self.assert_fails_with("not linked from any other skill file")

    def test_convoai_file_without_version_label_fails(self):
        self.write("references/conversational-ai/notes.md", "# Notes\n")
        self.assert_fails_with("no API version label")

    def test_volatile_term_only_warns(self):
        self.write(
            "references/conversational-ai/notes.md",
            "# Notes\n\n> **Version: V2.** Use gpt-4o.\n",
        )
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("WARNING", result.stdout)


if __name__ == "__main__":
    unittest.main()
