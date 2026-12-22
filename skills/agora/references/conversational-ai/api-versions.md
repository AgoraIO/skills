# Conversational AI API versions

## Select the target

| Skill name | Docs label | Model | Start here |
|---|---|---|---|
| **V3 / Conversational AI Platform** | Platform | Saved or inline agents run as sessions | [Platform guides](https://docs.agora.io/en/ai), [REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai) |
| **V2 / join-based Voice Agent** | Legacy | `/join` returns a runtime `agent_id` | [V2 guides](https://docs.agora.io/en/ai/v2), [V2 REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/v2) |

V3 is the default for new global apps. V2 is maintained alongside it. Trust the version banner on the page: V3 took over URLs that used to
serve V2, so an old link or bookmark can open the other version's page.

### Which version to use

Use the first row that matches:

| Situation | Version |
|---|---|
| Existing app | The version its requests, lockfile and recorded [engine version](../cli/quickstarts.md#engine-version-v2-or-v3) already use |
| Your project's [Console region](#console-regions) doesn't offer V3 | V2. Existing apps stay on V2. Set up a new app with the v2 quickstart through the CLI, as described in [Console regions](#console-regions) |
| Existing recipe or sample | The version [its code uses](#recipes) |
| The user names a version, or names Platform (V3) | That version |
| Needs a feature that V3 does not support | V2 if it documents support. Say why. Check the [release notes](https://docs.agora.io/en/ai/release-notes) for V3 gaps before choosing V3 |
| New global app, no version named, including phone agents | V3, unless the CLI has a [saved default](../cli/quickstarts.md#engine-version-v2-or-v3) of V2 |

If the user asks to move an existing app to another version, explain the mismatch before adapting code.

**Tell the user which version you chose,** using the plain names v2 and v3, and that the other one is available where it applies.
Check the [release notes](https://docs.agora.io/en/ai/release-notes) for availability and limits.
An SDK package or sample can lag behind the API, so
[verify both](#verify-before-generating-code) before writing code.

### Both versions are maintained

- **V2 is maintained long-term.** Its API and SDKs still receive fixes. "Legacy" is only the docs' label.
  Never call V2 deprecated or temporary, invent an end date, or call a V2 app broken or outdated.
- **Do not push upgrades.** Finish the V2 task on V2. Bring up migration only if the user asks
  or needs something V2 lacks.
- **A new default is not a migration.** Changing a CLI default, flag or SDK version does not
  convert an app. Follow [SDK migration](sdk-migration.md) for that.
- **The version belongs to the app, not the Agora project.** One project can serve V2 and V3
  apps. An App ID or project name does not reveal the version.

### Console regions

Agora has separate Consoles, and the Console that holds the project decides its region. Not every Console region
offers V3. V3 uses one general host, `https://agents.api.agora.io`, for all regions. Don't add a region- or
country-specific host.
Read the project region from `.agora/project.json`, `agora auth status --json` or the user's own statement.
Never infer it from IP address, language, location or where the app's end users are. If nothing
records it and the user names a country or region, ask once which Console holds the project.
`agora auth status --json` reports the project's region code. For region `cn`, V3 isn't available: use V2.

If your project's Console region doesn't offer V3:

- **Use V2.** V3 sessions, saved agents, phone numbers, campaigns, the V3 SDKs and `agora convoai` are unavailable there.
  If V3 is selected, the CLI returns `ENGINE_VERSION_UNSUPPORTED`. A V3 SDK client configured for that region raises a
  configuration error pointing to v2.21 before sending. Follow them to V2, and never work around them, including by
  setting a V3 base URL.
- **New app: set up the v2 quickstart through the CLI** with `--engine-version 2`, `--ref v2` and
  `--project <project>`, as shown in [engine version](../cli/quickstarts.md#engine-version-v2-or-v3). Include this
  sentence in the answer: "Follow the `nextSteps` and setup status the CLI returns, and supply anything an
  incomplete-setup warning lists before expecting the app to work." Don't claim the app works.
- **Older CLIs don't apply the region's settings.** If `agora init --help` lists no `--engine-version` under Global Flags, ask the user
  to update the CLI before setting up a quickstart for that region. Don't clone and edit one by hand instead.
- **Do not bypass the CLI.** Never log in to another region, use a global project, clone manually or edit a
  sample's area, endpoints or providers by hand.
- **Keep existing apps on V2, with the settings they have.** Do not change their engine version, dependencies, area,
  endpoints, providers or other region settings by hand, even when the user asks, and do not move them to V3. Say that
  the CLI applies region settings, and offer a credential refresh through the CLI, which keeps the recorded engine
  version.
- Never retry a failed request from that region against another region or v3.

### Recipes

Official recipes do not declare an API version. Read the SDK version in the manifest and the
actual start call to find it.

- **Keep a recipe on its version.** A V2 recipe is a valid choice for a new app. Say that it uses V2,
  then follow it as written. Do not port it to V3 unless the user asks.
- **Omit the CLI version selector.** `agora init --recipe` rejects `--engine-version`,
  `AGORA_ENGINE_VERSION` and `--ref` unless the recipe's catalog entry declares engine versions. Omit them and
  unset the variable for that command.
- **Check what was installed.** An open range such as `agora-agents>=2.3.0` can resolve to V3 once a
  stable 3.x release becomes the default for that registry. If that happens to a V2 recipe, limit the range to `<3` and reinstall. Adding the limit before that is also safe.
- **If the user wants V3 and only a V2 recipe exists**, say so. Offer the V3 quickstart with the
  recipe's feature adapted to it, or the recipe on V2.
- A recipe that points to an official quickstart repo follows that repo's default branch, so check the
  version it actually clones.

## V3 transport and authentication

Choose the transport per conversation. Check the [Platform authentication guide](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/authentication)
and [session reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/start-session)
before writing code. Keep REST credentials, App Certificates and agent tokens
on the server. Never log authorization headers or send them to an app client.

**The V3 server SDKs require Basic credentials (Customer ID and Customer Secret) for phone numbers, outbound
calls and campaigns.** Say "required", not just "supported". App (RTC) sessions default to token auth.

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
   by its runtime ID if still active after hangup or failure. **Stopping is asynchronous: say so,
   then confirm the final status.** Preserve the saved agent. During rollout,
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
- **Function tool names are stricter.** V3 names use only letters and digits, start with a letter, have
  at most 64 characters and cannot start with `mcp`. Rename `get_weather` to `getWeather` and update prompts that mention it.
  Each tool also needs a description and an `https://` URL. Check the agent schema for reserved names.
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

## V3 code requests

- **New app** — Recommend the Agora CLI and the official [V3 quickstart](quickstarts.md) as the starting point,
  with `--ref main`. Name the command, for example
  `agora init <name> --template python --engine-version 3 --ref main --project <project>`, or
  `agora quickstart create ... --ref main` on CLIs without `--engine-version` (see
  [engine version](../cli/quickstarts.md#engine-version-v2-or-v3)). Inspect the quickstart source before planning
  custom code. Code or a payload for the user's own new app or project counts as new-app work, even when the
  request says "write the code". Recommend the quickstart first; do not propose a custom backend from memory as
  the first plan. If the user declines it or wants code anyway, continue from verified references without
  claiming runtime success.
- **Documentation question or reference example**, such as a session start body — Answer from verified
  references. Do not require the quickstart first. You may mention it as an option.
- **Existing app on V2 or V3** — Inspect its dependencies and implementation, then give the V3 code from the
  matching API and SDK sources. Do not send it through the quickstart. Coming from V2, follow the
  [SDK migration checklist](sdk-migration.md).

Do not claim runtime success without testing. See [quickstart scope](quickstarts.md#scope).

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

- **Install V3 with an explicit version.** The languages are at different stages:

  | Language | V3 release | Install | V2 projects |
  |---|---|---|---|
  | TypeScript | 3.0.0, stable, on the npm dist-tag `next`. `latest` is still 2.x | `npm install agora-agents@3`, `pnpm add agora-agents@3` or `yarn add agora-agents@3`. Use `^3.0.0` in `package.json` | `agora-agents@2` |
  | Python | 3.0.0b1, a beta (tag `v3.0.0-beta.1`) | `pip install "agora-agents==3.0.0b1"` | `agora-agents>=2.21.0,<3` |
  | Go | 3.0.0, stable (tag `v3.0.0`) | `go get github.com/AgoraIO/agora-agents-go/v3@v3.0.0`, and import from `/v3` | `github.com/AgoraIO/agora-agents-go/v2` (2.21.0) |

  There is no Android server SDK. The Android quickstart's backend is the Python server, so its 3.0.0b1 is the
  Python beta: follow the Python row and the [Python SDK reference](https://docs.agora.io/en/api-reference/api-ref/server-sdk/python), and tell the user it is a beta.

- **A plain install gives V2.** npm `latest` stays on 2.x until a maintainer promotes 3.x, so
  `npm install agora-agents` installs V2. Keep `@3` in every V3 install command until this skill says
  `latest` has moved. The compat package `agora-agent-server-sdk` follows the same rule. pip skips
  prereleases, so `pip install agora-agents` also installs V2. Never assume either gives V3. Avoid
  `--pre`, which also applies to other packages.
- **Tell the user that Python V3 is a beta** whenever you recommend or install it. Keep it brief.
- **Upgrading Go needs new import paths.** Changing the version alone does not move an app to V3.
- **Read the project's pinned dependency** to find its SDK version. Never infer it from npm `latest`
  or PyPI's default, and confirm the installed version before writing V3 code. A commit pin in the
  docs or a sample can be older.
- **Never run `npm dist-tag` or `npm publish`.** Promoting or publishing releases is for SDK maintainers.
- V2 still receives patches from each SDK's `release/v2.x` branch.
- **Check the default host.** Older V3 prereleases call a preview host. Compare the outgoing host
  with `https://agents.api.agora.io` and the server URL in the REST reference. If they differ, use a newer release or set the
  SDK's V3 base URL option. Never set a base URL to get past a Console region error.

### Find a matching sample

Official quickstart repos can keep different API versions on different branches,
and the default branch can change version. Before cloning:

1. List the repo's branches and tags, for example with `git ls-remote --heads <repo>`. The official
   Next.js, Python, Go and Android quickstarts keep v3 on `main` and v2 on `v2`. GitHub's default branch
   does not indicate the recommended version, so always name the branch. Use only `main` or `v2`. Other branches
   are not release branches.
2. Read the README at the candidate ref. Check its API version and any limits it lists.
   One ref can hold several apps with separate dependencies and env files, such as an
   RTC voice agent at the root and a phone and agent management app in a subfolder.
3. Confirm the pinned SDK revision and the actual start call. This is a consistency check: if it doesn't match the
   chosen version, report it instead of switching branches. Two builds can report
   the same version number and expose different APIs, so check the resolved commit and exports.
4. Clone that ref with the CLI's [version selector or `--ref`](../cli/quickstarts.md#engine-version-v2-or-v3),
   whichever its `--help` lists.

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
