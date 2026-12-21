# Migrating a ConvoAI server SDK from V2 to Platform

Use this checklist for an existing integration. For a package rename within V2,
use [the rename map](server-sdk-rename.md) instead. A rename alone preserves the
old lifecycle. For direct REST integrations use [API versions](api-versions.md).

## Identify what actually runs

1. Inspect the manifest, lockfile, imports, client initialization and start/stop
   calls. Trace one call from the application route through the SDK to the
   outgoing request. Similar builder names can hide different REST operations.
2. Check the [target SDK reference](api-versions.md#verify-before-generating-code)
   against the installed release's exports, request mapping and tests. Use its
   install instructions; an older pinned or pre-release version can differ from
   the GA release. If they disagree, report the specific difference before
   recommending an upgrade.
3. Inventory required features — live updates, speech (`say()`), injection
   (`inject()`), interrupt (`interrupt()`), session history (`history()`),
   webhooks and [MLLM](api-versions.md#mllm). Platform GA and the GA server SDKs
   support these session actions and realtime MLLM pipelines, whereas V2-only
   methods (`think()`, `get_turns()`, and V2 `getHistory()`/`get_history()`/
   `GetHistory()`) are replaced or removed (`inject()` replaces `think()`, and
   `history()` reads Platform session history). Verify each operation on the
   installed SDK release; if an older pinned version rejects a feature, upgrade
   or keep affected calls on V2 until verified.

## Map the integration

| Existing V2 behavior | Platform migration |
|---|---|
| Configure an agent for each join | Keep the builder and start an inline ephemeral session (`POST /sessions/ephemeral`). In the GA SDKs, `createSession()` / `create_session()` / `CreateSession()` on an unsaved builder targets `/sessions/ephemeral` with no save step. |
| Reuse a Studio configuration | Verify the target project and saved agent. Retrieve or save once, then create sessions from the returned saved handle (`POST /sessions` with `agent_id`). Saving leaves the original builder unbound, so calling it still sends an inline config (and older pre-GA builds could still hit `/join`); verify the outgoing request path. |
| Configure the conversation on the LLM vendor | In GA SDKs, pass `instructions`, `greeting` and initial user/assistant `messages` on the `Agent` builder so they serialize to top-level Platform fields. Keep the history limit and failure message on the model vendor, remove duplicate system prompts or greetings from legacy vendor configs so they do not conflict, and assert the serialized request. |
| Supply provider keys in per-call configuration | For saved BYOK agents, provision secret references. Keep caller-specific values and transport settings on the session. |
| Use the join result as the live agent ID | Store the start result as the session ID. Audit database keys, callbacks and cleanup even when an SDK variable still says “agent”. Follow the [lifecycle mapping](api-versions.md#v3-lifecycle-and-migration-from-v2). |
| Use one token helper for all requests | Follow [transport and authentication](api-versions.md#v3-transport-and-authentication). Check the SDK's own credential validation before relying on a REST auth option. |

## Trace one migrated call

For an app that customizes the prompt per caller, keep its existing backend
route. Build the agent with the new instructions, create an inline session
with the caller’s transport, then start it. Store the returned session ID
against the app’s call ID. On hangup, resolve that mapping and stop the session.
For a shared agent, replace only the configuration step with retrieval of
the saved handle and pass caller-specific values at session creation.

## Language checks

- **TypeScript** — Check the package's exported client and builder types. Await
  save and start separately. Keep the session object for subsequent operations.
- **Python** — Verify the distribution and import namespace separately. Keep
  client, saved handle and session on the same sync or async path.
- **Go** — Read `go.mod` before editing imports. The Go SDK module path is
  `github.com/AgoraIO/agora-agents-go/v2` — the `/v2` module suffix still
  targets Platform V3 (do not invent a `/v3` path). Preserve context propagation
  and check errors from both save and start before recording identifiers.

## Verify the cutover

- Capture sanitized requests in tests. Assert inline and saved starts use the
  intended source, only one transport is present and client responses contain
  no server credentials. Check duration units at the SDK-to-REST boundary.
- Start two sessions with one saved agent. Stop one, verify the other remains
  active and confirm the saved configuration survives. Test failed starts too.
- Roll out by routing new calls to Platform. Keep existing calls on their
  original backend through cleanup. On rollback, drain Platform calls the same
  way. Verify actual conversation on each transport before claiming success.
