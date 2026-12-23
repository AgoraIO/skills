# Agora Conversational AI

For V3, Platform sessions, V2 maintenance, migrations, MLLM or exact API questions,
start with [API versions](api-versions.md). It also decides the version when the user
does not name one. Tell the user which version you chose. Answer documentation and migration
reviews directly without running a demo. For implementation, select the matching
API and official guide or sample before applying any examples below.

**Platform (V3)** is the default for new global apps and uses the [session lifecycle and SDK references](api-versions.md).
The bundled join-based backend, auth and architecture examples describe **V2**, which is still maintained. Use them for V2 apps and V2 recipes. If your project's Console region doesn't offer V3, see [Console regions](api-versions.md#console-regions). Do not
push a V2 app to upgrade. For either version,
keep privileged credentials on the server and verify current provider settings,
webhook schemas and operation details via [live lookup](../doc-fetching.md).

For **telephony**, [choose the version](api-versions.md#which-version-to-use) first. On V3, the server SDKs require Basic credentials for phone calls. On V3, follow [transport and authentication](api-versions.md#v3-transport-and-authentication) for phone setup and call verification. In mixed apps apply the RTC baseline below only to the RTC path.

## Routing for RTC integrations

The key question: does the user already have a **working ConvoAI baseline**?

- **Working baseline** = an Agora ConvoAI agent has already been started successfully end to end, and the client can join the same RTC channel and interact with it.
- **Not a working baseline** = only RTC code exists, a sample repo is cloned but not proven, env vars are present, or the user only knows the target backend language.

| Mode | When | Route to |
|---|---|---|
| `quickstart` | New project, first demo, wants the official baseline, or has a cloned sample that is not proven end to end | [quickstarts.md](quickstarts.md) |
| `integration` | Has an existing application or multi-project workspace and wants ConvoAI added | [quickstarts.md](quickstarts.md) to clone/inspect the official source, then [integration-from-quickstart.md](integration-from-quickstart.md) for app integration |
| `platform` | V3 backend, Studio, session lifecycle or migration | [API versions](api-versions.md) and [SDK migration](sdk-migration.md) for V2 upgrades |
| `backend-implementation` (V2) | Working baseline confirmed, now needs server code or lifecycle/auth changes | [server-sdks.md](server-sdks.md), [python-sdk.md](python-sdk.md), [go-sdk.md](go-sdk.md), or [auth-flow.md](auth-flow.md) |
| `server-sdk-rename` | Existing project uses outdated server SDK package/module names, or user requests a package rename | [server-sdk-rename.md](server-sdk-rename.md) |
| `client-customization` | Working baseline confirmed, now needs transcripts, hooks, UI, or mobile client work | [agent-toolkit.md](agent-toolkit.md), [agent-client-toolkit-react.md](agent-client-toolkit-react.md), [agent-ui-kit.md](agent-ui-kit.md), [agent-toolkit-ios.md](agent-toolkit-ios.md), [agent-toolkit-android.md](agent-toolkit-android.md) |
| `studio-agent` | The user already has an Agora Studio Agent ID and wants to reuse that Studio-managed agent config | [conversational-ai-studio.md](conversational-ai-studio.md) to identify which Studio created it |
| `advanced-feature` / `debugging` / `ops-hardening` | Working baseline confirmed, wants custom LLM, memory, webhooks, production hardening, or error diagnosis | Start in this file, then use the matching version’s reference |
| `architecture` (V2) / `call sequence` / `how does ConvoAI work` | Needs system overview, init order, token roles, or start/stop lifecycle before implementation | [architecture.md](architecture.md) |

### Routing Rules

- For a new demo without a working baseline, read this file and [quickstarts.md](quickstarts.md). Resolve the version through [api-versions.md](api-versions.md) before choosing a compatible sample.
- While a new app's quickstart is unresolved, do **not** generate start requests for it, propose a custom project structure, or jump straight into SDK code.
- Documentation questions, payload or code examples the user wants only as reference, changes to an app that already runs ConvoAI, and migrations skip the quickstart. A payload or code for the user's own new app or project is new-app work: read [quickstarts.md](quickstarts.md) first. See [quickstart scope](quickstarts.md#scope).
- Existing RTC code, a checked-out repo, or a cloned quickstart is not enough to skip quickstart; the ConvoAI path must already work once.
- If the user has an existing app, classify the request as `integration`: first clone or inspect the official quickstart as source, then use [integration-from-quickstart.md](integration-from-quickstart.md) to detect the app shape, produce a copy map, and adapt only the needed pieces. Runtime proof should happen before declaring the integration works, but the reason for the quickstart is source alignment, not proving Agora's sample exists.
- For V2, before generating server SDK install or import changes in an existing codebase, scan dependency manifests and import strings. If outdated server SDK names are present, load [server-sdk-rename.md](server-sdk-rename.md) first, apply the rename map, then continue in [server-sdks.md](server-sdks.md) / [python-sdk.md](python-sdk.md) / [go-sdk.md](go-sdk.md).
- For `integration`, detect first and ask last: use session memory, then read-only workspace detection, then one focused question only if required. Do not re-ask for values the user already provided.
- Follow the silent-by-default response contract and recovery rule from [../../SKILL.md](../../SKILL.md) and [quickstarts.md](quickstarts.md): check the baseline gate internally on every actionable reply, but show user-facing state only on first reply, gate flips, blocked actions, or status requests.
- If the user explicitly says the baseline already works, skip quickstart and route directly to the relevant implementation file.
- If the user already has an **Agora Studio Agent ID**, treat that as a dedicated ConvoAI path rather than re-running the provider-choice flow. Use [conversational-ai-studio.md](conversational-ai-studio.md) to match it to the right API.
- For V2, if the user needs Java, Ruby, PHP, C#, or another non-SDK backend language, use [auth-flow.md](auth-flow.md) after the quickstart path is chosen. For V3, follow [API versions](api-versions.md#webhooks-tools-and-custom-llm).
- If the user asks to use the CLI to speed up ConvoAI onboarding, keep the request in the ConvoAI path first. Use the CLI as an onboarding helper for login, project binding, official quickstart cloning, env writing, feature readiness, and `project doctor`, then continue the ConvoAI quickstart.
- For the first-success gate, treat the sample README commands as exact. If a documented command fails because of sandbox, permission, port-binding, filesystem, or network restrictions, stop and report the exact failure. Ask the user whether to retry the same documented command with the minimum additional environment access required, and retry only after explicit approval. Do not add flags, host overrides, alternate entrypoints, or equivalent replacement commands.
- When starting from scratch in the official quickstart, it is allowed and expected to update the agent's prompt, greeting, persona, scenario details, or documented configuration fields to match the user's requested agent. Keep the sample architecture, env names, token flow, lifecycle, and documented commands intact.

## Quickstart setup

Follow [CLI readiness](../cli/README.md#cli-readiness-agents) before using the
CLI to clone or bind a compatible template, check feature readiness and run
`project doctor`. Follow [quickstarts.md](quickstarts.md) through a real conversation.

## Gotchas & Quirks

Keep these operational checks while taking exact API fields from the selected version:

- **Do not mix configuration and runtime identifiers.** See [api-versions.md](api-versions.md); a Studio configuration, saved agent, and running session may be different resources.
- **Accepted startup is not proof of media readiness.** Wait for runtime agent events and media evidence before declaring the conversation working.
- **Check update semantics before patching configuration.** An endpoint may replace a nested object rather than merge it; preserve required existing values using that version's schema.
- **RTM identity must match the token subject.** Do not mint a token for one identity and log in as another. Use the official sample's channel and transport configuration.
- **Control-plane enablement is not runtime proof.** Retry transient readiness failures within a bounded interval, then diagnose the service response rather than endlessly repeating setup.
- **Verify input audio before tuning VAD or interruption.** Follow [audio-input-diagnostics.md](audio-input-diagnostics.md) to check sample format, real-time cadence, and echo.
- **Look up volatile details.** Concurrency limits, model/provider settings, event flags, auth support, error shapes, and enums belong in the current docs, not a version-independent skill rule.

### V2 gotchas

These apply to the join-based API only. For V3 see [V3 gotchas](api-versions.md#v3-gotchas).

- **`agent_rtc_uid` is a string, not an int.** Pass `"0"` for auto-assignment, not `0`.
- **`remote_rtc_uids` is an array of strings.** Use `["*"]` to subscribe to all users, not `"*"`.
- **Agent `name` must be unique per project.** Add a short random suffix. On a 409 name
  collision, generate a new name before retrying.
- **`/update` overwrites `params` entirely.** Sending only `max_tokens` erases `model` and
  everything else in `params`. Always send the full object.
- **The token identity must match `agent_rtc_uid`.** See [auth-flow.md](auth-flow.md).
- **RTM events need two join flags.** Set both `advanced_features.enable_rtm: true` and
  `parameters.data_channel: "rtm"`. Metrics and error events have their own flags.
- **The RTM channel name equals the RTC channel name.** Subscribe the client to the
  same name passed in `properties.channel`.
- **Tools need `advanced_features.enable_tools: true`**, including MCP tools.
- **MLLM uses `location`, not `region`**, in the join payload and the sample env vars.
- **A custom LLM can block interruption.** See [first-chunk metadata](server-custom-llm.md#v2-gotchas).

For test setup and mocking patterns, see [references/testing-guidance/README.md](../testing-guidance/README.md).

## V3 tasks

| User's question / task | Go to |
|---|---|
| Version choice, auth, lifecycle, gotchas, MLLM | [api-versions.md](api-versions.md) |
| Upgrade a V2 server SDK integration | [sdk-migration.md](sdk-migration.md) |
| Console regions, recipes, or staying on V2 | [Which version to use](api-versions.md#which-version-to-use) |
| Find a V3 sample | [Find a matching sample](api-versions.md#find-a-matching-sample) |
| Phone numbers, inbound, outbound, campaigns | [Telephony only](api-versions.md#telephony-only) |
| Webhooks, custom LLM, MCP, languages without an SDK | [Webhooks, tools and custom LLM](api-versions.md#webhooks-tools-and-custom-llm) |
| Transcripts and agent state in a client | [Client support on V3](agent-toolkit.md#api-version-support) |

## Reference files

Backend implementation files target V2 and say so at the top. For V3 backends use the table above.

| User's question / task | Read this file |
|---|---|
| How ConvoAI works — components, call sequence, init order, lifecycle, start/stop flow | [architecture.md](architecture.md) |
| No working ConvoAI baseline yet — choose the baseline path, setup order, and readiness gates | [quickstarts.md](quickstarts.md) |
| Existing app integration — detect app shape, create a copy map, and adapt from the official baseline after first success | [integration-from-quickstart.md](integration-from-quickstart.md) |
| Node.js/Python/Go backend — starting agent, auth, session lifecycle | [server-sdks.md](server-sdks.md) |
| Python SDK specifics (sync/async pairing, gotchas) | [python-sdk.md](python-sdk.md) |
| Go SDK specifics (module path, context, gotchas) | [go-sdk.md](go-sdk.md) |
| Supported vendors and current vendor-specific configs | Fetch the official ConvoAI provider docs after reading this file |
| Existing Agora Studio Agent ID from `console.agora.io/studio/agents` | [conversational-ai-studio.md](conversational-ai-studio.md) |
| Auth flow, token types, direct REST API (non-SDK languages) | [auth-flow.md](auth-flow.md) |
| V2 demo app architecture, profiles, MLLM/Gemini | [agent-samples.md](agent-samples.md) |
| Web/React client: transcripts, agent state, sendText, interrupt | [agent-toolkit.md](agent-toolkit.md) |
| React hooks in depth (useTranscript, useAgentState, provider) | [agent-client-toolkit-react.md](agent-client-toolkit-react.md) |
| React UI components (voice visualizer, chat UI, video) | [agent-ui-kit.md](agent-ui-kit.md) |
| iOS client: ConversationalAIAPIImpl, Swift | [agent-toolkit-ios.md](agent-toolkit-ios.md) |
| Android client: ConversationalAIAPIImpl, Kotlin | [agent-toolkit-android.md](agent-toolkit-android.md) |
| Custom LLM backend: RAG, tool calling, conversation memory | [server-custom-llm.md](server-custom-llm.md) |
| Persistent per-user memory via MCP | [server-mcp.md](server-mcp.md) |
| VAD, turn detection, or interruption unreliable; custom audio capture, embedded hardware, or ALSA input | [audio-input-diagnostics.md](audio-input-diagnostics.md) |

## Webhooks

For stateless backends, correlate verified webhooks with the running conversation.
Distinguish server notifications from SDK callbacks and client RTM events.
Check registration, verification and event schemas in the guide for your version:
[V2 webhooks](https://docs.agora.io/en/ai/v2/build/handle-runtime-events/webhooks) or
[Platform webhooks](https://docs.agora.io/en/ai/build/handle-runtime-events/webhooks).
