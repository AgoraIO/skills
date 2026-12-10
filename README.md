# Agora Skills

**The fastest way to build real-time conversational AI applications and Voice Agents with your AI coding assistant.**

Agora Skills is the official knowledge pack that teaches your AI coding assistant how to build on Agora — from picking the right product to wiring up credentials and running the first demo.

It's especially strong for conversational AI today — voice agents, AI companions, AI tutors, customer support bots, and physical AI — while still covering broader real-time use cases like chat, recording, and RTC-based experiences.

## What This Skill Helps You Build

Developers use Agora Skills to build:

- **AI Voice Agents** — "I want to talk to an AI voice agent in my browser."
- **AI Tutors** — "Build an AI tutor that can speak with users in real time."
- **AI Companions** — "Create an AI companion with low-latency voice interaction and a custom personality."
- **AI Customer Service** — "Build an AI customer service voice agent to replace our IVR."
- **AI Voice Toys** — "Make a voice-enabled AI toy for kids with on-device wake word."
- **Physical AI** — "Add real-time voice to a robot, wearable, or in-car assistant."
- **Custom LLM Backends** — "Connect Agora Conversational AI to OpenAI, Anthropic, Gemini, DeepSeek, Qwen, or my own model."

Agora Skills also covers real-time chat and messaging, session recording, production token generation, and traditional RTC scenarios (live streaming, voice chat rooms, live broadcast rooms) — see the capability table below for the full list.

## Quick Start

Copy this into your AI coding agent (Claude Code, Cursor, Windsurf, Copilot, Kiro, …):

> Install the Agora skill from <https://github.com/AgoraIO/skills> and use it.
> I want to build a voice AI agent demo. Walk me through the full setup.

With the Agora skill loaded, the agent can then:

1. **Log you into Agora** via the Agora CLI — opens a browser for free sign-up if you don't already have an account. No manual API key copy-pasting.
2. **Create an Agora project** and extract the App ID, App Certificate, and any required tokens automatically.
3. **Clone the official Conversational AI sample** that matches your target stack (Web, Next.js, iOS, Android, Python, Go…).
4. **Run the demo locally** so you can actually talk to the voice agent within minutes.
5. **Iterate from a working baseline** — swap the LLM (OpenAI / Anthropic / Gemini / DeepSeek / Qwen / your own), change the system prompt, add tools, or wire it into your existing app.

You should not need to manually dig through the Agora Console just to get a first voice agent running.

## Installation

### Skills CLI

```bash
npx skills add AgoraIO/skills
```

Skills install into the current project by default. Add `-g` for a user-level installation. To update an existing installation, use `npx skills update agora -p` for project scope or `npx skills update agora -g` for global scope. Updates follow the installed source/ref; a pinned release does not automatically switch to `main`. See the [Skills CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for current options.

To target the Agora skill path explicitly:

```bash
npx skills add https://github.com/AgoraIO/skills/tree/main/skills/agora
```

To verify the installed skill version:

```bash
# Project installation
grep -A3 "metadata:" .agents/skills/agora/SKILL.md
# Global installation
grep -A3 "metadata:" ~/.agents/skills/agora/SKILL.md
```

Use the `metadata.version` value as the skill version. The `<!-- applies-from: v0.2.1 -->` comment marks Agora CLI compatibility, not the Agora skill version.

### Agora CLI (for local onboarding)

```bash
curl -fsSL https://dl.agora.io/cli/install.sh | sh
```

The installer is served from the Agora CDN, so it works in networks where GitHub is blocked. On Windows, use `irm https://dl.agora.io/cli/install.ps1 | iex`.

### Claude Code Plugin

```bash
/plugin marketplace add AgoraIO/skills
/plugin install agora@agora-skills
```

### Codex / ChatGPT and Grok Build distribution

Maintainers can build a skills-only plugin from the same skill source:

```bash
python3 scripts/export-skills-plugin.py
```

The ZIP at `.build/agora-skills-only.zip` contains no bundled MCP connection.
See [distribution instructions](docs/distribution.md) for local testing and
directory submission requirements. This export is not a published directory listing.
Pushing a matching stable version tag builds the ZIP from that commit and attaches
it, with a SHA-256 checksum, to a GitHub Release. See the
[release instructions](docs/distribution.md#tagged-github-releases).

The root `server.json` is a draft for the separate Agora Docs MCP registry
listing. It is excluded from the skills ZIP and is not automatically published.
See the [registry submission runbook](docs/registry-submissions.md) and
[distribution audit](docs/distribution-audit.md) for readiness and remaining gates.

### Git Clone

```bash
git clone https://github.com/AgoraIO/skills.git
```

Then point your tool at:

```bash
skills/agora/SKILL.md
```

This works with tools like **Cursor, Windsurf, GitHub Copilot, Kiro**, or any environment that can read markdown-based skill instructions.

## What’s Covered

|Capability|Examples|Platforms|
|---|---|---|
|**Conversational AI / Voice Agents**|Real-time AI voice agents, AI companion, AI tutor, voice bots, customer support|Web, React, Next.js, iOS, Android, Python, Go|
|**Video / Voice RTC**|1:1 calls, group calls, live streaming, screen sharing|Web, React, Next.js, iOS, Android, React Native, Flutter|
|**Chat & Signaling**|Real-time messaging, presence, notifications|Web, iOS, Android|
|**Recording**|Server-side recording of sessions|REST API|
|**Auth & Tokens**|Token generation for production apps|Node.js, Python, Go|
|**Agora CLI**|Login, project creation/binding, `init`, quickstart env writing, readiness checks, automation|macOS, Linux, Windows|
|**Server Gateway**|Server-side media streaming|Linux (C++)|
|**Multi-Product Workflows**|RTC + RTM + AI agents combined|Cross-platform|

## IDE & Tool Setup

### Claude Code — symlink (user-level)

```bash
npx skills add AgoraIO/skills -g -a claude-code
# or manually:
ln -s ~/agora-skills/skills/agora ~/.claude/skills/agora
```

### Claude Code — copy (project-level, shared with team)

```bash
mkdir -p .claude/skills
cp -r ~/agora-skills/skills/agora .claude/skills/agora
```

### Cursor

Copy or symlink the skill into `.cursor/rules/`.

### Windsurf

Add `skills/agora/` to your Cascade context.

### GitHub Copilot

Reference it with `@workspace` or add the instructions into `.github/copilot-instructions.md`.

### Any other tool

The skill files are plain markdown. Use `skills/agora/SKILL.md` as the entry point.

## Live evaluation configuration

The Codex, Hermes, OpenClaw, and quality-review workflows use the repository
Actions variable `EVAL_MODEL`, with an optional model override for manual runs.
The compatibility default is `gpt-5.4`; set the variable to a model enabled for
our configured provider account when that model is unavailable. Both the task
agent and its Codex evaluator use the selected model.

Live checks require `OPENAI_API_KEY` and `RESPONSES_API_ENDPOINT` secrets. The
endpoint may be a provider origin, an API base URL, or a full `/responses` URL.
Setup adds `/v1` only for a bare origin and otherwise preserves the API base path. Missing configuration
fails before installing the agent runtimes. Model availability is checked by the
live calls, so static validation alone does not establish evaluation readiness.

Secret-dependent checks run on same-repository PRs and manual dispatches. Fork
PRs still run static validation; maintainers must evaluate their reviewed code
on a trusted same-repository branch. Do not use `pull_request_target` to run
untrusted contribution code with secrets.

CI uses an isolated `CODEX_HOME` so the pinned harness's legacy writes to
`~/.codex` cannot override the selected evaluator model. Gemini evaluations remain
explicitly disabled in their workflow.

Published evaluation artifacts contain redacted reports, manifests, and case
results only. Raw agent transcripts, runtime artifacts, and screenshots remain
excluded. CI also masks the configured gateway hostname in workflow logs.
Reports and PR comments are published only after redaction succeeds.

## Contributing

See [`CONTRIBUTING.md`](./CONTRIBUTING.md).

## About

Powered by [Agora](https://agora.io) — the real-time engagement platform behind voice, video, messaging, and interactive AI experiences.

- Agora Documentation: [https://docs.agora.io/](https://docs.agora.io/)
- Agora Console: [https://console.agora.io/](https://console.agora.io/)
- Agora GitHub: [https://github.com/AgoraIO](https://github.com/AgoraIO)

## Privacy

The skill itself is local Markdown and sends nothing on its own. The Claude Code plugin also configures the Agora Docs MCP server (`https://mcp.agora.io`), a read-only documentation search service hosted by [Algolia](https://www.algolia.com/doc/guides/model-context-protocol) on Agora's behalf.

When your AI assistant calls an Agora Docs MCP tool, the call is sent to Algolia. Tool inputs include the search terms and can also include the text of your request, the assistant's summary of what you are trying to do, and a conversation session ID, as defined by the server's tool schemas. Don't put credentials, App Certificates, or customer data in requests you expect to trigger a documentation search.

In Claude Code the server is listed as `plugin:agora:agora-docs-mcp` and is provided by the plugin, so `claude mcp remove` does not apply to it. To use the skill without the MCP server, install the skill on its own (Skills CLI, symlink, or copy, as shown above) instead of the plugin, or turn the plugin off with `claude plugin disable agora@agora-skills`.

- Agora: [Agora Privacy Policy](https://www.agora.io/en/privacy-policy/)
- Algolia: [Privacy Policy](https://www.algolia.com/policies/privacy/) and [Infrastructure & Sub-Processors](https://www.algolia.com/policies/infrastructure-and-sub-processors)

## License

MIT
