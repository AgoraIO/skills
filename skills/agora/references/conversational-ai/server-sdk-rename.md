---
name: agora-server-sdk-rename
description: |
  Opt-in only. Load when the user's project uses outdated ConvoAI server SDK package or
  module names and they need to migrate to current names. Do not load for greenfield work.
  Triggers on: agora-agent-server-sdk, agora-agent (PyPI), agora-agent-server-sdk-go,
  AgoraIO-Conversational-AI/agent-server-sdk-go, migrate agora sdk, upgrade server sdk package.
license: MIT
metadata:
  author: agora
  version: '1.0.0'
---

# ConvoAI Server SDK — package rename migration

> **Version: V2 only.** For a V2 to V3 upgrade, follow [SDK migration](sdk-migration.md) instead.
>
> **Opt-in only.** Load this file when workspace detection or the user shows outdated server SDK names. Default ConvoAI routing uses [server-sdks.md](server-sdks.md), [python-sdk.md](python-sdk.md), and [go-sdk.md](go-sdk.md) with current names.

Apply the renames below in dependency manifests and import statements.

**A rename must not become a major upgrade.** Read the installed version from the
lockfile first. Pin the new package to the closest release in the same major, then
compare the changelog. If the old package is several releases behind, constructors
and options may also have changed, so treat that as a separate upgrade and tell the user.

## Detection signals

Scan the user's project (read-only) for any of:

| Signal | Where to look |
|--------|----------------|
| `agora-agent-server-sdk` | `package.json`, lockfiles, `import` / `require` strings |
| `agora-agent` (not `agora-agents`) | `pyproject.toml`, `requirements.txt`, `Pipfile`, `poetry.lock` |
| `github.com/AgoraIO-Conversational-AI/agent-server-sdk-go` or another `agora-agent-server-sdk-go` path | `go.mod`, Go import paths |

If none match, do not load this file.

## Rename map

### TypeScript / npm

| Update | From | To |
|--------|------|-----|
| Dependency | `agora-agent-server-sdk` | `agora-agents` |
| Import | `from 'agora-agent-server-sdk'` | `from 'agora-agents'` |

The npm package `agora-agent-server-sdk` still resolves via a compat shim, but new projects and migrations should use `agora-agents`. Renaming does not change the API version: keep the project's major, for example `agora-agents@2` for V2. For V3, either package needs an explicit `@3`, because npm `latest` can still be 2.x.

### Python / PyPI

| Update | From | To |
|--------|------|-----|
| Dependency | `agora-agent` or `agora-agent-server-sdk` | `agora-agents` |
| Import | `from agora_agent import ...` | **No change** |

Only the PyPI install name changes. Python import paths stay `agora_agent`.

### Go

| Update | From | To |
|--------|------|-----|
| Module | `github.com/AgoraIO-Conversational-AI/agent-server-sdk-go` | `github.com/AgoraIO/agora-agents-go/v2` |
| Imports | `.../agent-server-sdk-go/...` | `github.com/AgoraIO/agora-agents-go/v2/...` |
| Repo | `AgoraIO-Conversational-AI/agent-server-sdk-go` | `AgoraIO/agora-agents-go` |

The `/v2` suffix is required. Moving from a v1 module also changes constructors, so
compile and compare with the current README. Go has no module alias — update `go.mod` and all import paths together, then `go mod tidy`.

## Migration steps

1. Update the manifest with a version in the same major (`package.json`, `pyproject.toml` / `requirements.txt`, or `go.mod`).
2. Replace import strings in source files per the table above.
3. Reinstall / tidy (`npm install`, `pip install -r ...`, or `go mod tidy`).
4. Run the project's test suite or a minimal start/stop agent smoke test.

Do not change application logic or env var names. Change builder code only where the
compiler, type checker or changelog shows a real difference.

## After migration

Route back to the current SDK references for ongoing work:

- TypeScript: [server-sdks.md](server-sdks.md)
- Python: [python-sdk.md](python-sdk.md)
- Go: [go-sdk.md](go-sdk.md)
