import importlib.util
from pathlib import Path
import tempfile
import tomllib
import unittest


spec = importlib.util.spec_from_file_location(
    "eval_provider", Path(__file__).resolve().parents[1] / "scripts/configure-eval-provider.py"
)
provider = importlib.util.module_from_spec(spec)
spec.loader.exec_module(provider)


class ProviderConfigurationTests(unittest.TestCase):
    def test_custom_model_and_endpoint_survive_harness_default_config(self):
        for suffix in ("/v1/responses", "/proxy/responses", "/responses/", "/v1", ""):
            with self.subTest(suffix=suffix), tempfile.TemporaryDirectory() as directory:
                env = self.environment(directory, "https://example.test" + suffix)
                home = provider.configure(env)
                config = tomllib.loads((home / "config.toml").read_text())
                self.assertEqual(config["model"], "test-model")
                self.assertEqual(config["model_providers"]["evaluation"]["base_url"],
                                 env["RESPONSES_API_ENDPOINT"].rstrip("/").removesuffix("/responses") + ("/v1" if not suffix else ""))
                self.assertEqual(config["model_providers"]["evaluation"]["env_key"], "OPENAI_API_KEY")
                exported = Path(env["GITHUB_ENV"]).read_text()
                self.assertIn(f"CODEX_HOME={home}\n", exported)
                self.assertIn("HERMES_MODEL=test-model\n", exported)
                self.assertNotIn(env["OPENAI_API_KEY"], (home / "config.toml").read_text() + exported)

    def test_missing_credentials_fail_before_writing_config(self):
        with tempfile.TemporaryDirectory() as directory:
            env = self.environment(directory)
            env["OPENAI_API_KEY"] = ""
            with self.assertRaisesRegex(ValueError, "OPENAI_API_KEY"):
                provider.configure(env)
            self.assertFalse((Path(directory) / "skills-eval-codex").exists())

    def test_invalid_endpoint_and_model_are_rejected(self):
        for field, value in (("RESPONSES_API_ENDPOINT", "https://example.test/v1?key=secret"),
                             ("RESPONSES_API_ENDPOINT", "https://user:secret@example.test/responses"),
                             ("EVAL_MODEL", 'model"\nINJECTED=value')):
            with self.subTest(field=field, value=value), tempfile.TemporaryDirectory() as directory:
                env = self.environment(directory)
                env[field] = value
                with self.assertRaises(ValueError):
                    provider.configure(env)

    @staticmethod
    def environment(directory, endpoint="https://example.test/v1/responses"):
        return {"RUNNER_TEMP": directory, "GITHUB_ENV": str(Path(directory) / "env"),
                "EVAL_MODEL": "test-model", "OPENAI_API_KEY": "dummy-key-not-for-network",
                "RESPONSES_API_ENDPOINT": endpoint}


if __name__ == "__main__":
    unittest.main()
