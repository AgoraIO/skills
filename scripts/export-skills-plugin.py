#!/usr/bin/env python3
"""Build a skills-only plugin without importing the repository's MCP config."""

import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

REPO = Path(__file__).resolve().parent.parent


def validate_release_tag(tag, version):
    if not re.fullmatch(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", tag):
        raise ValueError("Release tag must be a stable version: vMAJOR.MINOR.PATCH")
    if tag != f"v{version}":
        raise ValueError(f"Release tag {tag} does not match package version {version}")


def package_files(repo=REPO):
    """Allowlist tracked skill content; never recursively archive the repository."""
    metadata = json.loads((repo / ".claude-plugin/plugin.json").read_text())
    manifest = {key: metadata[key] for key in (
        "name", "version", "author", "homepage", "repository", "license", "keywords"
    )}
    manifest["$schema"] = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
    manifest["description"] = (
        "Official Agora skills for voice AI, RTC, RTM, Cloud Recording, "
        "tokens, and CLI onboarding."
    )
    manifest["extensions"] = {"com.openai": {"interface": {
        "displayName": "Agora",
        "shortDescription": "Build voice AI and video apps",
        "longDescription": (
            "Help developers integrate Agora Conversational AI, voice and video calls, "
            "messaging, recording, and server-side tokens. Guides official quickstart "
            "setup and Agora CLI workflows. Local development requires a coding "
            "environment; running Agora services requires an Agora account. "
            "This package includes skills only, with no bundled MCP connection."
        ),
        "developerName": "Agora",
        "category": "Developer Tools",
        "capabilities": ["Agora integration guidance", "Quickstart setup"],
        "websiteURL": "https://github.com/AgoraIO/skills",
        "supportURL": "https://github.com/AgoraIO/skills/issues",
        "composerIcon": "./assets/logo.svg",
        "logo": "./assets/logo.svg",
        "defaultPrompt": [
            "Help me run the official Agora voice AI quickstart.",
            "Help me add Agora video calling to my app."
        ],
    }}}
    files = {"plugin.json": (json.dumps(manifest, indent=2) + "\n").encode()}
    # Grok's catalog/CLI discover this manifest, not the portable root manifest.
    grok_manifest = {key: value for key, value in manifest.items()
                     if key not in ("$schema", "extensions")}
    files[".grok-plugin/plugin.json"] = (json.dumps(grok_manifest, indent=2) + "\n").encode()
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "skills/agora"], cwd=repo
    ).decode().split("\0")
    for name in filter(None, tracked):
        path = repo / name
        if path.suffix != ".md" or path.is_symlink():
            raise ValueError(f"Unexpected skill file (review before packaging): {name}")
        files[name] = path.read_bytes()
    for source, target in (("LICENSE", "LICENSE"), ("agora/assets/logo.svg", "assets/logo.svg")):
        files[target] = (repo / source).read_bytes()
    if "skills/agora/SKILL.md" not in files:
        raise ValueError("Agora skill entry point is missing")
    return files


def write_zip(destination, files):
    # Fixed ordering, timestamps, and permissions make repeated exports identical.
    with ZipFile(destination, "w", compression=ZIP_DEFLATED) as archive:
        for name, content in sorted(files.items()):
            info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=REPO / ".build/agora-skills-only.zip")
    parser.add_argument("--release-tag", help="Require a stable tag matching the package version")
    args = parser.parse_args()
    files = package_files()
    if args.release_tag is not None:
        validate_release_tag(args.release_tag, json.loads(files["plugin.json"])["version"])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    # Avoid leaving a half-written archive if the build fails.
    with tempfile.TemporaryDirectory(dir=args.output.parent) as staging:
        archive = Path(staging) / "plugin.zip"
        write_zip(archive, files)
        archive.replace(args.output)
    print(f"Exported {len(files)} files to {args.output}")


if __name__ == "__main__":
    main()
