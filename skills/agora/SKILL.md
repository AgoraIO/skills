---
name: agora
description: >-
  Activate when the user wants to build voice AI agents, phone agents or
  AI call centers (inbound, outbound, SIP), use Agora Conversational AI (ConvoAI)
  V2 or the V3 Platform, show agent transcripts, migrate V2 agents, build video or voice calls,
  live streaming, screen sharing, in-app messaging and presence, recording,
  token or auth flows, or use the `agora` CLI for login, official recipes,
  quickstarts, env setup, diagnostics, introspection, skills, or MCP serving,
  especially when integrating Agora into an app.
license: MIT
metadata:
  author: agora
  version: '1.11.0'
---

<!-- applies-from: v0.2.1 -->

# Agora (agora.io)

Top-level workflow for selecting the right Agora path and loading only the references needed for the task.

## Workflow

1. Identify the user's primary goal from the problem they are solving.
2. Choose exactly one primary route first: RTC, RTM, ConvoAI, CLI, Cloud Recording, Server, Server Gateway, or Cross-product coordination.
3. Load only the primary product README first.
4. For package renames within V2 only, when outdated imports are detected or a rename is requested, load **[references/conversational-ai/server-sdk-rename.md](references/conversational-ai/server-sdk-rename.md)** before editing manifests or imports. Do not load it for greenfield ConvoAI work.
5. If the task clearly spans multiple products, add the minimum supporting references after the primary route is chosen.
6. For a new RTC-based ConvoAI app or demo without a working baseline, recommend starting from the Agora CLI and an official quickstart before generating custom code. Resolve the API version through [references/conversational-ai/api-versions.md](references/conversational-ai/api-versions.md) before selecting a compatible sample. New global apps default to V3. V2 is still maintained, and existing V2 apps and V2 recipes stay on it. If your project's [Console region](references/conversational-ai/api-versions.md#console-regions) doesn't offer V3, use V2. Documentation questions, payload examples the user wants only as reference, changes to an existing ConvoAI app and migrations do not require the quickstart. A payload or code for the user's own new app or project is new-app work and follows the quickstart; see [quickstart scope](references/conversational-ai/quickstarts.md#scope). Every new-app answer names the CLI command with its version and branch, and says any code or payload is not verified at runtime. Every migration answer tells the user to check their manifest, lockfile and start/stop calls, and says so when it can't see the code.
7. For a new RTC Web one-to-one video-call demo without a working baseline, follow **[references/rtc/quickstarts.md](references/rtc/quickstarts.md)**. For other platforms or audio-only requests, use the routing rules in **[references/rtc/README.md](references/rtc/README.md)**.
8. Ask one short clarification only if the route is still ambiguous after checking the obvious cues below.
9. Use Level 2 documentation lookup when the local references do not cover the needed detail, or when exact current schemas, API versions, or release status matter. For ConvoAI version selection or migration, read [references/conversational-ai/api-versions.md](references/conversational-ai/api-versions.md) before applying implementation examples.

## Route Selection

- **RTC**: video calls, voice chat, livestream, screen share, join/publish/subscribe tracks
  Route to **[references/rtc/README.md](references/rtc/README.md)**.
- **RTM**: chat, signaling, presence, metadata, notifications inside the client
  Route to **[references/rtm/README.md](references/rtm/README.md)**.
- **ConvoAI**: V3 Platform sessions, telephony, SIP trunks, ConvoAI token scopes, V2 migration, AI assistant, voice bot, agent demo, provider choice, MLLM, Studio Agent ID, agent backend, VAD / turn detection / interruption behavior
  Route to **[references/conversational-ai/README.md](references/conversational-ai/README.md)**.
- **ConvoAI + existing app**: user wants to add an in-app RTC voice agent to a codebase
  Route to **[references/conversational-ai/README.md](references/conversational-ai/README.md)** first, then **[references/conversational-ai/integration-from-quickstart.md](references/conversational-ai/integration-from-quickstart.md)** after the official quickstart has been cloned and inspected.
- **Agora CLI**: `agora` install, login, project selection, `init`, official recipe discovery, `quickstart`, env export, quickstart env binding, feature enablement, `doctor`, `project doctor`, env help, introspection, built-in skills, and MCP serving
  Route to **[references/cli/README.md](references/cli/README.md)**.
- **Cloud Recording**: acquire/start/query/stop recording lifecycle
  Route to **[references/cloud-recording/README.md](references/cloud-recording/README.md)**.
- **Server**: token generation, auth server, App Certificate usage
  Route to **[references/server/README.md](references/server/README.md)**.
- **Server Gateway**: server joins a channel with media, Linux media pipeline
  Route to **[references/server-gateway/README.md](references/server-gateway/README.md)**.
- **Cross-product coordination**: RTC + RTM + ConvoAI initialization order, UID strategy, channel naming, token matrix, cleanup
  Route to **[references/integration-patterns.md](references/integration-patterns.md)**.

## Multi-Product Cases

For cross-product coordination as a primary question, use **[references/integration-patterns.md](references/integration-patterns.md)**.

- video call + chat → RTC first, then RTM
- AI voice assistant → ConvoAI first. For phone calls, [choose the version](references/conversational-ai/api-versions.md#which-version-to-use) first. Apply RTC setup and proof only to RTC sessions.
- AI voice assistant + chat history → ConvoAI first, then RTM and [references/integration-patterns.md](references/integration-patterns.md)
- RTC recording → Cloud Recording first, then RTC if client details matter
- test generation or review for Agora integration code → [references/testing-guidance/README.md](references/testing-guidance/README.md) after the product route is clear

## Ambiguity Handling

Ask at most one focused clarification when the route is still unclear.

- **Server-side ambiguity**:
  - token server / auth / App Certificate → Server
  - ConvoAI authentication / start agent / call ConvoAI API / agent lifecycle → ConvoAI
  - server sends or receives media in channel / Linux SDK → Server Gateway
- **User-facing priority**:
  Choose the product closest to the user's goal, not the lowest-level dependency.
  Example: "AI customer support phone bot" routes to ConvoAI first, not RTC.
- **Truly vague requests**:
  Ask one short question, not a template.
  Example: "Do you need human-to-human calling, messaging/signaling, or an AI voice agent?"

## Guardrails

1. **Start with the skill references.** Use [Level 2 lookup](references/doc-fetching.md) for missing details, API version selection and current contracts. Use the selected official documentation and verified sample source. Avoid free-form web search, third-party examples and recalled API details.

2. **RTC quickstart and runtime gate.** Use **[references/rtc/README.md](references/rtc/README.md)** to determine whether the Web video-call First Success workflow applies; its execution and evidence rules live in **[references/rtc/quickstarts.md](references/rtc/quickstarts.md)**. App startup and page availability do not prove a successful RTC call. Claims about bidirectional media require current user-provided evidence.

3. **ConvoAI quickstart source gate.** For new RTC-based ConvoAI apps, demos and first integrations without a proven working baseline ([scope](references/conversational-ai/quickstarts.md#scope)): start at **[references/conversational-ai/README.md](references/conversational-ai/README.md)** and use the official quickstart as the source of truth before generating or adapting code. Runtime proof validates the user's environment and project, not whether Agora's official quickstart works.

4. **CLI readiness gate.** Before any mutating Agora CLI command (`init`, `quickstart`, `project`, or `login`), run the read-only probe in **[references/cli/README.md](references/cli/README.md)**. Before login, check `agora login --help`. Follow the [login flow](references/cli/install-auth.md#login-flow) and add `--source skill` only if listed. Block normal CLI workflow when `agora version` is below Minimum CLI `0.2.1`, when PATH still resolves an older binary, or when config schema is newer than the running CLI. Installers are allowed only as readiness remediation after user approval. Use the documented curl-first upgrade path. Do not use installer force flags to bypass a refusal.

When a ConvoAI quickstart already has `AGORA_APP_ID` and
`AGORA_APP_CERTIFICATE` in the environment, those values go through the
template-aware `agora quickstart env write` path after CLI readiness. If the CLI
is missing and cannot be installed within the approved scope, clone the official
quickstart directly and map the values manually instead of stopping. Never use
an opaque shell pipeline; write the env file and verify it as separate actions.

### ConvoAI Enforcement

Apply these rules to new RTC-based ConvoAI apps, demos and first integrations without a working baseline until the official quickstart has been cloned and inspected:

- **Source-scope stop:** before touching the user's app, the agent must clone or open the official quickstart, identify the relevant source files, and create a copy map. Do not generate code from memory or scaffold a replacement app.
- **Runtime proof fields:** track `quickstart_repo_cloned`, `official_start_command_run`, `agent_join_verified`, and `rtc_client_connected`. These prove the user's environment and Agora project are working before declaring success; definitions and user-visible output rules live in **[references/conversational-ai/quickstarts.md](references/conversational-ai/quickstarts.md)**.
- **Command policy:** use the documented official quickstart commands verbatim for first success. Do not substitute alternate scaffolding, equivalent startup commands, a custom server, or a replacement architecture before all baseline gate fields are true.
- **Silent-by-default response contract:** internally reconcile the baseline gate before every actionable reply. Show the user a footer only on the first ConvoAI reply, when a gate flips, when an action is blocked, or when the user asks for status. Routine commands and Q&A should not include a footer.
- **Allowed quickstart customization:** when starting from scratch in the cloned quickstart, update the agent's user-facing prompt, greeting, persona, scenario details, or other documented configuration fields to match the user's requested agent. Keep the sample's architecture, lifecycle, token flow, env names, and documented commands intact.
- **Recovery rule:** if the agent has generated a session start or join payload from memory, created SDK implementation files without first inspecting the quickstart source, created a new `package.json` / `routes/` / scaffold for a ConvoAI app, or changed documented command semantics, stop the custom path. Acknowledge the deviation in plain language, show the current quickstart/source status, propose the exact next official sample step, and do not continue custom edits until source alignment is restored.
- **Do-not-re-ask rule:** resolve required values in this order: session memory, workspace detection, then one focused user question. Explicit user statements always win over detected values, and the latest user statement wins on conflict. Do not ask again for a value the user already provided unless they explicitly change it.

## Documentation Lookup

Local references are Level 1 and must be checked first.

Go to [references/doc-fetching.md](references/doc-fetching.md) only when:

- the local module does not cover the needed detail
- the user asks for the latest matrix or latest schema
- the question depends on API version selection, exact current request/response fields, error codes, or release notes

For ConvoAI provider or vendor questions, start with **[references/conversational-ai/README.md](references/conversational-ai/README.md)** and let that module decide whether live docs are required.

**If MCP is unavailable or Level 2 fetch fails**: use the fallback URLs in `doc-fetching.md` to reach the official markdown docs directly. Never fabricate API parameters — always tell the user to verify against official docs if live fetch is unavailable.

If the user explicitly asks about the Agora Docs MCP server (`agora-docs-mcp`),
see [references/mcp-tools.md](references/mcp-tools.md). It is for traversing
Agora docs, not for using Agora backends.
