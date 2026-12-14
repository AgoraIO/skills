#!/usr/bin/env python3
"""Configure CI without inheriting the harness's hardcoded default model."""

import json
import os
from pathlib import Path
import re
from urllib.parse import urlsplit


def configure(env):
    for key in ("OPENAI_API_KEY", "RESPONSES_API_ENDPOINT", "EVAL_MODEL"):
        if not env.get(key, "").strip():
            raise ValueError(f"{key} is required for live evaluation")
    model = env["EVAL_MODEL"]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/-]*", model):
        raise ValueError("EVAL_MODEL must be a provider model ID")
    endpoint = env["RESPONSES_API_ENDPOINT"].strip().rstrip("/")
    url = urlsplit(endpoint)
    if (url.scheme not in ("https", "http") or not url.netloc
            or url.username or url.password or url.query or url.fragment):
        raise ValueError("RESPONSES_API_ENDPOINT must be an HTTP(S) URL without credentials, query, or fragment")
    # GitHub masks exact secrets only; derived hostnames can otherwise leak in errors.
    for value in (url.hostname, endpoint, endpoint.removesuffix("/responses")):
        print("::add-mask::" + value.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A"))
    base_url = endpoint.removesuffix("/responses")
    if not url.path:
        base_url += "/v1"
    # The pinned Hermes/OpenClaw harness writes ~/.codex/config.toml itself.
    # An isolated CODEX_HOME keeps those writes from overriding this selection.
    config_dir = Path(env["RUNNER_TEMP"]) / "skills-eval-codex"
    config_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
    config = (
        'model_provider = "evaluation"\n'
        f'model = {json.dumps(model)}\n'
        'disable_response_storage = true\n'
        '\n[model_providers.evaluation]\n'
        'name = "Evaluation provider"\n'
        f'base_url = {json.dumps(base_url)}\n'
        'wire_api = "responses"\n'
        'env_key = "OPENAI_API_KEY"\n'
    )
    (config_dir / "config.toml").write_text(config)
    with Path(env["GITHUB_ENV"]).open("a") as output:
        for key, value in (("CODEX_HOME", str(config_dir)),
                           ("EVAL_MODEL", model), ("HERMES_MODEL", model),
                           ("EVAL_BASE_URL", base_url)):
            output.write(f"{key}={value}\n")
    print(f"Configured live evaluation model: {model}")
    print("Provider model access is verified by the live evaluation, not this setup step.")
    return config_dir


if __name__ == "__main__":
    try:
        configure(os.environ)
    except ValueError as error:
        raise SystemExit(f"::error::{error}") from None
