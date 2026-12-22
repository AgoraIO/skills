# Migrating a ConvoAI server SDK from V2 to Platform

Use this checklist when the user wants to move an existing integration to V3. V2 is
[still maintained](api-versions.md#both-versions-are-maintained), so upgrading is optional, and it is
[unavailable in some Console regions](api-versions.md#console-regions). For a package rename within V2,
use [the rename map](server-sdk-rename.md) instead. A rename alone preserves the
old lifecycle. For direct REST integrations use [API versions](api-versions.md).

**Every migration answer tells the user to check their manifest, lockfile and start/stop calls for the installed
SDK major. When the code is not available, say so first.** Include this sentence, adapted to the language: "I can't
see your code. Before applying this, check your manifest (for example `package.json`), your lockfile and your
start/stop calls for the installed SDK major."

## Identify what actually runs

1. Inspect the manifest, lockfile, imports, client initialization and start/stop
   calls. Trace one call from the application route through the SDK to the
   outgoing request. Similar builder names can hide different REST operations.
   If the code is not available, say so, base the plan on the versions the user
   states, and ask them to check their manifest, lockfile and start/stop calls against it.
2. Check the [target SDK reference](api-versions.md#verify-before-generating-code)
   against the installed release's exports, request mapping and tests. Read the
   changelog and upgrade guide in the SDK repo at that release for the full list of moved and
   removed settings. A default install can resolve to a V2 release or an older V3 build,
   and two builds can report the same version number with different APIs.
   If they disagree, report the specific difference before recommending an upgrade.
3. Inventory required features, especially live updates, speech, interrupt,
   history, labels, provider classes, webhooks and [MLLM](api-versions.md#mllm). Verify each on the
   intended session path. A vendor class or legacy method can still exist while the
   Platform path rejects it. Keep affected calls on V2 until verified.

## Map the integration

| Existing V2 behavior | Platform migration |
|---|---|
| Configure an agent for each join | Keep the builder and start an ephemeral session from it. No save step is needed. Confirm that the request goes to `/sessions/ephemeral`. |
| Reuse a Studio configuration | Verify the target project and saved agent. Retrieve or save once, then create sessions from the returned saved handle, which sends `agent_id` to `/sessions`. Saving does not bind the original builder. It still sends the whole configuration inline. |
| Configure the conversation on the LLM vendor | Put instructions, text greeting and initial user/assistant messages on the agent. Keep the history limit and failure message on the relevant model vendor. Preserve message order and avoid repeating the greeting. Remove the old prompt and greeting from the vendor so they cannot override the new values. |
| Send a user message with `think()` | Use `inject()`. `say()` and `interrupt()` keep their names, but check their options. |
| Read history with `getHistory()` or `get_history()` | Use `history()`. The V2 methods and the turns methods reject Platform sessions. |
| Supply provider keys in per-call configuration | For saved BYOK agents, provision secret references. Keep caller-specific values and transport settings on the session. |
| Use the join result as the live agent ID | Store the start result as the session ID. Audit database keys, callbacks and cleanup even when an SDK variable still says “agent”. Follow the [lifecycle mapping](api-versions.md#v3-lifecycle-and-migration-from-v2). |
| Define function tools | Set tools on the LLM or MLLM vendor. Rename any that break the [V3 naming rules](api-versions.md#v3-gotchas), and update the prompt and the handler that match on the old name. |
| Copy managed model names | Check each name in the V3 model guide. V3 can reject a spelling that V2 accepts. |
| Use one token helper for all requests | Follow [transport and authentication](api-versions.md#v3-transport-and-authentication). Check the SDK's own credential validation before relying on a REST auth option. |

## Same names, different API

An SDK upgrade can move familiar calls to another API without a compile error:

- **Start** — In Platform SDK releases, sessions created from the builder go to
  Platform. Some early V3 prereleases still sent them to V2 `/join`. Confirm the
  outgoing path instead of trusting the package version.
- **Stop by ID** — The client-level `stopAgent()`, `stop_agent()` or `StopAgent()` follows
  the installed release and treats 404 as already stopped. If the ID belongs to the
  other API, it can report success while the agent keeps running. This happens when
  upgraded code stops a call that started on V2.

**Drain V2 calls through V2.** Upgraded agent builders cannot start or control V2 sessions.
In Go, V2 and V3 releases have separate module paths, so one app can import both and stop
each call with the matching client. In Python and TypeScript they share one package name.
Python cannot install both in one environment. Keep the old deployment running until its calls end, or stop them
with the [V2 REST](api-versions.md#select-the-target) leave operation. Choose the route from
the API version stored with each call, then confirm the final status.

## Trace one migrated call

For an app that customizes the prompt per caller, keep its existing backend
route. Build the agent with the new instructions, create an inline session
with the caller’s transport, then start it. Store the returned session ID
against the app’s call ID. On hangup, resolve that mapping, stop the session through the
Platform operation and confirm it ended.
For a shared agent, replace only the configuration step with retrieval of
the saved handle and pass caller-specific values at session creation.

## Language checks

- **TypeScript** — Install with an explicit major, `agora-agents@3`, and use `^3.0.0` in `package.json`.
  npm `latest` can still be 2.x, so a plain install or update stays on V2. Check the package's exported client and builder types. Await
  save and start separately. Keep the session object for subsequent operations.
- **Python** — V3 is a beta (3.0.0b1), while V2 is the stable release. Tell the user it is a beta, and pin the
  [exact beta](api-versions.md#verify-before-generating-code), because a normal upgrade stays on V2.
  Verify the distribution and import namespace separately. Keep
  client, saved handle and session on the same sync or async path. Async clients
  need the async session method.
- **Go** — V3 releases use the `github.com/AgoraIO/agora-agents-go/v3` module path and V2
  releases use `/v2`. Run `go get github.com/AgoraIO/agora-agents-go/v3@v3.0.0` and change every
  import to `/v3`. A version bump alone does not upgrade. Early V3 prereleases also used `/v2`, so older docs and samples can
  show V3 code under that path. Preserve context propagation and check errors
  from both save and start before recording identifiers.

## Verify the cutover

- Capture sanitized requests in tests. Assert inline and saved starts use the
  intended source, only one transport is present and client responses contain
  no server credentials. Fail the test if any request reaches `/join`.
  Check duration units at the SDK-to-REST boundary and set the maximum
  duration. See [V3 gotchas](api-versions.md#v3-gotchas).
- Start two sessions with one saved agent. Stop one, verify the other remains
  active and confirm the saved configuration survives. Test failed starts too.
- Roll out by routing new calls to Platform. Keep existing calls on their
  original backend through cleanup. On rollback, drain Platform calls the same
  way. Verify actual conversation on each transport before claiming success.
