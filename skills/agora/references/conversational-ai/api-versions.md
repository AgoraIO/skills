# Conversational AI API versions

## Select the target

| Skill name | Docs label | Model | Start here |
|---|---|---|---|
| **V3 / Conversational AI Platform** | Platform | Saved or inline agents run as sessions | [Platform guides](https://docs.agora.io/en/ai), [REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai) |
| **V2 / join-based Voice Agent** | Legacy | `/join` returns a runtime `agent_id` | [V2 guides](https://docs.agora.io/en/ai/v2), [V2 REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/v2) |

V3 is generally available and is the default for new work. Trust the version banner
on the page: V3 took over URLs that used to serve V2, so an old link or bookmark can
open the other version's page.

### Which version to use

| Request | Version |
|---|---|
| Names V3 or Platform | V3 |
| New work, no version named, including phone agents | V3 |
| Existing integration | The version its requests, lockfile and sample revision already use. If the user asks for another target, explain the mismatch before adapting code |
| Needs a region or feature that V3 does not support | V2 if it documents support. Say why, and that V2 is the legacy API. Check mainland China, geofencing, selective attention locking and Studio pipeline IDs before choosing V3 |

**Tell the user which version you chose.** Check the [release notes](https://docs.agora.io/en/ai/release-notes)
for availability and limits. An SDK package or sample can lag behind the API, so
[verify both](#verify-before-generating-code) before writing code.

## V3 transport and authentication

Choose the transport per conversation. Check the [Platform authentication guide](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/authentication)
and [session reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/start-session)
before writing code. Keep REST credentials, App Certificates and agent tokens
on the server. Never log authorization headers or send them to an app client.

### Telephony only

Prefer HTTPS Basic authentication for inbound calls, outbound calls and campaigns.
Use the **Customer ID** and **Customer Secret** from the Agora Console REST API
credentials to build `Authorization: Basic <base64(Customer ID:Customer Secret)>`
on the server. The App ID identifies the project and cannot replace the Customer ID.
This flow needs no App Certificate, RTC channel, channel token or RTC/RTM client.

Basic credentials are long-lived and reach every project on the account. Store
them in a secret manager and rotate them. If that scope is too broad, direct REST
calls also accept a ConvoAI-only token, which is scoped to one project.

- Follow the [phone setup guide](https://docs.agora.io/en/ai/build/phone-calls/import-phone-numbers)
  for the carrier number and SIP trunk. [Route inbound calls](https://docs.agora.io/en/ai/build/phone-calls/route-inbound-calls) to the saved agent.
- For single calls and batches, follow [outbound calls and campaigns](https://docs.agora.io/en/ai/build/phone-calls/outbound-calls-campaigns).
- **`transport.from` is not a phone number.** It takes the imported number's
  `number_id` (a UUID). `transport.to` takes the destination in E.164 format.
- Verify an answered call and two-way conversation before claiming end-to-end
  success. A session ID, a running session or ringing alone is insufficient.

### RTC and mixed deployments

Prefer token authentication for web or native RTC sessions. Sign AccessToken2
on the server with the project App ID and App Certificate.

- **RTC start or renewal** — The standard `ConvoAITokenBuilder` path includes
  ConvoAI, RTC and RTM services. Use that agent token in the `Authorization: agora token="<token>"`
  header and `transport.token`. Its channel and UID must match the transport.
  Alternatively, use separate credentials for REST and the agent's RTC channel
  access. Basic auth alone cannot grant channel access.
- **Telephony and management operations** — A ConvoAI-only token is enough for
  direct REST. Omit RTC transport fields on phone calls even in a mixed app.
- **SDK clients** — The server SDKs are stricter than REST. They require Basic
  credentials for phone numbers, outbound calls and campaigns. For an app with both
  transports, create one token client for RTC and one Basic client for phone calls.
  Never combine an explicit auth token and Basic credentials on one client.
- **App clients** — Issue separate user tokens for their RTC and optional RTM
  access. A legacy RTC + RTM token lacks the ConvoAI service for V3 REST auth.
  Verify service support in the installed builder and SDK before using examples.

## V3 lifecycle and migration from V2

For an existing server SDK integration, use the [SDK migration checklist](sdk-migration.md).

1. Choose a saved agent for reusable configuration. Create it once or reuse a
   verified agent in the same project. For per-call inline configuration, check
   [ephemeral sessions](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/start-ephemeral-session).
   This is the closest fit for an app that builds its V2 configuration on every call.
2. For app sessions and outbound calls, [start a session](https://docs.agora.io/en/ai/get-started/start-stop-agent)
   on the server. Supply only the selected transport’s fields. Before reusing a Studio
   agent, [check which Studio created it](conversational-ai-studio.md).
   Keep provider credentials server-side and follow the selected guide for managed
   models or provider secret references.
3. In Platform, `agent_id` identifies saved configuration. Track the
   `agent_session_id` from the start response or verified session events. Update persistence, client responses,
   webhook correlation, logging and test fixtures that assumed a V2 runtime ID.
   Some official samples return the session ID in a field named `agent_id`. Check what it holds.
   Two simultaneous calls using one agent must be independently controllable.
4. Verify RTC presence or phone answer and actual media exchange. A successful
   start response alone proves neither.
5. [Stop the session](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/stop-session)
   by its runtime ID if still active after hangup or failure. Stopping is asynchronous, so
   confirm the final status. Preserve the saved agent. During rollout,
   retain the API version with each active call so V2 calls finish on V2.

For an RTC client, know the user's UID before starting the session. If the RTC
SDK assigns the UID, join first, then start. See [initialization order](../integration-patterns.md#v3-session-order).

## V3 gotchas

Check current values in the linked reference. The behaviors are what break integrations.

- **Sessions have a short default lifetime.** Set the maximum duration explicitly
  for long conversations. Agora-generated RTC tokens can expire before the longest
  allowed session ends, so renew the token on long sessions.
- **Units differ.** REST durations use milliseconds. V2 idle timeout and the SDKs'
  top-level session options use seconds, while nested SDK call policies use milliseconds.
- **Idle timeout is not silence detection.** It starts when the user leaves the
  channel or hangs up. Configure silence handling separately.
- **A running session does not mean answered.** A phone session can run while it is still
  ringing. Use [telephony state events](https://docs.agora.io/en/ai/reference/event-types).
- **Compare status values as documented.** They are lowercase on V3 and uppercase
  on V2, so a copied V2 comparison never matches.
- **Started does not mean ready.** A start can return while the session is still
  `starting`. Wait for `running` before speak, inject, interrupt or update, or handle
  the conflict error.
- **Retry starts safely.** V3 SDKs do not retry writes for you. Send an `Idempotency-Key` and reuse it on retry. A key
  conflict means the first start was accepted, so [list sessions](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/list-sessions)
  to find it. After a timeout, look for the session before starting another.
  Retrying under a new name, as in V2, can start a second call.
- **RTC sessions subscribe to exactly one user UID.** The V2 wildcard `["*"]` does
  not carry over. The agent UID must differ from the user's.
- **Updates can replace more than you send.** On a running session, `messages` also
  replaces `instructions`, and LLM `params` is replaced whole. Number updates
  remove omitted SIP `auth` and `allowed_ips`.
- **Restrict inbound SIP.** Omitting `allowed_ips` accepts traffic from any address.
  Set it to the carrier's signaling addresses.
- **Campaigns call real people.** An immediate campaign starts dialing when it is
  created. Confirm the contact list, schedule and consent with the user first.
- **Runtime actions changed.** V3 sessions support speak, inject, interrupt and
  history. Inject replaces V2 `think`. V2 turn analytics has no session operation,
  so use the turns webhook event. History can be unavailable when the session does
  not retain conversation data.
- **Provider failures can arrive late.** A bad model key can surface after a
  successful start. Watch session events.

## Webhooks, tools and custom LLM

- [Platform webhooks](https://docs.agora.io/en/ai/build/handle-runtime-events/webhooks)
  and [event types](https://docs.agora.io/en/ai/reference/event-types).
  Correlate events by session ID, verify signatures over the raw body and handle duplicates.
- For a custom LLM, tool or MCP server, check the model section of the Platform agent schema.
  Field names differ from V2. If the schema or guides do not document your case,
  say so instead of copying [V2 wiring](server-custom-llm.md).
- For Java, PHP or another language without an SDK, call the Platform REST API using
  the authentication rules above. Do not use the V2 [auth flow](auth-flow.md).

## Verify before generating code

Use [live lookup](../doc-fetching.md) for the selected operation and its matching
OpenAPI schema when available. Verify host, method, auth, IDs, payload and response.
Never derive a URL from “V3”, a docs label, an index filename or an SDK major. If sources conflict or
omit a field, identify the gap and use only verified details. Ask for the matching
spec or revision if needed. Never fill gaps with another version's examples.

For Platform SDKs, check the installed package against the official
[TypeScript](https://docs.agora.io/en/api-reference/api-ref/server-sdk/typescript),
[Python](https://docs.agora.io/en/api-reference/api-ref/server-sdk/python) or
[Go](https://docs.agora.io/en/api-reference/api-ref/server-sdk/go) reference and the SDK's own
README and changelog.

- **Choose the release from the registry.** Prefer a published stable major version 3. A commit pin in
  the docs or a sample can be older than the release. If only prereleases exist, say so.
- **Check the default host.** Older V3 prereleases call a preview host. Compare the outgoing host
  with the server URL in the REST reference. If they differ, use a newer release or set the
  SDK's V3 base URL option.

### Find a matching sample

Official quickstart repos can keep different API versions on different branches,
and the default branch can change version. Before cloning:

1. List the repo's branches and tags, for example with `git ls-remote --heads <repo>`.
2. Read the README at the candidate ref. Check its API version and any limits it lists.
   One ref can hold several apps with separate dependencies and env files, such as an
   RTC voice agent at the root and a phone and agent management app in a subfolder.
3. Confirm the pinned SDK revision and the actual start call. Two builds can report
   the same version number and expose different APIs, so check the resolved commit and exports.
4. Clone that ref. `agora quickstart create` accepts `--ref` when its `--help` lists it.
   `agora init` may clone only the default branch.

If no ref matches, report the gap. Keep the requested target and the
[quickstart evidence rules](quickstarts.md) for RTC demos. For phone calls use the telephony checks above.

## MLLM

Both versions support multimodal LLM (MLLM) agents, which use one speech-to-speech
model in place of ASR, LLM and TTS. On V3, set `pipeline.mode` to `realtime`.

- Follow the [Platform guide](../doc-fetching.md) for the chosen provider for model, credentials, location,
  turn detection and audio settings. The provider lists differ between V2 and V3.
- Do not combine a realtime pipeline with cascading ASR, LLM or TTS stages.
- Check the release notes for supported transports before promising phone calls.
- If the installed SDK rejects MLLM, treat it as an SDK version limit and check a
  newer release. It does not mean V3 lacks the feature.

Never substitute a cascading ASR → LLM → TTS pipeline without asking. Do not convert
[sample environment variables](agent-samples.md) into Platform request fields.
