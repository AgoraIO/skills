# Agora Conversational AI Engine

REST API-driven voice AI agents. Create agents that join RTC channels and converse with users via speech. Front-end clients connect via RTC+RTM.

> **HARD GATE:** For implementation or demo requests without a working ConvoAI baseline, use [quickstarts.md](quickstarts.md) as the source of truth. Resolve an explicit API-track or preview request through [api-versions.md](api-versions.md) before selecting the sample. Documentation and migration reviews do not require running a demo. Do not generate code from memory, scaffold a replacement project, or invent custom architecture. Runtime proof validates the user's environment and Agora project before declaring success.
>
> **OFFICIAL SOURCE FIRST:** When the user wants to try ConvoAI, build a demo, or prototype a voice AI agent, always clone or inspect the official sample repo first. Use its source files and documented startup commands for the first-success path. Do not replace the flow with a self-built implementation. Do not use web search for Agora integration details — use only the skill reference files.
>
> **POLICY CHECK:** Generating `package.json`, backend routes, UI/client code, SDK implementation files, or `/join` payloads from memory before inspecting the official quickstart source is a policy violation. In user-visible replies, explain this in plain language: "I need to pull this from the official quickstart first, then adapt it to your app."

For API migration, preview, or exact API-version questions, read
[api-versions.md](api-versions.md) before the implementation routes below.
A documentation review does not require starting a quickstart.

## Routing: Classify the Request

The key question: does the user already have a **working ConvoAI baseline**?

- **Working baseline** = an Agora ConvoAI agent has already been started successfully end to end, and the client can join the same RTC channel and interact with it.
- **Not a working baseline** = only RTC code exists, a sample repo is cloned but not proven, env vars are present, or the user only knows the target backend language.

| Mode | When | Route to |
|---|---|---|
| `quickstart` | New project, first demo, wants the official baseline, or has a cloned sample that is not proven end to end | [quickstarts.md](quickstarts.md) |
| `integration` | Has an existing application or multi-project workspace and wants ConvoAI added | [quickstarts.md](quickstarts.md) to clone/inspect the official source, then [integration-from-quickstart.md](integration-from-quickstart.md) for app integration |
| `backend-implementation` | Working baseline confirmed, now needs server code or lifecycle/auth changes | [server-sdks.md](server-sdks.md), [python-sdk.md](python-sdk.md), [go-sdk.md](go-sdk.md), or [auth-flow.md](auth-flow.md) |
| `server-sdk-rename` | Existing project uses outdated server SDK package/module names, or user asks to migrate | [server-sdk-rename.md](server-sdk-rename.md) |
| `client-customization` | Working baseline confirmed, now needs transcripts, hooks, UI, or mobile client work | [agent-toolkit.md](agent-toolkit.md), [agent-client-toolkit-react.md](agent-client-toolkit-react.md), [agent-ui-kit.md](agent-ui-kit.md), [agent-toolkit-ios.md](agent-toolkit-ios.md), [agent-toolkit-android.md](agent-toolkit-android.md) |
| `studio-agent` | The user already has an Agora Studio Agent ID and wants to reuse that Studio-managed agent config | [quickstarts.md](quickstarts.md), then [conversational-ai-studio.md](conversational-ai-studio.md) |
| `advanced-feature` / `debugging` / `ops-hardening` | Working baseline confirmed, wants custom LLM, memory, webhooks, production hardening, or error diagnosis | Start in this file, then route to the relevant reference below |
| `architecture` / `call sequence` / `how does ConvoAI work` | Needs system overview, init order, token roles, or start/stop lifecycle before implementation | [architecture.md](architecture.md) |

### Routing Rules

- For a new demo without a working baseline, read this file and [quickstarts.md](quickstarts.md). Resolve an explicit API-version or preview request through [api-versions.md](api-versions.md) before choosing a compatible sample.
- While quickstart is unresolved, do **not** generate `/join` payloads, propose a custom project structure, or jump straight into SDK code.
- Existing RTC code, a checked-out repo, or a cloned quickstart is not enough to skip quickstart; the ConvoAI path must already work once.
- If the user has an existing app, classify the request as `integration`: first clone or inspect the official quickstart as source, then use [integration-from-quickstart.md](integration-from-quickstart.md) to detect the app shape, produce a copy map, and adapt only the needed pieces. Runtime proof should happen before declaring the integration works, but the reason for the quickstart is source alignment, not proving Agora's sample exists.
- Before generating server SDK install or import changes in an existing codebase, scan dependency manifests and import strings. If outdated server SDK names are present, load [server-sdk-rename.md](server-sdk-rename.md) first, apply the rename map, then continue in [server-sdks.md](server-sdks.md) / [python-sdk.md](python-sdk.md) / [go-sdk.md](go-sdk.md).
- For `integration`, detect first and ask last: use session memory, then read-only workspace detection, then one focused question only if required. Do not re-ask for values the user already provided.
- Follow the silent-by-default response contract and recovery rule from [../../SKILL.md](../../SKILL.md) and [quickstarts.md](quickstarts.md): check the baseline gate internally on every actionable reply, but show user-facing state only on first reply, gate flips, blocked actions, or status requests.
- If the user explicitly says the baseline already works, skip quickstart and route directly to the relevant implementation file.
- If the user explicitly says they already have an **Agora Studio Agent ID** from `https://console.agora.io/studio/agents`, treat that as a dedicated ConvoAI path rather than re-running the provider-choice flow.
- If the user needs Java, Ruby, PHP, C#, or another non-SDK backend language, use [auth-flow.md](auth-flow.md) after the quickstart path is chosen.
- If the user asks to use the CLI to speed up ConvoAI onboarding, keep the request in the ConvoAI path first. Use the CLI as an onboarding helper for login, project binding, official quickstart cloning, env writing, feature readiness, and `project doctor`, then continue the ConvoAI quickstart.
- For the first-success gate, treat the sample README commands as exact. If a documented command fails because of sandbox, permission, port-binding, filesystem, or network restrictions, re-run the exact documented command with escalation if available. Do not add flags, host overrides, alternate entrypoints, or equivalent replacement commands.
- When starting from scratch in the official quickstart, it is allowed and expected to update the agent's prompt, greeting, persona, scenario details, or documented join/config fields to match the user's requested agent. Keep the sample architecture, env names, token flow, lifecycle, and documented commands intact.

## Fast Onboarding With Agora CLI

For `quickstart` and `integration` mode, the fastest first-mile path is often:

0. run **[CLI readiness](../cli/README.md#cli-readiness-agents)** — version gate, upgrade if below Minimum CLI `0.2.1`, confirm PATH before any mutating CLI command
1. use `agora init <name> --template <template> --json` for a new official quickstart, or `agora quickstart env write` to bind an existing official quickstart
2. use the Agora CLI to verify login, current project, `convoai` feature readiness, and other basic project checks such as App ID/App Certificate presence
3. run `project doctor` to catch missing setup early
4. then run the official sample's documented startup commands until the agent joins a real RTC channel and completes one end-to-end conversation

Use the CLI references as the source of truth for command details:

- [../cli/README.md](../cli/README.md)
- [../cli/quickstarts.md](../cli/quickstarts.md)
- [../cli/env.md](../cli/env.md)
- [../cli/projects.md](../cli/projects.md)
- [../cli/doctor.md](../cli/doctor.md)

Important:

- a healthy CLI readiness check does **not** replace a working ConvoAI baseline
- the CLI can help clone or bind an official quickstart, verify login, project context, feature readiness, App Certificate presence, and basic project config, but it does **not** by itself prove RTM runtime availability or sample-ready status
- for the full combined onboarding flow, use the matching path in [quickstarts.md](quickstarts.md) once the baseline path is clear

## SDK vs. Direct REST API

**Default to the SDK for the user's backend language.** The TypeScript, Go, and Python SDKs wrap the REST API and handle auth, token generation, and session lifecycle automatically.

| Backend language | Path |
|---|---|
| TypeScript / Node.js | `agora-agents` — see [server-sdks.md](server-sdks.md) |
| Python | `agora-agents` (import `agora_agent`) — see [python-sdk.md](python-sdk.md) |
| Go | `github.com/AgoraIO/agora-agents-go` — see [go-sdk.md](go-sdk.md) |
| Java, Ruby, PHP, C#, other | Call the REST API directly — see [auth-flow.md](auth-flow.md) |

Direct REST API use is fully supported for languages without an SDK. The [auth-flow.md](auth-flow.md) file covers the end-to-end auth and token flow for REST API implementors. If the user has an SDK available, start with that instead — the SDK eliminates the need to manually build tokens for the ConvoAI server.
Select a compatible SDK and live OpenAPI schema using [api-versions.md](api-versions.md). Do not assume these bundled SDK examples apply to a different API track.

## Architecture

For system components, call sequence, initialization order, token roles, agent lifecycle, and stop/cleanup flow, read **[architecture.md](architecture.md)** first.

Quick overview:

```text
Your Server (REST API calls)
    ↓ start conversation with verified config
Agora ConvoAI Engine
    ↓ creates agent
Agent joins RTC channel ←→ Front-end client (RTC + RTM)
    ↓                           ↓
ASR → LLM → TTS             Receives audio + transcripts
```

Cross-product RTC + RTM coordination: [../integration-patterns.md](../integration-patterns.md).

## Documentation Lookup

The bundled references in this file cover gotchas, generation rules, and the stable
behavioral contracts. Read the relevant local ConvoAI reference first, then use Level 2
when detail is missing or exact current schemas, API versions, or release status matter.

For vendor/provider questions, use the official current provider docs as the source of truth
once the question moves beyond the default quickstart combo. The bundled quickstart references
are still the right source for the first-success default path, but the current provider matrix,
vendor availability, beta status, and vendor-specific configs should come from live docs.

For content that still needs live docs after the local check, use Level 2:

1. Fetch `https://docs.agora.io/llms.txt`
2. Scan for a URL matching your topic (e.g., `conversational-ai`, `quick-start`, `rest-api`)
3. Fetch that URL

Common topics to fetch via Level 2 after the local reference check: quick-start code (Python, Go, Java), provider matrices, vendor-specific configs, full request/response schemas, newly changed vendor configs, error code listings.

For exact request/response schemas, use the OpenAPI link from the selected API
version, following [api-versions.md](api-versions.md). A live schema for one version
is not authoritative for another version.

See [../doc-fetching.md](../doc-fetching.md) for the full procedure.

## Authentication and Lifecycle

Use [auth-flow.md](auth-flow.md) for token-role separation in the existing
integration, then verify authentication against the selected API version.
Keep privileged credentials on the server. Fetch hosts, supported auth modes,
status enums, and endpoint schemas from live docs rather than copying a catalog
into this routing file.

## Gotchas & Quirks

Keep these operational checks while taking exact API fields from the selected version:

- **Do not mix configuration and runtime identifiers.** See [api-versions.md](api-versions.md); a Studio configuration, saved agent, and running session may be different resources.
- **Accepted startup is not proof of media readiness.** Wait for runtime agent events and media evidence before declaring the conversation working.
- **Check update semantics before patching configuration.** An endpoint may replace a nested object rather than merge it; preserve required existing values using that version's schema.
- **RTM identity must match the token subject.** Do not mint a token for one identity and log in as another. Use the official sample's channel and transport configuration.
- **Control-plane enablement is not runtime proof.** Retry transient readiness failures within a bounded interval, then diagnose the service response rather than endlessly repeating setup.
- **Verify input audio before tuning VAD or interruption.** Follow [audio-input-diagnostics.md](audio-input-diagnostics.md) to check sample format, real-time cadence, and echo.
- **Look up volatile details.** Concurrency limits, model/provider settings, event flags, auth support, error shapes, and enums belong in the current docs, not a version-independent skill rule.

For test setup and mocking patterns, see [references/testing-guidance/README.md](../testing-guidance/README.md).

## Reference Files

Use the file that matches what the user is building:

| User's question / task | Read this file |
|---|---|
| How ConvoAI works — components, call sequence, init order, lifecycle, start/stop flow | [architecture.md](architecture.md) |
| No working ConvoAI baseline yet — choose the baseline path, setup order, and readiness gates | [quickstarts.md](quickstarts.md) |
| Existing app integration — detect app shape, create a copy map, and adapt from the official baseline after first success | [integration-from-quickstart.md](integration-from-quickstart.md) |
| Node.js/Python/Go backend — starting agent, auth, session lifecycle | [server-sdks.md](server-sdks.md) |
| Python SDK specifics (async, deprecations, debug) | [python-sdk.md](python-sdk.md) |
| Go SDK specifics (context, builder, status constants) | [go-sdk.md](go-sdk.md) |
| Supported vendors and current vendor-specific configs | Fetch the official ConvoAI provider docs after reading this file |
| Existing Agora Studio Agent ID from `console.agora.io/studio/agents` | [conversational-ai-studio.md](conversational-ai-studio.md) |
| Auth flow, token types, direct REST API (non-SDK languages) | [auth-flow.md](auth-flow.md) |
| Full working demo app architecture, profiles, MLLM/Gemini | [agent-samples.md](agent-samples.md) |
| Web/React client: transcripts, agent state, sendText, interrupt | [agent-toolkit.md](agent-toolkit.md) |
| React hooks in depth (useTranscript, useAgentState, provider) | [agent-client-toolkit-react.md](agent-client-toolkit-react.md) |
| React UI components (voice visualizer, chat UI, video) | [agent-ui-kit.md](agent-ui-kit.md) |
| iOS client: ConversationalAIAPIImpl, Swift | [agent-toolkit-ios.md](agent-toolkit-ios.md) |
| Android client: ConversationalAIAPIImpl, Kotlin | [agent-toolkit-android.md](agent-toolkit-android.md) |
| Custom LLM backend: RAG, tool calling, conversation memory | [server-custom-llm.md](server-custom-llm.md) |
| Persistent per-user memory via MCP | [server-mcp.md](server-mcp.md) |
| VAD, turn detection, or interruption unreliable; custom audio capture, embedded hardware, or ALSA input | [audio-input-diagnostics.md](audio-input-diagnostics.md) |

## REST API Reference

Use [api-versions.md](api-versions.md) to locate the selected API's reference and
schema before implementing start, stop, update, query, speech, or history calls.
Do not reuse endpoint paths or resource IDs from a different API track.

## Production: Platform Webhooks

The ConvoAI platform can POST event notifications to your server endpoint when agent state changes. These are distinct from:

- The SDK's in-process `session.on()` events (fire in your Node.js/Python/Go process)
- The client toolkit's `AGENT_STATE_CHANGED` event (fires in the browser via RTM)

Webhooks are the correct pattern for **production stateless deployments** where you do not hold the `AgentSession` object in memory between requests. Your server receives a POST when agent state changes, correlates using the running conversation identifier defined by the selected API, and updates your application state accordingly.

Webhook payload schemas, registration, and agent/provider configuration are
version-specific. Fetch the relevant pages and release notes from the selected
documentation index through [api-versions.md](api-versions.md).
