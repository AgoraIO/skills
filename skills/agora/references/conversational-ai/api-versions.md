# Conversational AI API versions

## Select the target

| Skill name | Docs label | Model | Start here |
|---|---|---|---|
| **V3 / Conversational AI Platform** | Preview | Saved or inline agents run as sessions | [Platform guides](https://docs.agora.io/en/ai/platform), [REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform) |
| **V2 / join-based Voice Agent** | Main | `/join` returns a runtime `agent_id` | [V2 REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai) |

Labels can change when a version is released. Trust the version banner on the page.

### Which version to use

| Request | Version |
|---|---|
| Names V3, Platform or the preview | V3 |
| Existing integration | The version its requests, lockfile and sample revision already use. If the user asks for another target, explain the mismatch before adapting code |
| New work, no version named, including phone agents | The generally available guide that covers the need. If only a preview covers it, say so and confirm before building |
| "Latest" | Ask whether they mean the latest generally available version or the preview |

**Tell the user which version you chose and whether it is a preview.** Before
recommending V3, read its [release notes](https://docs.agora.io/en/ai/platform/release-notes)
and overview for availability, supported regions and limits.

## V3 transport and authentication

Choose the transport per conversation. Check the [Platform authentication guide](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform/authentication)
and [session reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform/start-session)
before writing code. Keep REST credentials, App Certificates and agent tokens
on the server. Never log authorization headers or send them to an app client.

### Telephony only

Prefer HTTPS Basic authentication for inbound calls, outbound calls and campaigns.
Use the **Customer ID** and **Customer Secret** from the Agora Console REST API
credentials to build `Authorization: Basic <base64(Customer ID:Customer Secret)>`
on the server. The App ID identifies the project and cannot replace the Customer ID.
This flow needs no App Certificate, RTC channel, channel token or RTC/RTM client.

Basic credentials are long-lived and reach every project on the account. Store
them in a secret manager and rotate them. If that scope is too broad, check the
authentication guide for a ConvoAI-only token, which is scoped to one project.

- Follow the [phone setup guide](https://docs.agora.io/en/ai/platform/build/phone-calls/import-phone-numbers)
  for the carrier number and SIP trunk. [Route inbound calls](https://docs.agora.io/en/ai/platform/build/phone-calls/route-inbound-calls) to the saved agent.
- For single calls and batches, follow [outbound calls and campaigns](https://docs.agora.io/en/ai/platform/build/phone-calls/outbound-calls-campaigns).
  `transport.from` takes the imported number's ID, not the phone number itself.
- Verify an answered call and two-way conversation before claiming end-to-end
  success. A session ID, a running session or ringing alone is insufficient.

### RTC and mixed deployments

Prefer token authentication for web or native RTC sessions. Sign AccessToken2
on the server with the project App ID and App Certificate.

- **RTC start or renewal** — The standard `ConvoAITokenBuilder` path includes
  ConvoAI, RTC and RTM services. Use that agent token in the `Authorization: agora token=<token>`
  header and `transport.token`. Its channel and UID must match the transport.
  Alternatively, use separate credentials for REST and the agent's RTC channel
  access. Basic auth alone cannot grant channel access.
- **Telephony and management operations** — A ConvoAI-only token is enough for
  direct REST. Omit RTC transport fields on phone calls even in a mixed app.
- **SDK clients** — The SDK can be stricter than REST. Check whether the installed
  release validates credentials for phone operations before sending them. If it
  requires a Customer ID and Secret, use a separate client for those calls.
  Never combine an explicit auth token and Basic credentials on one client.
- **App clients** — Issue separate user tokens for their RTC and optional RTM
  access. A legacy RTC + RTM token lacks the ConvoAI service for V3 REST auth.
  Verify service support in the installed builder and SDK before using examples.

## V3 lifecycle and migration from V2

For an existing server SDK integration, use the [SDK migration checklist](sdk-migration.md).

1. Choose a saved agent for reusable configuration. Create it once or reuse a
   verified agent in the same project. For per-call inline configuration, check
   [ephemeral sessions](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform/start-ephemeral-session).
   This is the closest fit for an app that builds its V2 configuration on every call.
2. For app sessions and outbound calls, [start a session](https://docs.agora.io/en/ai/platform/get-started/start-stop-agent)
   on the server. Supply only the selected transport’s fields.
   Keep provider credentials server-side and follow the selected guide for managed
   models or provider secret references.
3. In Platform, `agent_id` identifies saved configuration. Track the
   `agent_session_id` from the start response or verified session events. Update persistence, client responses,
   webhook correlation, logging and test fixtures that assumed a V2 runtime ID.
   Some official samples return the session ID in a field named `agent_id`. Check what it holds.
   Two simultaneous calls using one agent must be independently controllable.
4. Verify RTC presence or phone answer and actual media exchange. A successful
   start response alone proves neither. Use session operations for live state and changes.
5. [Stop the session](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform/stop-session)
   by its runtime ID if still active after hangup or failure. Stopping is asynchronous, so
   confirm the final status. Preserve the saved agent. During rollout,
   retain the API version with each active call so V2 calls finish on V2.

For an RTC client, know the user's UID before starting the session. If the RTC
SDK assigns the UID, join first, then start. See [initialization order](../integration-patterns.md#v3-session-order).

## V3 gotchas

Check current values in the linked reference. The behaviors are what break integrations.

- **Sessions have a short default lifetime.** Set the maximum duration explicitly
  for long conversations and check the allowed maximum, which is lower than V2's.
- **Units differ.** Session lifecycle durations use milliseconds. V2 idle timeout
  and some SDK options use seconds.
- **`RUNNING` does not mean answered.** A phone session can run while it is still
  ringing. Use [telephony state events](https://docs.agora.io/en/ai/platform/reference/event-types).
- **Retry starts safely.** Send an `Idempotency-Key` and reuse it on retry. A key
  conflict means the first start was accepted, so [list sessions](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform/list-sessions)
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
- **Some V2 runtime operations may be missing.** Check for speak, interrupt, think
  and history before migrating an app that relies on them.
- **Provider failures can arrive late.** A bad model key can surface after a
  successful start. Watch session events.

## Webhooks, tools and custom LLM

- [Platform webhooks](https://docs.agora.io/en/ai/platform/build/handle-runtime-events/webhooks)
  and [event types](https://docs.agora.io/en/ai/platform/reference/event-types).
  Correlate events by session ID, verify signatures and handle duplicates.
- For a custom LLM or MCP server, check the LLM section of the Platform agent schema.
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
[TypeScript](https://docs.agora.io/en/api-reference/api-ref/server-sdk/platform/typescript),
[Python](https://docs.agora.io/en/api-reference/api-ref/server-sdk/platform/python) or
[Go](https://docs.agora.io/en/api-reference/api-ref/server-sdk/platform/go) reference.

### Find a matching sample

Official quickstart repos can keep different API versions on different branches,
and the default branch can change version. Before cloning:

1. List the repo's branches and tags, for example with `git ls-remote --heads <repo>`.
2. Read the README at the candidate ref. Check its version, preview status and region limits.
3. Confirm the pinned SDK revision and the actual start call. Two builds can report
   the same version number and expose different APIs, so check the resolved commit and exports.
4. Clone that ref. `agora quickstart create` accepts `--ref` when its `--help` lists it.
   `agora init` may clone only the default branch.

If no ref matches, report the gap. Keep the requested target and the
[quickstart evidence rules](quickstarts.md) for RTC demos. For phone calls use the telephony checks above.

## MLLM

V2 supports multimodal LLM (MLLM) pipelines. For V3, check the pipeline modes in
the current Platform schema and the limitations in the matching SDK reference.

- If they include a realtime or MLLM mode, follow that provider's guide for model,
  credentials, location and audio settings. Verify that the installed SDK accepts it.
- If they do not, tell the user V3 does not currently document it and offer V2.

Never substitute a cascading ASR → LLM → TTS pipeline without asking. Do not convert
[sample environment variables](agent-samples.md) into Platform request fields.
