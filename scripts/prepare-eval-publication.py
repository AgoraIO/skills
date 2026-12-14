#!/usr/bin/env python3
"""Publish only redacted evaluation reports; never copy raw agent artifacts."""

import argparse
import json
import os
from pathlib import Path
from urllib.parse import quote, urlsplit


def redact(text, env):
    values = {env.get(name, "") for name in (
        "OPENAI_API_KEY", "RESPONSES_API_ENDPOINT", "AGORA_APP_ID", "AGORA_APP_CERTIFICATE"
    )}
    endpoint = env.get("RESPONSES_API_ENDPOINT", "")
    if endpoint:
        values.add(urlsplit(endpoint).hostname or "")
    values.discard("")
    values |= {quote(value, safe="") for value in values}
    for value in sorted(values, key=len, reverse=True):
        text = text.replace(value, "[REDACTED]")
    return text


def clean_json(value, env):
    if isinstance(value, str):
        return redact(value, env)
    if isinstance(value, list):
        return [clean_json(item, env) for item in value]
    if isinstance(value, dict):
        return {redact(key, env): clean_json(item, env) for key, item in value.items()}
    return value


def prepare(source, output, env):
    if not env.get("RESPONSES_API_ENDPOINT") or not env.get("OPENAI_API_KEY"):
        raise ValueError("Provider settings required to redact evaluation output")
    if source.is_symlink():
        raise ValueError("Publication source must not be a symlink")
    if output.exists():
        raise ValueError("Publication output must be a new directory")
    if source.is_file():
        candidates = [(source, Path("report.md"))]
    else:
        candidates = [(source / name, Path(name)) for name in ("report.md", "manifest.json")]
        results = source / "case-results"
        if results.is_symlink():
            raise ValueError("Case results must not be a symlink")
        candidates += [(p, Path("case-results") / p.name) for p in results.glob("*.json")]
    prepared = []
    for path, relative in candidates:
        if path.is_symlink():
            raise ValueError("Report files must not be symlinks")
        if not path.is_file():
            continue
        text = path.read_text()
        if path.suffix == ".json":
            text = json.dumps(clean_json(json.loads(text), env), indent=2) + "\n"
        else:
            text = redact(text, env)
        prepared.append((relative, text))
    if not prepared:
        raise ValueError("No evaluation reports available to publish")
    output.mkdir(parents=True)
    for relative, text in prepared:
        target = output / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)
    print(f"Prepared {len(prepared)} redacted report files; raw artifacts excluded")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    prepare(args.source, args.output, os.environ)
