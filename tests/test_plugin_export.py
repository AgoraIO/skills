"""Regression checks for the distribution boundary, not hosted-agent behavior."""

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

REPO = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("export_plugin", REPO / "scripts/export-skills-plugin.py")
export = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export)


class PluginExportTests(unittest.TestCase):
    def test_release_tag_matches_package_version(self):
        export.validate_release_tag("v1.9.1", "1.9.1")
        for tag in ("v1.9.0", "1.9.1", "v01.9.1", "v1.9.1-rc.1", "main", "v1.9.1/other"):
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                export.validate_release_tag(tag, "1.9.1")

    def test_invalid_release_does_not_write_an_archive(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "release.zip"
            result = subprocess.run(
                [sys.executable, str(REPO / "scripts/export-skills-plugin.py"),
                 "--release-tag", "v99999.0.0", "--output", str(output)],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("does not match package version", result.stderr)
            self.assertFalse(output.exists())

    def test_package_boundary_and_content(self):
        files = export.package_files()
        tracked = subprocess.check_output(
            ["git", "ls-files", "-z", "--", "skills/agora"], cwd=REPO
        ).decode().split("\0")
        expected = set(filter(None, tracked)) | {
            "plugin.json", ".grok-plugin/plugin.json", "LICENSE", "assets/logo.svg"
        }
        self.assertEqual(set(files), expected)
        for name in filter(None, tracked):
            self.assertEqual(files[name], (REPO / name).read_bytes())
        manifest = json.loads(files["plugin.json"])
        grok = json.loads(files[".grok-plugin/plugin.json"])
        self.assertEqual(grok["version"], manifest["version"])
        self.assertEqual(grok["name"], manifest["name"])
        self.assertNotIn("mcpServers", grok)
        self.assertNotIn("mcpServers", manifest)
        self.assertNotIn("apps", manifest["extensions"]["com.openai"])
        interface = manifest["extensions"]["com.openai"]["interface"]
        self.assertLessEqual(len(interface["shortDescription"]), 30)
        for field in ("logo", "composerIcon"):
            self.assertIn(interface[field].removeprefix("./"), files)

    def test_archive_is_reproducible_and_has_no_wrapper_directory(self):
        files = export.package_files()
        with tempfile.TemporaryDirectory() as directory:
            first, second = (Path(directory) / name for name in ("first.zip", "second.zip"))
            export.write_zip(first, files)
            export.write_zip(second, files)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with ZipFile(first) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(set(archive.namelist()), set(files))
                self.assertIn("plugin.json", archive.namelist())


if __name__ == "__main__":
    unittest.main()
