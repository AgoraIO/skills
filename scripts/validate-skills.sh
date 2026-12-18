#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

python3 - "$REPO_ROOT" <<'PY'
import re
import sys
from pathlib import Path

repo = Path(sys.argv[1])
skills_root = repo / "skills" / "agora"

if not skills_root.exists():
    print("ERROR: skills/agora/ directory not found")
    sys.exit(1)

skill_files = sorted(skills_root.rglob("SKILL.md"))
md_files = sorted(skills_root.rglob("*.md"))
frontmatter_files = []

errors = []
warnings = []
skill_names = []

# ── Hugo's original checks (ported verbatim) ───────────────────────────────

for path in md_files:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if "references" in path.parts and path.name != "README.md" and len(lines) > 500:
        errors.append(
            f"{path}: Layer 4 topic exceeds 500 lines ({len(lines)})"
        )
    if len(lines) < 3 or lines[0].strip() != "---":
        continue
    frontmatter_files.append(path)
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        errors.append(f"{path}: unterminated YAML frontmatter")
        continue

    fm = "\n".join(lines[1:end])
    name_match = re.search(r"^name:\s*(.+?)\s*$", fm, re.MULTILINE)
    desc_match = re.search(r"^description:\s*", fm, re.MULTILINE)
    license_match = re.search(r"^license:\s*(.+?)\s*$", fm, re.MULTILINE)
    author_match = re.search(r"^metadata:\s*(?:\n[ \t]+.+)*\n[ \t]+author:\s*(.+?)\s*$", fm, re.MULTILINE)
    version_match = re.search(r"^metadata:\s*(?:\n[ \t]+.+)*\n[ \t]+version:\s*(.+?)\s*$", fm, re.MULTILINE)

    if not name_match:
        errors.append(f"{path}: frontmatter missing 'name'")
    else:
        skill_names.append((name_match.group(1).strip().strip('"').strip("'"), path))
    if not desc_match:
        errors.append(f"{path}: frontmatter missing 'description'")
    if path.name == "SKILL.md" and not license_match:
        errors.append(f"{path}: skill frontmatter missing 'license'")
    if not author_match:
        errors.append(f"{path}: frontmatter missing 'metadata.author'")
    if not version_match:
        errors.append(f"{path}: frontmatter missing 'metadata.version'")

    # Enforce frontmatter description length for any file that declares frontmatter.
    if desc_match:
        desc_start = desc_match.end()
        first_line = desc_match.group(0).split(":", 1)[1].strip()
        if first_line in {"|", ">-", ">"}:
            desc_lines = []
            for line in fm[desc_start:].splitlines():
                if re.match(r"^[ \t]+", line):
                    desc_lines.append(line.lstrip(" \t"))
                else:
                    break
            description = "\n".join(desc_lines)
        else:
            description = first_line.strip().strip('"').strip("'")
        if len(description) > 1024:
            errors.append(f"{path}: frontmatter 'description' exceeds 1024 characters ({len(description)})")

name_to_paths = {}
for name, path in skill_names:
    name_to_paths.setdefault(name, []).append(path)
for name, paths in name_to_paths.items():
    if len(paths) > 1:
        errors.append(f"duplicate skill name '{name}': " + ", ".join(str(p) for p in paths))

link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
skip_prefixes = ("http://", "https://", "mailto:", "docs://")
fence_re = re.compile(r"^ {0,3}(`{3,}|~{3,}).*?^ {0,3}\1[`~]*[ \t]*$", re.MULTILINE | re.DOTALL)


def heading_anchors(text):
    """Return the GitHub anchors for the headings in a Markdown document."""
    anchors = set()
    for heading in re.findall(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", fence_re.sub("", text), re.MULTILINE):
        heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        base = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        slug, n = base, 0
        while slug in anchors:
            n += 1
            slug = f"{base}-{n}"
        anchors.add(slug)
    return anchors


anchor_cache = {}
linked_files = set()

for path in md_files:
    text = path.read_text(encoding="utf-8")
    for raw_target in link_re.findall(text):
        target = raw_target.strip()
        target = target.split(" ", 1)[0]
        fragment = target.partition("#")[2]
        target = target.split("#", 1)[0]
        target = target.split("?", 1)[0]
        if target.startswith(skip_prefixes):
            continue

        if not target:
            resolved = path.resolve()
        elif target.startswith("/"):
            resolved = repo / target.lstrip("/")
        else:
            resolved = (path.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{path}: broken link -> {raw_target}")
            continue
        if resolved != path.resolve():
            linked_files.add(resolved)
        if fragment and resolved.suffix == ".md":
            if resolved not in anchor_cache:
                anchor_cache[resolved] = heading_anchors(resolved.read_text(encoding="utf-8"))
            if fragment not in anchor_cache[resolved]:
                errors.append(f"{path}: broken anchor -> {raw_target}")

# ── Reachability, ConvoAI version labels and volatile terms ────────────────

for path in md_files:
    if path.name != "SKILL.md" and path.resolve() not in linked_files:
        errors.append(f"{path}: not linked from any other skill file")

# Every ConvoAI topic must say which API version it covers, or send the reader
# to the version guide.
convoai_dir = skills_root / "references" / "conversational-ai"
for path in sorted(convoai_dir.glob("*.md")):
    if path.name == "api-versions.md":
        continue
    text = path.read_text(encoding="utf-8")
    if not re.search(r"^> \*\*Version", text, re.MULTILINE) and "api-versions.md" not in text:
        errors.append(f"{path}: no API version label or link to api-versions.md")

# Warn only: these terms are sometimes legitimate, but usually go out of date.
volatile_re = re.compile(
    r"\b(?:gpt-\d[\w.-]*|gemini-\d[\w.-]*|claude-\w+-\d[\w.-]*|nova-\d[\w.-]*|eleven_\w+|\d+\.\d+\.\d+-(?:alpha|beta|rc)[\w.]*)",
    re.IGNORECASE,
)
for path in md_files:
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        for term in volatile_re.findall(line):
            warnings.append(f"{path}:{line_no}: '{term}' may go out of date; prefer a docs link")

# ── Extension 1: internal path detection ───────────────────────────────────
# Scans all .md files under skills/ and tests/ (excludes .internal/)

internal_dir = repo / ".internal"
skills_dir = repo / "skills"
tests_dir = repo / "tests"

all_md_files = []
if skills_dir.exists():
    all_md_files += [
        p for p in sorted(skills_dir.rglob("*.md"))
        if internal_dir not in p.parents
    ]
if tests_dir.exists():
    all_md_files += [
        p for p in sorted(tests_dir.rglob("*.md"))
        if internal_dir not in p.parents
    ]

path_re = re.compile(r"/Users/[a-zA-Z0-9._-]+/")
for path in all_md_files:
    text = path.read_text(encoding="utf-8")
    for line_no, line in enumerate(text.splitlines(), 1):
        if path_re.search(line):
            errors.append(
                f"{path}:{line_no}: absolute local path detected "
                f"(rule: no /Users/... paths in public docs)"
            )

# ── Extension 2: blocklist check ───────────────────────────────────────────
# Patterns sourced from scripts/blocklist.txt (PRD-01)

blocklist = [
    "ben-agent-toolkit",   # cross-project internal tool reference
]
for path in all_md_files:
    text = path.read_text(encoding="utf-8")
    for line_no, line in enumerate(text.splitlines(), 1):
        for term in blocklist:
            if term in line:
                errors.append(
                    f"{path}:{line_no}: blocklisted term '{term}' "
                    f"(internal reference — remove or replace with public URL)"
                )

# ── Output ──────────────────────────────────────────────────────────────────

for warning in warnings:
    print(f"WARNING: {warning}")

if errors:
    print("Validation failed:")
    for err in errors:
        print(f"- {err}")
    sys.exit(1)

print(
    f"Validation passed: {len(skill_files)} skills, "
    f"{len(frontmatter_files)} frontmatter files, {len(md_files)} markdown files checked."
)
PY
