#!/usr/bin/env python3
"""Validate distribution metadata against versioned official schemas and listing limits.

Requires jsonschema. Downloads the two public schemas; never connects to the
Agora MCP server or publishes anything.
"""

import argparse
import importlib.util
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("export_plugin", ROOT / "scripts/export-skills-plugin.py")
export = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export)


def schema(url):
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema-dir", type=Path, help="Use downloaded plugin.schema.json and server.schema.json offline")
    args = parser.parse_args()
    files = export.package_files()
    plugin = json.loads(files["plugin.json"])
    server = json.loads((ROOT / "server.json").read_text())
    cursor = json.loads((ROOT / "agora/.cursor-plugin/plugin.json").read_text())
    frontmatter = files["skills/agora/SKILL.md"].decode().split("---", 2)[1]
    skill_version = re.search(r"(?m)^  version:\s*['\"]?([^'\"\s]+)", frontmatter)
    if not skill_version or {plugin["version"], cursor["version"], skill_version[1]} != {plugin["version"]}:
        raise ValueError("Skill, Claude, and Cursor package versions must match")
    for name, document in (("plugin", plugin), ("server", server)):
        definition = (json.loads((args.schema_dir / f"{name}.schema.json").read_text())
                      if args.schema_dir else schema(document["$schema"]))
        jsonschema.validate(document, definition, format_checker=jsonschema.FormatChecker())
        print(f"{name}: official schema passed")

    interface = plugin["extensions"]["com.openai"]["interface"]
    for field, limit in (("displayName", 30), ("shortDescription", 30),
                         ("longDescription", 4000), ("developerName", 80)):
        if not 0 < len(interface[field]) <= limit:
            raise ValueError(f"OpenAI listing {field} exceeds its limit or is empty")
    for field in ("logo", "composerIcon"):
        if not interface[field].startswith("./") or interface[field][2:] not in files:
            raise ValueError(f"Missing packaged asset: {field}")
        asset = files[interface[field][2:]]
        if len(asset) > 5 * 1024 * 1024:
            raise ValueError(f"OpenAI asset exceeds 5 MiB: {field}")
        # The shared source asset is SVG. Check the current package's viewBox;
        # supporting raster replacements requires a corresponding dimension check.
        if not interface[field].endswith(".svg"):
            raise ValueError("Add raster dimension validation before changing the SVG asset format")
        box = [float(value) for value in ET.fromstring(asset).attrib["viewBox"].split()]
        if len(box) != 4 or box[2] != box[3] or box[2] < 48:
            raise ValueError(f"OpenAI asset must be square and at least 48 units: {field}")
    prompts = interface["defaultPrompt"]
    if not 1 <= len(prompts) <= 3 or any(len(prompt) > 128 for prompt in prompts):
        raise ValueError("OpenAI starter prompts exceed submission limits")
    grok = json.loads(files[".grok-plugin/plugin.json"])
    if (grok["name"], grok["version"]) != (plugin["name"], plugin["version"]):
        raise ValueError("Grok and portable plugin identities differ")
    if any(Path(name).name in ("mcp.json", ".mcp.json", "server.json", "hooks.json") for name in files):
        raise ValueError("Skills-only export includes server or hook configuration")
    print("Listing limits, packaged assets, Grok identity, and skills-only boundary passed")


if __name__ == "__main__":
    main()
