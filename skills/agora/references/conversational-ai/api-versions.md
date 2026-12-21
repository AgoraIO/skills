# Conversational AI API versions

## Select the target

- **V3 / Conversational AI Platform** uses [Platform guides](https://docs.agora.io/en/ai)
  and the [Platform REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai).
  This is the current generally available track for new integrations.
- **V2 / join-based Voice Agent** uses the [V2 guides](https://docs.agora.io/en/ai/v2)
  and [V2 REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/v2).
  Maintain existing integrations on their requested version. In V2, `/join` returns
  a runtime `agent_id`. A Studio `pipeline_id` identifies configuration.
- For an existing app, inspect the backend requests, locked SDK and sample revision.
  If the requested target differs, explain the mismatch before adapting the code.
  For new work without a version preference, follow the current generally available
  guide and compatible quickstart. Check release notes before claiming availability.

## V3 transport and authentication

Choose the transport per conversation. Check the [Platform authentication guide](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/authentication)
and [session reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/start-session)
before writing code. Keep REST credentials, App Certificates and agent tokens
on the server. Never log authorization headers or send them to an app client.

### Telephony only

For inbound calls, outbound calls and campaigns, prefer HTTPS Basic authentication.
Use the Agora Console REST API **Customer ID** and **Customer Secret** to construct
`Authorization: Basic <base64(Customer ID:Customer Secret)>` on the server.
The project App ID identifies the project and cannot replace the Customer ID.
This flow needs no App Certificate, RTC channel, channel token or RTC/RTM client.

Follow the [phone setup guide](https://docs.agora.io/en/ai/build/phone-calls/import-phone-numbers)
for the carrier number and SIP trunk. Route inbound calls to the saved agent.
For a single outbound call, start a session with `transport.type: "telephony"`,
`transport.from` set to the imported project's registered `number_id` (UUID,
not a raw E.164 phone number), and `transport.to` set to the destination number
in E.164 format. Use the campaign guide for batch calls.
Use the matching phone guide or official example as the implementation source.
Verify an answered call and two-way conversation before claiming end-to-end
success. A session ID or ringing alone is insufficient.

### RTC and mixed deployments

For mixed apps, check SDK enforcement separately from the REST guide.
Configure the SDK with App ID, Customer ID and Customer Secret for phone
number operations, campaigns and telephony starts unless the installed
release explicitly supports another method for those operations.
Use a separately configured client for token-authenticated RTC requests
when needed. Never combine an explicit auth token and Basic credentials
on the same client.

Prefer token authentication for web or native RTC sessions. Sign AccessToken2
on the server with the project App ID and App Certificate. Use `Authorization: agora token="<token>"` for REST requests.

- **RTC start or renewal** — The standard `ConvoAITokenBuilder` path includes
  ConvoAI, RTC and RTM services. Use that agent token in the header and
  `transport.token`. Alternatively, use separate credentials for REST and
  the agent's RTC channel access. Basic auth alone cannot grant channel access.
- **Telephony and management operations** — For direct REST, check whether the
  operation accepts a ConvoAI-only token. Do not assume a token accepted by
  REST will pass the SDK's phone credential checks. Omit RTC transport
  fields on phone calls even in a mixed app.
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
   on the server. Supply only the selected transport’s fields. Verify Studio ID compatibility before reuse.
   Keep provider credentials server-side and follow the selected guide for managed
   models or provider secret references.
3. In Platform, `agent_id` identifies saved configuration. Track the
   `agent_session_id` from the start response or verified session events. Update persistence, client responses,
   webhook correlation, logging and test fixtures that assumed a V2 runtime ID.
   Two simultaneous calls using one agent must be independently controllable.
4. Verify RTC presence or phone answer and actual media exchange. A successful
   start response alone proves neither. Use session operations for live state,
   updates, `:speak`, `:inject`, `:interrupt` and `GET /sessions/{id}/history`.
   Check update semantics before replacing nested settings or renewing tokens.
5. [Stop the session](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/stop-session)
   by its runtime ID if still active after hangup or failure. Preserve the saved agent. During rollout,
   retain the API version with each active call so V2 calls finish on V2.

## Verify before generating code

Use [live lookup](../doc-fetching.md) for the selected operation and its matching
OpenAPI schema when available. Verify host, method, auth, IDs, payload and response.
Never derive a URL from “V3”, a docs label or an SDK major. If sources conflict or
omit a field, identify the gap and use only verified details. Ask for the matching
spec or revision if needed. Never fill gaps with another version's examples.

For Platform SDKs, check the installed package against the official
[TypeScript](https://docs.agora.io/en/api-reference/api-ref/server-sdk/typescript),
[Python](https://docs.agora.io/en/api-reference/api-ref/server-sdk/python) or
[Go](https://docs.agora.io/en/api-reference/api-ref/server-sdk/go) reference.
Check the actual session calls and dependency pins of any SDK branch, quickstart,
CLI template or recipe before using it. If it still targets V2, find a matching
official revision or report the gap. Keep the requested target and the
[quickstart evidence rules](quickstarts.md) for RTC demos. For phone calls use the telephony checks above.

## MLLM

V3 Platform and the GA TypeScript, Python and Go server SDKs support multimodal
LLM (MLLM) via `pipeline.mode: "realtime"` across documented realtime vendors
(including OpenAI, Azure, Gemini, Vertex AI, OpenAI GPT Live and xAI). Preserve
the requested multimodal path rather than substituting a cascading ASR → LLM →
TTS pipeline. Check the matching provider guide, OpenAPI schema or installed SDK
release for model, credentials, location, turn-detection and audio settings; do
not combine cascaded stages with a realtime pipeline or convert
[sample environment variables](agent-samples.md) into Platform request fields.
If an older pinned SDK release rejects MLLM, report that version constraint
separately from Platform support and verify against the GA release.
