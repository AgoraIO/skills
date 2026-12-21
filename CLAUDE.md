# CLAUDE.md

This repo contains AI agent skills for Agora (agora.io) platform integration — RTC, RTM, Conversational AI, server-side tokens, and Cloud Recording.

## File Structure

The skill content lives under a nested path: `skills/agora/`. When adding or editing files, always place them here — not at repo root or in a flat `skills/` directory.

```text
skills/
└── agora/                     ← skill root (all edits go here)
    ├── SKILL.md               ← entry point; do not restructure this file
    └── references/
        ├── doc-fetching.md    ← two-tier lookup procedure (agent-facing)
        ├── mcp-tools.md       ← Agora Docs MCP install guide (docs traversal only)
        ├── integration-patterns.md  ← multi-product coordination (RTC+RTM+ConvoAI)
        ├── rtc/               ← Web, React, Next.js, iOS, Android, React Native, Flutter
        ├── rtm/               ← Web, iOS, Android (all v2)
        ├── conversational-ai/ ← V2 and V3 APIs, server SDKs, client toolkits, quickstarts
        ├── cli/               ← Agora CLI
        ├── server/
        ├── cloud-recording/
        ├── server-gateway/
        └── testing-guidance/
```

## Protected Files

Do not modify the following files without an explicit instruction from the user:

- `skills/agora/references/rtc/web.md`
- `skills/agora/references/rtc/react.md`
- `skills/agora/references/rtc/ios.md`
- `skills/agora/references/rtc/android.md`
- `skills/agora/references/rtm/web.md`
These files contain stable, high-value inline examples. Edits require a verified reason and an updated eval case.

## Freeze-Forever Rule

Before adding any inline content, ask: **will this still be correct in 6 months without any updates?**

- **Yes** → put it inline (stable APIs, initialization sequences, gotchas)
- **No** → route to Level 2 fetch or an external link (REST API schemas, SDK changelogs, vendor configs, model names)

| Content type | Where it lives |
|---|---|
| RTC initialization, track management, event registration | Inline — `references/rtc/` |
| RTM messaging and presence patterns | Inline — `references/rtm/` |
| Token generation (RTC, RTM, AccessToken2) | Inline — `references/server/` (`server/` is token generation only — not ConvoAI SDKs) |
| ConvoAI version choice, V3 auth, lifecycle and gotchas | Inline — `references/conversational-ai/api-versions.md` |
| Global and CN version rules, recipe version rules | Inline — `references/conversational-ai/api-versions.md` |
| CLI engine version selection | Inline — `references/cli/quickstarts.md` |
| ConvoAI V2 to V3 server SDK migration | Inline — `references/conversational-ai/sdk-migration.md` |
| ConvoAI V2 gotchas and field-type rules | Inline — `references/conversational-ai/README.md` |
| ConvoAI V2 server SDK rules (auth modes, state machine, avatar+TTS) | Inline — `references/conversational-ai/server-sdks.md` |
| ConvoAI V2 auth flow (three-token distinction, sequence diagram) | Inline — `references/conversational-ai/auth-flow.md` |
| ConvoAI V2 Python SDK gotchas (sync/async, debug) | Inline — `references/conversational-ai/python-sdk.md` |
| ConvoAI V2 Go SDK gotchas (module path, context.Context) | Inline — `references/conversational-ai/go-sdk.md` |
| ConvoAI SDK code with client options or vendor classes (all languages) | Level 2 fetch or SDK README at the installed version |
| ConvoAI full request/response schemas | Level 2 fetch |
| TTS / ASR / LLM vendor configs and model names | Level 2 fetch |
| Cloud Recording REST API field details | Level 2 fetch |
| Error code listings | Level 2 fetch |
| Release notes and new parameters | Level 2 fetch |

## Naming Rule

Never use `shengwang-` prefixes. All paths, directory names, and skill names use Agora-branded identifiers. New product directories use the `agora-` prefix.

## Validation

Before suggesting any PR, run:

```bash
bash scripts/validate-skills.sh
skills-ref validate skills/agora
claude plugin validate ./.claude-plugin/marketplace.json --strict
claude plugin validate ./.claude-plugin/plugin.json
claude plugin validate ./skills --strict
claude plugin validate . --profile directory
```

Zero errors required. Plugin validation may emit the expected warning that this
contributor-only `CLAUDE.md` is not loaded as plugin context; that is the only
acceptable warning. The directory profile must report no findings (for example
`ICON_MISSING` or `PRIVACY_URL_MISSING`). CI enforces this from the `--json`
report, because `--strict` would also fail on the `CLAUDE.md` warning.
