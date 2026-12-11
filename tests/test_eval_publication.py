import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "publication", Path(__file__).resolve().parents[1] / "scripts/prepare-eval-publication.py"
)
publication = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publication)


class PublicationTests(unittest.TestCase):
    def test_only_redacted_reports_are_published(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "raw"
            source.mkdir()
            (source / "case-results").mkdir()
            (source / "case-artifacts").mkdir()
            env = {"RESPONSES_API_ENDPOINT": "https://private.test/v1/responses",
                   "OPENAI_API_KEY": "test-secret", "AGORA_APP_CERTIFICATE": "test-certificate"}
            (source / "report.md").write_text("private.test test-secret test-certificate")
            (source / "case-results/result.json").write_text(
                '{"status":"blocked","notes":["private\\u002etest","test-secret"]}'
            )
            (source / "case-artifacts/transcript.txt").write_text("raw-private-data")
            (source / "case-artifacts/screenshot.png").write_bytes(b"raw-image")
            output = root / "public"
            publication.prepare(source, output, env)
            self.assertEqual(sorted(str(p.relative_to(output)) for p in output.rglob('*') if p.is_file()),
                             ['case-results/result.json', 'report.md'])
            result = json.loads((output / "case-results/result.json").read_text())
            self.assertEqual(result['status'], 'blocked')
            self.assertEqual(result['notes'], ['[REDACTED]', '[REDACTED]'])
            self.assertEqual((output / "report.md").read_text(), '[REDACTED] [REDACTED] [REDACTED]')

    def test_missing_redaction_settings_fail_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "public"
            with self.assertRaises(ValueError):
                publication.prepare(Path(directory), output, {})
            self.assertFalse(output.exists())

    def test_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "private").write_text('private contents')
            (root / "report.md").symlink_to(root / "private")
            with self.assertRaises(ValueError):
                publication.prepare(root, root / "public", {
                    "RESPONSES_API_ENDPOINT": "https://private.test", "OPENAI_API_KEY": "test-key"
                })
            self.assertFalse((root / "public").exists())


if __name__ == "__main__":
    unittest.main()
