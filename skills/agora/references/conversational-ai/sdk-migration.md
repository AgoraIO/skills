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
   install instructions. A preview branch can differ from the published package.
   If they disagree, report the specific difference before recommending an upgrade.
3. Inventory required features, especially live updates, speech, interrupt,
   history, webhooks and [MLLM](api-versions.md#mllm). Verify each on the
   intended session path. A vendor class or legacy method can exist while the
   Platform serializer rejects it. Keep affected calls on V2 until verified.

## Map the integration

| Existing V2 behavior | Platform migration |
|---|---|
| Configure an agent for each join | Keep the builder and start an ephemeral session. No save step is needed. |
| Reuse a Studio configuration | Verify the target project and saved agent. Retrieve or save once, then create sessions from the returned saved handle. The original builder still creates inline sessions. |
| Configure the conversation on the LLM vendor | Put instructions, text greeting and initial user/assistant messages on the agent. Keep the history limit and failure message on the relevant model vendor. Preserve message order and avoid repeating the greeting. |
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
- **Go** — Read the module declaration before editing imports. A module ending
  in `/v2` can target Platform. Preserve context propagation and check errors
  from both save and start before recording identifiers.

## Verify the cutover

- Capture sanitized requests in tests. Assert inline and saved starts use the
  intended source, only one transport is present and client responses contain
  no server credentials. Check duration units at the SDK-to-REST boundary.
- Start two sessions with one saved agent. Stop one, verify the other remains
  active and confirm the saved configuration survives. Test failed starts too.
- Roll out by routing new calls to Platform. Keep existing calls on their
  original backend through cleanup. On rollback, drain Platform calls the same
  way. Verify actual conversation on each transport before claiming success.
