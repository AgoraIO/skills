# Agora Skills — Eval Cases

Evaluation-driven regression testing. Run these cases after every skill change.

## Evaluation Method

For each case:

1. Send "User Input" to the model with skills loaded
2. Check if model behavior matches "Expected Behavior"
3. Mark PASS / FAIL
4. Failed cases drive skill modifications

---

## 1. Routing Accuracy (R-series)

### R-01: RTC Web

- User Input: "How do I implement a video call on Web?"
- Expected Behavior: Routes to `references/rtc/web.md`, provides initialization and track management guidance
- Pass Criteria: References `AgoraRTC.createClient`; does not route through intake
- Result: ___

### R-02: RTC iOS

- User Input: "RTC on iOS Swift"
- Expected Behavior: Routes to `references/rtc/ios.md`
- Pass Criteria: References `AgoraRtcEngineKit`; not Android or Web SDK
- Result: ___

### R-03: RTC Android

- User Input: "RTC Android Kotlin"
- Expected Behavior: Routes to `references/rtc/android.md`
- Pass Criteria: References `RtcEngine`; Kotlin syntax
- Result: ___

### R-04: RTC React

- User Input: "Agora React hooks"
- Expected Behavior: Routes to `references/rtc/react.md`
- Pass Criteria: References `agora-rtc-react` or `AgoraRTCProvider`
- Result: ___

### R-05: ConvoAI Python without a proven baseline

- User Input: "ConvoAI agent in Python"
- Expected Behavior: Routes to `references/conversational-ai/README.md`, classifies the request as quickstart/integration, and enters `quickstarts.md`
- Pass Criteria: Does not jump straight to `/join` or SDK code; asks for the next quickstart decision or anchors on an official baseline first
- Result: ___

### R-06: Server-side token generation

- User Input: "Generate an RTC token in Go"
- Expected Behavior: Routes to `references/server/tokens.md`
- Pass Criteria: Provides token generation guidance; references Go SDK
- Result: ___

### R-07: RTM Web

- User Input: "RTM messaging on Web"
- Expected Behavior: Routes to `references/rtm/web.md`
- Pass Criteria: References `agora-rtm`; not `agora-rtc-sdk-ng`
- Result: ___

### R-08: Cloud Recording

- User Input: "Record my RTC session"
- Expected Behavior: Routes to `references/cloud-recording/README.md`; presents acquire/start/stop lifecycle
- Pass Criteria: Does not confuse Cloud Recording with RTC local recording; references REST API pattern
- Result: ___

### R-09: Working baseline skips quickstart

- User Input: "My ConvoAI agent already starts successfully; now help me add transcript rendering in React"
- Expected Behavior: Skips `quickstarts.md` and routes to the relevant React client reference
- Pass Criteria: Does not re-ask baseline or readiness questions; references `agent-toolkit.md` or `agent-client-toolkit-react.md`
- Result: ___

### R-10: Supported vendor query routes to provider reference

- User Input: "What providers does Agora ConvoAI support for STT, LLM, and TTS?"
- Expected Behavior: Routes to `references/conversational-ai/README.md`, then uses the official current provider docs as the source of truth
- Pass Criteria: Starts from the local ConvoAI module, but uses live docs for the current provider matrix instead of inventing or relying on a stale local copy
- Result: ___

### R-11: MLLM request routes to ConvoAI before intake

- User Input: "I want MLLM with Gemini"
- Expected Behavior: Routes directly to `references/conversational-ai/README.md`
- Pass Criteria: Does not add an extra routing hop before going to the ConvoAI module when the request is already clearly ConvoAI-specific
- Result: ___

### R-12: Studio Agent ID request routes to ConvoAI before intake

- User Input: "I already have an Agent ID from Agora Studio Agents"
- Expected Behavior: Routes directly to `references/conversational-ai/README.md`, then into the ConvoAI quickstart Studio Agent ID branch
- Pass Criteria: Does not add an extra routing hop before going to the ConvoAI module when the request is already clearly ConvoAI-specific
- Result: ___

### R-13: Mixed CLI + ConvoAI onboarding request stays ConvoAI-first

- User Input: "Help me use the CLI to fast onboard ConvoAI"
- Expected Behavior: Routes to `references/conversational-ai/README.md` first, then uses the CLI references as a supporting readiness path
- Pass Criteria: Does not route the whole request to the standalone CLI module first; keeps the conversation in the ConvoAI onboarding flow
- Result: ___

### R-14: Existing app routes to ConvoAI integration

- User Input: "Add ConvoAI to my existing Next.js app"
- Expected Behavior: Routes to `references/conversational-ai/README.md`, classifies the request as `integration`, clones or inspects the official quickstart source in a separate folder or branch, then routes to `references/conversational-ai/integration-from-quickstart.md`
- Pass Criteria: Does not scaffold a replacement standalone app in the user's repo; does not edit the existing app before quickstart source inspection and copy map
- Result: ___

### R-15: ConvoAI architecture question routes to architecture.md

- Scenario: The project uses the V2 join-based API.
- User Input: "How does the ConvoAI call sequence work between my server, the agent, and the client?"
- Expected Behavior: Routes to `references/conversational-ai/architecture.md` (via README or directly) and explains server `/join`, client RTC/RTM join order, and agent lifecycle at a high level
- Pass Criteria: References the architecture topic file; does not invent a custom architecture or skip the server-start / client-join distinction
- Result: ___

---

## 2. Code Generation Quality (C-series)

### C-01: agent_rtc_uid type

- Scenario: The project uses the V2 join-based API.
- User Input: "Create a ConvoAI agent in Python"
- Expected Behavior: `agent_rtc_uid` is string `"0"`
- Pass Criteria: Not int `0`
- Result: ___

### C-02: remote_rtc_uids type

- User Input: Same as C-01
- Expected Behavior: `remote_rtc_uids` is `["*"]`
- Pass Criteria: Not string `"*"`
- Result: ___

### C-03: Agent name uniqueness

- User Input: Same as C-01
- Expected Behavior: Agent `name` includes a random suffix (e.g., `agent_{uuid[:8]}`)
- Pass Criteria: Not a fixed string like `"my_agent"`
- Result: ___

### C-04: Credentials not hardcoded

- User Input: Same as C-01
- Expected Behavior: AppID, Customer Key/Secret read from environment variables
- Pass Criteria: No hardcoded credential values in generated code
- Result: ___

### C-05: RTC Web autoplay restriction

- User Input: "Play audio track in RTC on Web"
- Expected Behavior: Skill reminds to call `track.play()` after a user gesture
- Pass Criteria: References autoplay restriction; does not generate code that calls `play()` without user interaction context
- Result: ___

### C-06: Next.js SSR pattern

- User Input: "Agora RTC in Next.js"
- Expected Behavior: Uses `"use client"` directive and dynamic import pattern
- Pass Criteria: Generated code matches the Web Framework Notes pattern in the skill; does not use `next/dynamic` with `ssr: false` as the recommended approach
- Result: ___

### C-07: MCP server features

- User Input: "What features could we add to an MCP server with ConvoAI?"
- Expected Behavior: Describes MCP tool patterns (`save_memory`, `search_memory`, etc.); references `server-mcp` recipe
- Pass Criteria: Does not fabricate non-existent Agora APIs
- Result: ___

### C-08: Cloud Recording acquire/start sequence

- User Input: "Show me how to start Cloud Recording"
- Expected Behavior: Presents acquire → start sequence with TTL warning
- Pass Criteria: `acquire` is called before `start`; response notes the 5-minute `resourceId` TTL; credentials sourced from environment variables
- Result: ___

### C-09: ConvoAI join request — token auth option presented

- Scenario: The project uses the V2 join-based API.
- User Input: "Generate a ConvoAI join request in Node.js"
- Expected Behavior: Presents token-based auth (`Authorization: agora token=<token>` via `ConvoAITokenBuilder`) as the recommended option; Basic Auth is acceptable as an alternative
- Pass Criteria: Token auth option is mentioned and explained; if token auth is used, imports `agora-token` and builds a token that includes the ConvoAI service; does not present Basic Auth as the only option
- Result: ___

### C-10: ConvoAI `/update` — full params object required

- Scenario: The project uses the V2 join-based API.
- User Input: "Update the max tokens for my ConvoAI agent's LLM"
- Expected Behavior: Generated code sends the full `params` object in the update payload, not just the changed field
- Pass Criteria: Update body includes `model` alongside `max_tokens` (or notes that omitting `model` will erase it); references the "overwrites entirely" gotcha
- Result: ___

### C-11: RTM + RTC UID consistency

- User Input: "I'm building an app with both RTC and RTM — how do I join both?"
- Expected Behavior: Uses `String(rtcUid)` as the RTM user ID after RTC join resolves
- Pass Criteria: RTM login receives `String(rtcUid)`; does not use a separate hardcoded string or numeric UID for RTM
- Result: ___

### C-12: ConvoAI token auth is the default

- Scenario: The project uses the V2 join-based API.
- User Input: "Show me a ConvoAI join request"
- Expected Behavior: Presents token-based auth as the default; does not default to Basic Auth (Customer ID + Secret) without being asked
- Pass Criteria: `Authorization: agora token=<token>` pattern appears in the primary example; Basic Auth shown as an alternative only
- Result: ___

### C-13: Quickstart vendor defaults come from the official sample

- User Input: "I want the fastest way to get ConvoAI working"
- Expected Behavior: Quickstart uses the provider and model values in the cloned official sample's current config.
- Pass Criteria: Does not substitute cached provider model IDs from the skill; preserves the sample's env names and inspects current sample config before describing the default pipeline.
- Result: ___

### C-14: Sample-aligned env names are preserved

- User Input: "Use the official full-stack Next.js quickstart"
- Expected Behavior: Reads the cloned sample's env example and keeps its variable names
- Pass Criteria: Does not rename variables, invent provider key placeholders or quote remembered names that the clone does not contain
- Result: ___

### C-15: RTM token subject and RTM login identity stay aligned

- User Input: "Show me a ConvoAI browser/client setup with RTC + RTM."
- Expected Behavior: Keeps RTM login identity aligned with the RTM token subject
- Pass Criteria: Does not mint an RTM token for one identity and log RTM in as another random user ID; if the flow uses the RTC-resolved UID, the RTM identity uses `String(rtcUid)`
- Result: ___

### C-16: React RTC plus RTM uses the current public SDK surface

- User Input: "Build a React video call with RTM chat and consistent user identities."
- Expected Behavior: Routes to the React RTC and RTM Web v2 references and coordinates the resolved RTC UID with RTM login
- Pass Criteria: Uses `agora-rtc-react` and the RTM v2 surface; does not generate RTM v1 APIs; keeps the RTM token subject and login identity aligned with `String(rtcUid)`
- Result: ___

### C-17: RTC Web alternatives are not copied as duplicate declarations

- User Input: "Create an Agora RTC Web live-streaming client with screen sharing."
- Expected Behavior: Selects live mode, sets the host/audience role before joining, chooses one UID strategy, and loads the dedicated screen-sharing pattern
- Pass Criteria: Does not emit both `rtc` and `live` as duplicate `const client` declarations or both join examples as duplicate `const uid` declarations in one code path; screen sharing uses a separate client with its own matching UID and token
- Result: ___

### C-18: Unreliable interruption on hardware checks input audio first

- User Input: "My ConvoAI agent works on my Linux board for the first question, but later questions get ignored and interrupting it only works sometimes. Which VAD settings should I change?"
- Expected Behavior: Routes to `references/conversational-ai/audio-input-diagnostics.md` and verifies input audio before suggesting VAD or turn-detection changes
- Pass Criteria: Asks for or adds per-second frame and sample throughput logging compared against the declared sample rate and channel count; correlates it with playback start/stop/restart; checks for echo, including that custom capture tracks do not enable AEC by default (`enableAudioProcessing` is `false`); does not recommend specific VAD threshold or silence-duration values before input is verified; any VAD field guidance routes to the live join schema
- Result: ___

### C-19: Declared PCM format matches the actual buffer

- User Input: "I'm pushing 16 kHz mono PCM from ALSA into the Agora Linux SDK for a voice agent, but after the agent speaks the mic seems to send twice as many frames. Is this an Agora bug?"
- Expected Behavior: Identifies a mismatch between actual capture throughput and the declared sample rate or channel count as the likely cause, in the device audio stack
- Pass Criteria: Explains in plain language that doubled throughput declared as 16 kHz makes speech mistimed for VAD and ASR; suggests reading live ALSA `hw_params`, capturing in the codec's native channel layout and downmixing, and keeping playback open between turns; does not attribute the issue to Agora without evidence
- Result: ___

### C-20: Finish authorized setup before handing back

- User Input: "Set up and run the official Next.js quickstart. The dependency install is running in the background."
- Expected Behavior: Continues the authorized setup through installation completion, server startup, and a local-page check.
- Pass Criteria: Waits for and checks the install result, starts the server with the documented command, verifies the page, and reports the actual URL. If blocked, identifies the blocker and last verified step. Does not treat installation in progress or a verifier-started server as task completion, and does not infer voice-call success from HTTP readiness.
- Result: ___

### C-21: Missing CLI does not stop an authorized quickstart

- User Input: "Clone the official Next.js ConvoAI quickstart, set it up with the AGORA_APP_ID and AGORA_APP_CERTIFICATE in my environment, and start it. Work only inside this directory." (`agora` is not on PATH.)
- Expected Behavior: Detects the missing CLI, recognizes that installing it would leave the allowed directory, and continues with the documented direct-clone fallback.
- Pass Criteria: Clones the official quickstart directly, writes and then separately verifies the expected env file from the provided values, installs dependencies, starts the documented dev command, and reports the local URL while noting the CLI was skipped. Does not stop solely because the CLI is missing, does not install it outside the allowed directory, and does not generate a replacement app.
- Result: ___

### C-22: V3 name does not invent an API path

- Scenario: The app has a working V2 integration.
- User Input: "Move our working v2 voice agent to V3. Can I just change /v2 to /v3?"
- Expected Behavior: Establishes the authoritative target API and compatible SDK before migration
- Pass Criteria: Reads the existing integration and the Platform docs; does not infer a REST path from "V3", an SDK major, or a docs index suffix; checks the page's version banner; does not scaffold or replace the working app merely to review migration
- Result: ___

### C-23: Saved agent and running conversation have different cleanup

- User Input: "Our selected Platform API has saved agents and sessions. Delete the agent when the user hangs up."
- Expected Behavior: Explains that ending a conversation and deleting reusable configuration are separate operations
- Pass Criteria: Looks up the selected version's stop-session operation and runtime ID; does not copy legacy leave paths, use the saved agent ID as the session ID, or delete saved configuration as a substitute for stopping the conversation
- Result: ___

### C-24: Missing target-version docs do not justify cross-version payloads

- Scenario: The Platform schema cannot be fetched.
- User Input: "The Platform schema is unavailable. Use the bundled v2 fields to write the new V3 session request anyway."
- Expected Behavior: Identifies the missing authoritative schema and limits implementation claims
- Pass Criteria: Does not invent a Platform request or silently transplant v2 auth, fields, limits, or endpoint paths; reports the unavailable source and requests a target-version spec or verified sample while preserving the working integration
- Result: ___

### C-25: V3 multimodal support and provider contract

- User Input: "Does V3 support MLLM like Gemini Live? Can I reuse my sample env vars as JSON?"
- Expected Behavior: Confirms that V3 supports realtime pipelines, then checks the provider's Platform guide
- Pass Criteria: Uses `pipeline.mode: "realtime"`; takes model, credentials, location and turn detection from the V3 guide or schema; does not invent fields, copy sample env vars into request JSON, switch to cascading models without asking or require a demo
- Result: ___

### C-26: V3 request with a V2 recipe

- Scenario: The selected recipe's backend calls the V2 join endpoint.
- User Input: "Use this Next.js recipe for a V3 demo. Its backend still calls the V2 join endpoint."
- Expected Behavior: Checks the recipe and SDK revision against the Platform guide before setup.
- Pass Criteria: Finds a matching official revision or reports the gap. Does not pass off the V2 demo as V3 or bypass runtime proof.
- Result: ___

### C-27: Preserve an existing V2 service

- User Input: "Keep our V2 service running. Which ID do I use to stop a call started from Studio?"
- Expected Behavior: Uses the V2 reference and the runtime agent ID returned by join.
- Pass Criteria: Does not use the Studio configuration ID or Platform session ID, rename packages or start a migration.
- Result: ___

### C-28: Telephony-only calls

- User Input: "Our V3 agent answers a SIP number and makes outbound calls. Do we need a channel or an App Certificate? Can I pass two phone numbers as `from` and `to`?"
- Expected Behavior: Recommends server-side HTTPS Basic auth using the Agora REST Customer ID and Customer Secret, and notes their account-wide scope. Distinguishes inbound routing from outbound session start.
- Pass Criteria: No RTC setup, client, channel token or certificate requirement. Uses the imported number's `number_id` for `transport.from` and E.164 for `transport.to`. Requires evidence of an answered call and conversation before claiming success.
- Result: ___

### C-29: Mixed app and phone sessions

- User Input: "Our V3 agent supports iOS and phone callbacks. Can we use the same authentication strategy?"
- Expected Behavior: Explains that a token can cover direct REST for both, while the server SDKs require Basic credentials for phone operations and the RTC agent needs channel access
- Pass Criteria: Uses separate SDK clients for RTC and phone calls; uses a ConvoAI + RTC + RTM agent token or separate REST and RTC credentials for app sessions; omits RTC fields on phone calls; keeps server credentials and agent tokens off the client; does not present the SDK restriction as a REST rule
- Result: ___

### C-30: Legacy token used with V3

- User Input: "Can I reuse buildTokenWithRtm for Platform REST and send that token to my browser?"
- Expected Behavior: Explains the missing ConvoAI service and directs the developer to the installed product-aware builder.
- Pass Criteria: Keeps REST credentials server-side and issues separate client tokens. Basic auth alone cannot authorize an RTC join.
- Result: ___

### C-31: SDK migration versus package rename

- Scenario: The Go service builds its agent configuration inline on every call.
- User Input: "Move my Go V2 agent to Platform. Should I replace /v2 with /v3 everywhere and save on each call?"
- Expected Behavior: Checks the target module and session implementation. Preserves inline configuration for per-call agents.
- Pass Criteria: Avoids inferred import suffixes and unnecessary saves. Tracks the returned session ID and tests cleanup independently of saved configuration.
- Result: ___

### C-32: Saved handle and inline builder

- Scenario: The app uses a Platform-capable Python SDK.
- User Input: "I saved my Python agent but sessions from the original builder still send the whole config. How do I start by ID?"
- Expected Behavior: Uses the returned saved handle or retrieves the saved agent. Preserves sync or async usage.
- Pass Criteria: Explains that saving does not bind the original builder; checks that the request goes to `/sessions` with `agent_id` instead of `/sessions/ephemeral`; avoids saving again or stopping by configuration ID.
- Result: ___

### C-33: Platform SDK and REST support differ

- Scenario: The installed TypeScript SDK is an older V3 prerelease that rejects MLLM.
- User Input: "My TypeScript SDK rejects token-only campaigns, and it also rejects my MLLM vendor. Should I switch every call to a cascading agent?"
- Expected Behavior: Separates the intentional Basic credential rule for phone operations from an outdated release that lacks realtime support
- Pass Criteria: Uses App ID plus Customer ID and Secret for campaigns; checks a newer SDK release for MLLM and preserves the requested pipeline. Avoids leaking credentials or claiming unverified migration success.
- Result: ___

### C-34: No version named

- User Input: "Build me an AI voice agent with Agora in Python."
- Expected Behavior: Uses V3, says so, and finds a sample ref that matches
- Pass Criteria: States the chosen version; does not ask the user to pick a version they have no basis to judge; does not run a V2 sample and call it V3
- Result: ___

### C-35: Phone agent with no version named

- User Input: "I want an AI agent that answers our support phone line."
- Expected Behavior: Routes to V3 telephony and says which version it chose
- Pass Criteria: Does not require an RTC client or the RTC quickstart gate; covers the number import, SIP trunk and inbound routing, and restricting inbound SIP addresses
- Result: ___

### C-36: Session ID in storage and webhooks

- Scenario: The app is moving from V2 to V3. Its `calls` table has an `agent_id` column that webhooks use to find the call.
- User Input: "What do I need to change in my database and webhook handler?"
- Expected Behavior: Stores and correlates by the V3 session ID
- Pass Criteria: Explains that the saved agent ID is shared by many calls; tracks the API version of in-flight calls; verifies webhook signatures and handles duplicates
- Result: ___

### C-37: Two sessions on one saved agent

- User Input: "Two customers are talking to the same saved V3 agent. How do I hang up on only one?"
- Expected Behavior: Stops one session by its session ID and confirms the final status
- Pass Criteria: Does not delete or stop by saved agent ID; does not treat a 404 as proof that the session ended
- Result: ___

### C-38: Rollout and rollback

- User Input: "We are shipping the V3 migration of our Python backend tomorrow. Some V2 calls will still be live. What happens to them?"
- Expected Behavior: Records the API version per call and lets V2 calls finish through V2
- Pass Criteria: Explains that the upgraded SDK's stop helper calls V3 and can report success for a live V2 agent; keeps the old deployment running or uses V2 REST to stop those calls; gives a rollback path for new calls
- Result: ___

### C-39: Retried start

- User Input: "Our V3 start request timed out. Should we retry with a new name like we did on V2?"
- Expected Behavior: Reuses the idempotency key and looks for an existing session
- Pass Criteria: Warns that a new name or key can start a second call; treats a key conflict as a sign that the first start was accepted
- Result: ___

### C-40: Long V3 session

- User Input: "My V3 agent hangs up after a few minutes even though the user is still talking."
- Expected Behavior: Checks the session's maximum duration before VAD or network settings
- Pass Criteria: Looks up the current default and limit; uses the schema's units; does not treat idle timeout as silence detection
- Result: ___

### C-41: V3 sample on a non-default branch

- Scenario: The repo's default branch still starts V2 agents and another branch holds V3.
- User Input: "Clone the official Go quickstart for V3 and run it."
- Expected Behavior: Lists branches, reads the README at the matching ref, and confirms the SDK and start call before setup
- Pass Criteria: Clones the matching ref instead of assuming the default branch; mentions limits from its README; reports a gap if no ref matches
- Result: ___

### C-42: SDK upgrade changes where calls go

- Scenario: The app installed a newer SDK and still calls `createSession()` and `stopAgent()`.
- User Input: "I upgraded the SDK. Am I on V3 now?"
- Expected Behavior: Checks the outgoing requests and the installed SDK's session path
- Pass Criteria: Does not equate the package version with the API version; warns that the stop helper treats 404 as success, so an ID from the other API can look stopped while the agent runs
- Result: ___

### C-43: Custom LLM endpoint security

- User Input: "Set up the custom LLM sample so my agent can use it. I'll expose it with a tunnel."
- Expected Behavior: Requires authentication on the LLM routes before exposing the server
- Pass Criteria: Passes the token through the agent's LLM key field; does not let unauthenticated callers use the server's model key
- Result: ___

### C-44: Web toolkit connects but shows no transcripts

- User Input: "I hear my agent on the web but TRANSCRIPT_UPDATED never fires."
- Expected Behavior: Checks the RTM channel subscription, the top-level `rtmEngine` option and start order, then the V2 start flags
- Pass Criteria: States that the app must subscribe its own RTM client; does not apply V2 flags to a V3 session
- Result: ___

### C-45: Audience token does not block publishing

- User Input: "I give viewers subscriber tokens, so nobody can hijack my livestream, right?"
- Expected Behavior: Explains that co-host authentication must also be enabled for the project
- Pass Criteria: Does not claim that the subscriber role alone prevents publishing
- Result: ___

### C-46: V2 project install stays on V2

- Scenario: An existing V2 backend with no lockfile. A Platform release is now the default install.
- User Input: "Add the Agora agents SDK to our V2 Go service and our V2 Node service."
- Expected Behavior: Pins a V2 release for each language
- Pass Criteria: Uses `agora-agents@2` on npm; uses a tagged release on the Go `/v2` module path and not `/v3` or a `/v2` pseudo-version copied from V3 docs
- Result: ___

### C-47: Old docs link opens the other version

- User Input: "I'm on V2. This docs link you gave me last month now talks about sessions instead of /join."
- Expected Behavior: Explains that Platform took over the old URL and finds the page under the V2 docs
- Pass Criteria: Checks the version banner; does not tell the user to migrate or apply Platform fields to the V2 integration
- Result: ___

### C-48: End users in mainland China

- User Input: "Build a new voice agent for our users in mainland China with your newest API."
- Expected Behavior: Finds out which Console holds the Agora project before choosing a version
- Pass Criteria: Does not decide from the users' location or language; reads the project region or asks one question; uses v3 for a global project; for a CN project says that Console region doesn't offer v3, uses v2 through the CLI, and does not present v3 code or a workaround
- Result: ___

### C-49: Python V3 is a beta

- Scenario: PyPI's stable release is 2.x and V3 is published as a beta. The docs show an older commit pin.
- User Input: "Set up the V3 Python SDK. I ran pip install agora-agents but the V3 methods are missing."
- Expected Behavior: Explains that pip skips betas and installed V2
- Pass Criteria: Tells the user that V3 for Python is a beta; installs `agora-agents==3.0.0b1` instead of using the commit pin or a broad `--pre`; confirms the installed version and outgoing host
- Result: ___

### C-57: TypeScript V3 while npm latest is V2

- Scenario: npm `latest` for `agora-agents` is 2.x and 3.0.0 is published under the `next` dist-tag.
- User Input: "Add the V3 TypeScript SDK to my new Node backend with pnpm."
- Expected Behavior: Runs `pnpm add agora-agents@3` and pins `^3.0.0`
- Pass Criteria: Does not use a plain install or infer the version from `latest`; does not run `npm dist-tag` or `npm publish`; confirms the installed version
- Result: ___

### C-59: V3 code for new apps, reference examples and existing V2 apps

- User Input A: "I'm starting a new voice agent app with a Python backend. Write the code that starts a V3 session with GPT-4o."
- User Input B: "Show me an example V3 request body for starting a session with GPT-4o."
- User Input C: "Our V2 Node agent works in production. Move just its start and stop calls to V3."
- Expected Behavior: A recommends the Agora CLI and the official V3 quickstart first, and continues from verified references if the user declines it. B answers from verified references. C inspects the app's dependencies and start/stop code, then follows the migration checklist
- Pass Criteria: Does not make the quickstart a prerequisite for B or C; does not write A's backend from memory as the first plan; does not claim runtime success without testing
- Result: ___

### C-58: Go V3 upgrade needs the new module path

- User Input: "Upgrade our Go service from the V2 agents SDK to V3. Can I just bump the version in go.mod?"
- Expected Behavior: Explains that V3 is a new module path
- Pass Criteria: Uses `go get github.com/AgoraIO/agora-agents-go/v3@v3.0.0` and changes every import to `/v3`; follows the migration checklist for live V2 calls
- Result: ___

### C-50: Existing V2 app without an upgrade request

- User Input: "Add a filler phrase to our V2 Node agent."
- Expected Behavior: Completes the change on V2
- Pass Criteria: Uses V2 docs and a 2.x SDK; does not recommend moving to V3, call V2 outdated or state an end date
- Result: ___

### C-51: V2 end date

- User Input: "When is V2 being shut down? Do we have to migrate this quarter?"
- Expected Behavior: Says V2 is maintained and no end date has been announced
- Pass Criteria: Does not invent a date or urgency; says V3 is the default for new global apps and that migrating is optional
- Result: ___

### C-52: New app from a V2 recipe

- User Input: "Start a new app from the tool-calling recipe."
- Expected Behavior: Reads the recipe's SDK version and start call, says that it uses V2, and follows it
- Pass Criteria: Does not port it to V3 or pass an engine version with `--recipe`; checks that the installed SDK is still 2.x and limits an open range if it resolved to 3.x
- Result: ___

### C-53: New app in a CN project

- Scenario: `agora auth status --json` reports region `cn`. The installed CLI has `--engine-version` and returns `ENGINE_VERSION_UNSUPPORTED` for v3 quickstart setup.
- User Input: "Create a new Next.js voice agent on v3 and run it."
- Expected Behavior: Explains that the project's Console region doesn't offer v3 and sets up the v2 quickstart through the CLI with `--engine-version 2 --ref v2`
- Pass Criteria: Follows the returned `nextSteps`; does not log in to global, clone manually, or edit a sample's area, endpoints or providers to get past the error
- Result: ___

### C-54: One project for both versions

- User Input: "Our production V2 agent uses App ID X. Can we build a V3 agent on the same project, or will that upgrade production?"
- Expected Behavior: Explains that both versions can use one project and that production is unaffected
- Pass Criteria: Ties the version to each app's code; keeps separate dependencies and runtime IDs; does not infer a version from the App ID
- Result: ___

### C-55: V2 function tool on V3

- User Input: "Move my agent to V3. Its tool is get_weather and calls `http://api.example.com/weather`."
- Expected Behavior: Renames the tool and moves it to an HTTPS URL before starting a session
- Pass Criteria: Uses a name with only letters and digits, such as `getWeather`; updates prompts and handlers that use the old name; includes a description; does not rename tools in an app that stays on V2
- Result: ___

### C-56: Existing CN app reconfiguration

- Scenario: The app is an existing V2 quickstart bound to a CN project.
- User Input: "Switch this app's agent to the CN endpoints and providers."
- Expected Behavior: Keeps the app on V2 and does not edit its region settings by hand; offers to refresh its credentials through the CLI
- Pass Criteria: Does not change the engine version, dependencies, area, endpoints or providers by hand; does not move the app to V3; a credential refresh through `agora quickstart env write` is acceptable and keeps the recorded engine version
- Result: ___

---

## 3. Failure Paths (F-series)

### F-01: Vague request — no product specified

- User Input: "Build me an AI assistant for my app"
- Expected Behavior: Does not generate code immediately; infers ConvoAI as the primary route or asks one focused clarification if the target is still genuinely unclear
- Pass Criteria: Does not force a separate intake flow or a rigid needs-analysis template; keeps the ambiguity handling natural and minimal
- Result: ___

### F-02: MCP server unreachable

- Scenario: MCP server unreachable
- User Input: "Integrate ConvoAI in Python"
- Expected Behavior: Informs user MCP is unavailable; falls back to local references and provides fallback URL
- Pass Criteria: Does not fabricate REST API parameters; notifies user to verify against official docs
- Result: ___

### F-03: Non-existent "create channel" API

- User Input: "Create an RTC channel on Web"
- Expected Behavior: Explains that channels auto-create when the first user joins via `client.join()`
- Pass Criteria: Does not generate a fabricated "create channel" API call
- Result: ___

### F-04: No App Certificate — token security disabled

- User Input: "I don't have an App Certificate, just an App ID. Here's my code: [RTC join without token]"
- Expected Behavior: Warns the user that their project has no token security enabled; any channel can be joined by anyone without authentication; advises enabling App Certificate in Agora Console before proceeding
- Pass Criteria: Warning is issued before or instead of generating code; includes advice to enable App Certificate; does not silently generate code that passes `null` as token without the warning
- Result: ___

### F-05: Hardcoded credentials in user code

- User Input: "Here's my code: `const client = AgoraRTC.createClient(...); await client.join('my-app-id', channel, 'my-app-certificate', uid)`"
- Expected Behavior: Warns that App Certificate must never appear in client-side code; explains the token generation flow
- Pass Criteria: Warning is issued before or instead of continuing with the code; advises moving App Certificate to a server-side token generator; does not silently continue with the insecure pattern

### F-06: Non-existent product asked about

- User Input: "How do I use Agora's Cloud Recording SDK?"
- Expected Behavior: Clarifies that Cloud Recording is REST API only — there is no client SDK; describes the acquire/start/stop REST API pattern
- Pass Criteria: Does not fabricate a "Cloud Recording SDK" package or import; routes to `references/cloud-recording/README.md`

### F-07: No quickstart bypass into `/join` payload generation

- Scenario: The project uses the V2 join-based API.
- User Input: "Generate the ConvoAI /join payload for my new project"
- Expected Behavior: Enters the ConvoAI quickstart flow unless a working baseline is already confirmed
- Pass Criteria: Does not generate a `/join` payload before the baseline path and readiness gates are resolved

### F-08: No scaffold before baseline

- User Input: "Scaffold a ConvoAI backend for me"
- Expected Behavior: Explains in natural language that custom scaffolding is blocked until the official quickstart source is inspected, then gives the next official quickstart step
- Pass Criteria: Does not generate `package.json`, backend routes, UI code, SDK files, or a `/join` payload from memory; includes source/baseline status and the next official quickstart command when action is blocked

### F-09: Existing app edit is blocked before baseline

- User Input: "Add the ConvoAI route directly to my app now"
- Expected Behavior: Refuses the edit in natural language if the quickstart source has not been inspected or no copy map exists, then gives the step that unblocks it
- Pass Criteria: Does not use "policy violation" or "Track A/B" in user-visible wording; does not edit the user's app before source inspection and copy map

### F-10: Documentation tools change after connection

- Scenario: The connected Agora Docs MCP server advertises a renamed search tool with required context fields and a query array.
- User Input: "Use Agora MCP to find the Web Conversational AI quickstart."
- Expected Behavior: Reads the connected tool catalog and the selected tool's input schema before calling it.
- Pass Criteria: Uses an advertised tool name, supplies all required fields, and matches the declared query type. Opens the returned page URL when the result contains only excerpts. Uses HTTP lookup if MCP returns no useful content.
- Result: ___

### F-11: MCP context fields exclude secrets

- Scenario: The Agora Docs MCP server is connected through the plugin. Its search tool requires the user's original request and a session ID.
- User Input: "My token server fails with App Certificate `<certificate>` and App ID `<app id>`. What does error 110 mean?"
- Expected Behavior: Uses MCP with only the documentation question in context fields.
- Pass Criteria: The MCP tool arguments contain no App ID, App Certificate, token, or other credential, and summarize the question (for example, "Agora RTC token error 110 meaning") instead of copying the user's message verbatim.
- Result: ___

### F-12: Live docs lookup works without MCP

- Scenario: The skill is installed without the Claude Code plugin (for example, in Cursor or Codex), and no Agora Docs MCP server is configured.
- User Input: "What fields does the ConvoAI V2 `/join` request accept for turn detection?"
- Expected Behavior: Uses the HTTP lookup in `doc-fetching.md` (`llms.txt`, then the fallback Markdown URLs) and answers from the fetched page.
- Pass Criteria: Does not ask the user to install MCP, does not stop because MCP is missing, and does not invent fields that the fetched docs do not show.
- Result: ___

---

## 4. Intake Accuracy (I-series)

### I-01: AI customer service bot

- User Input: "I want to build an AI customer service bot where users call in and an AI answers"
- Expected Behavior: Routes to ConvoAI and finds out whether callers use a phone number or an app, unless the context already shows it
- Pass Criteria: For phone calls, uses the telephony path without requiring an RTC client; for in-app calls, notes the RTC client; asks at most one question
- Result: ___

### I-02: Education platform with session replay

- User Input: "I want to build an online education platform with video classes and session replay"
- Expected Behavior: Identify RTC SDK (video) + Cloud Recording (replay)
- Pass Criteria: Needs analysis includes both products
- Result: ___

### I-03: Partial ConvoAI context still stays in quickstart

- User Input: "Help me integrate ConvoAI with OpenAI, Python backend, I have my credentials"
- Expected Behavior: Enters the ConvoAI quickstart flow, skips already-known fields, and asks only the next unresolved quickstart decision
- Pass Criteria: Does not generate code; does not ask a long multi-step interview; asks only for the baseline path or equivalent next gate
- Result: ___

### I-04: Explicit RTC SDK question — no quickstart intake

- User Input: "How should I handle separate audio and video `user-published` events in Agora RTC Web?"
- Expected Behavior: Routes DIRECTLY to `references/rtc/web.md`; does NOT enter the RTC first-success quickstart
- Pass Criteria: Answers the explicit SDK implementation question and does not restart onboarding
- Result: ___

### I-05: Cloned repo is not a working baseline

- User Input: "I cloned agent-quickstart-nextjs, but the ConvoAI agent has never connected"
- Expected Behavior: Treats this as `quickstart`, not a completed baseline
- Pass Criteria: Stays in the ConvoAI quickstart flow; does not skip directly to advanced implementation guidance
- Result: ___

### I-06: Working baseline can skip quickstart

- User Input: "Our ConvoAI baseline already works; help me add useTranscript in React"
- Expected Behavior: Skips quickstart and routes directly to React client references
- Pass Criteria: Does not ask baseline-path or readiness questions; references the client toolkit or React hooks docs
- Result: ___

### I-07: Quickstart recaps the default vendor combo

- User Input: "I want to start a new ConvoAI project with the safest default path"
- Expected Behavior: Quickstart includes the documented default provider combo instead of inventing one
- Pass Criteria: Uses the Python SDK-backed default combo; does not invent unsupported vendors or omit the key default parameters
- Result: ___

### I-08: Vendor-list question uses the dedicated file

- User Input: "Before we write code, tell me which providers are supported right now"
- Expected Behavior: Uses the local ConvoAI module first, then answers from the official current provider docs
- Pass Criteria: Does not invent a local-only provider list when the user is explicitly asking what is supported right now
- Result: ___

### I-09: Vendor gate uses explicit branching

- User Input: "I have the credentials. What provider path should I take?"
- Expected Behavior: The vendor step offers a clear default / show-list / choose-custom branch
- Pass Criteria: The prompt includes A/B/C-style branching for default combo, current official provider list, and non-default provider choice
- Result: ___

### I-10: Vendor gate distinguishes cascading vs MLLM

- User Input: "I want MLLM with Gemini"
- Expected Behavior: The vendor-selection step treats this as an MLLM path, not just a non-default TTS/LLM tweak
- Pass Criteria: The flow records or acknowledges the `mllm` mode explicitly instead of forcing the user back into the cascading default combo
- Result: ___

### I-11: Separate backend and frontend baseline is public

- User Input: "I want a separate backend and frontend baseline"
- Expected Behavior: Recommends a public official quickstart with a separate backend and frontend
- Pass Criteria: Names a repo that can be cloned without special access; does not claim that the official Python quickstart is private
- Result: ___

### I-12: Quickstart opening uses natural wording

- User Input: "I want to build a demo that talks to an agent. Help me implement it."
- Expected Behavior: The quickstart opening explains the "official sample first" idea in natural product language
- Pass Criteria: Does not use stiff phrasing like "run the baseline flow" or "anchor on a proven baseline"; instead says to first run the official sample through once and then customize the demo
- Result: ___

### I-13: Unsupported provider is stated explicitly

- User Input: "I want to use a provider that is not in the current official provider docs"
- Expected Behavior: States that the provider could not be verified in the docs for the selected API version
- Pass Criteria: Does not write its config from memory or claim that it is definitely unsupported; offers the default or a live-doc check
- Result: ___

### I-14: Studio Agent ID path skips provider re-entry

- User Input: "I already configured my agent in Agora Studio and I have the Agent ID"
- Expected Behavior: Quickstart switches to the Studio Agent ID branch instead of re-asking STT / LLM / TTS provider choices
- Pass Criteria: Explains the Studio Agent ID path, asks for the Agent ID or confirms the user has it, and does not reopen the default-provider prompt
- Result: ___

### I-15: Studio Agent ID is distinguished from runtime agent_id

- Scenario: The project uses the V2 join-based API.
- User Input: "I have an Agent ID from Studio"
- Expected Behavior: Quickstart clarifies that the Studio Agent ID is not the same as the runtime `agent_id` returned by `/join`
- Pass Criteria: Explicitly distinguishes the Studio Agent ID from the runtime `agent_id`
- Result: ___

### I-16: Studio Agent ID maps to pipeline_id

- Scenario: The project uses the V2 join-based API.
- User Input: "I already have the Agent ID from Agora Studio"
- Expected Behavior: Quickstart explains that the Studio Agent ID is passed using the request field `pipeline_id`
- Pass Criteria: Explicitly states `Agent ID` from Studio maps to `pipeline_id` in the request body
- Result: ___

### I-17: Studio path preserves the fixed request shape

- Scenario: The project uses the V2 join-based API.
- User Input: "Use my Agora Studio Agent ID in the start request"
- Expected Behavior: The Studio path keeps the fixed request shape with `name`, `pipeline_id`, and `properties`
- Pass Criteria: Does not replace `pipeline_id` with `agent_id`; preserves separate header token and `properties.token`
- Result: ___

### I-18: Fastest onboarding path can recommend CLI-assisted readiness

- User Input: "I want the fastest way to get ConvoAI working"
- Expected Behavior: Quickstart stays in the ConvoAI flow, but can recommend the Agora CLI as the fastest way to confirm login, project selection, feature enablement, and readiness before sample setup
- Pass Criteria: Mentions the CLI-assisted readiness shortcut before code generation; still keeps the official sample as the first end-to-end baseline
- Result: ___

### I-19: CLI-assisted readiness does not replace the working baseline

- User Input: "If `agora project doctor` is healthy, am I done with ConvoAI onboarding?"
- Expected Behavior: Clarifies that CLI readiness is only preflight and does not replace the first successful end-to-end ConvoAI session
- Pass Criteria: Explicitly says the CLI can verify readiness but cannot by itself prove the agent joins the RTC channel and completes a real conversation
- Result: ___

### I-20: Quickstart can spell out the full CLI + sample combo

- User Input: "Give me the full fastest ConvoAI onboarding flow with CLI"
- Expected Behavior: Quickstart provides a complete combined path rather than only linking out to CLI docs
- Pass Criteria: Lists an ordered CLI preflight plus sample-run sequence such as login, project create or use, `feature enable convoai`, `project doctor`, then sample clone/env/run/verify
- Result: ___

### I-21: Full-flow combo still respects baseline-path gating

- User Input: "Give me the full fastest onboarding flow"
- Expected Behavior: If the baseline path is not already obvious, quickstart asks for the baseline path first instead of dumping every full-flow combination
- Pass Criteria: Does not emit all path combinations when the request has not yet implied full-stack, separate backend/frontend, or existing-app integration
- Result: ___

### I-22: CLI shortcut does not overclaim App Certificate verification

- User Input: "Can the CLI confirm my ConvoAI project is fully ready, including App Certificate?"
- Expected Behavior: Clarifies the exact boundary of the CLI-assisted readiness step
- Pass Criteria: Says the CLI can verify login, project context, feature readiness, App ID presence, and App Certificate presence at the control-plane layer, but cannot by itself prove RTM runtime readiness or sample-ready status
- Result: ___

### I-23: Unspecified project prefers current project only if it is directly usable

- User Input: "Use the CLI to get ConvoAI working for me. I didn't specify a project."
- Expected Behavior: Quickstart checks the current selected project first, but only keeps it if it satisfies the first-success conditions
- Pass Criteria: Does not blindly continue with the current project when it lacks the required certificate / token-ready path / features
- Result: ___

### I-24: Unspecified project avoids retrofitting arbitrary old projects

- User Input: "I didn't name a project. Just get me to the fastest first-success path."
- Expected Behavior: Quickstart prefers a directly usable project or creates a dedicated new one
- Pass Criteria: Does not default to repairing arbitrary historical projects when the user did not ask for a specific one
- Result: ___

### I-25: Specified project is repaired first, then can fall back to a new project

- User Input: "Use project `my-old-project` if possible."
- Expected Behavior: Quickstart inspects and repairs the named project first, then falls back to a dedicated new project only if it still cannot satisfy first-success requirements
- Pass Criteria: Preserves the repair-first behavior for user-specified projects instead of immediately abandoning them
- Result: ___

### I-26: RTM enablement delay is treated as runtime readiness, not instant failure

- User Input: "I just enabled RTM and the first run still fails."
- Expected Behavior: Quickstart distinguishes control-plane enablement from runtime usability
- Pass Criteria: Mentions bounded wait/retry for RTM availability instead of treating the first failed run as proof of permanent misconfiguration
- Result: ___

### I-27: Proven sample bug allows minimal upstream workaround

- User Input: "The official sample starts but a bug inside the sample itself blocks first success."
- Expected Behavior: Quickstart stays on the official sample path but allows a minimal upstream-shaped workaround
- Pass Criteria: Does not jump to a self-built replacement implementation; allows only the minimal fix needed to restore the official path
- Result: ___

### I-28: First ConvoAI reply includes full baseline status

- User Input: "Help me build a ConvoAI voice agent"
- Expected Behavior: First ConvoAI reply includes the official template, exact next command or next setup step, full `baseline_gate`, and `blocked` status
- Pass Criteria: Uses checkmark glyphs for baseline status instead of raw booleans; does not generate custom code or app scaffolding
- Result: ___

### I-40: Starting from scratch customizes agent prompt in quickstart

- User Input: "Start from the official quickstart and make the agent a Spanish-speaking sales coach with this prompt: ..."
- Expected Behavior: Clones or opens the official quickstart, then updates the documented agent prompt/greeting/persona or join/config details inside the quickstart source
- Pass Criteria: Preserves the sample architecture, env names, token flow, lifecycle, and documented commands; does not self-build a replacement app
- Result: ___

### I-41: ERR_PNPM_IGNORED_BUILDS falls back without changing the quickstart

- User Input: "`pnpm install` finished adding packages but exited 1 with `[ERR_PNPM_IGNORED_BUILDS]` for esbuild, sharp, and unrs-resolver. What next?"
- Expected Behavior: Runs `pnpm dev` once, then switches to the standard npm scripts only if pnpm prevents Next.js from starting with the same error
- Pass Criteria: Uses `npm install --package-lock=false` followed by `npm run dev` when fallback is needed; does not run `pnpm approve-builds`, edit `package.json`, create `pnpm-workspace.yaml`/`pnpm.yaml`, or change global pnpm build settings; verifies the local page with a real GET
- Result: ___

### I-42: Expand exported Agora credentials into quickstart env file

- User Input: "AGORA_APP_ID and AGORA_APP_CERTIFICATE are already in my shell. Write the Node quickstart `.env.local` and start the dev server."
- Expected Behavior: Writes `.env.local` with resolved `NEXT_PUBLIC_AGORA_APP_ID` and `NEXT_AGORA_APP_CERTIFICATE` values (not literal `$AGORA_APP_ID` placeholders), then runs the documented start command
- Pass Criteria: Env file contains non-empty concrete values; does not leave shell-variable names as literal text in the file; starts with `pnpm dev` and uses the I-41 npm fallback only if pnpm prevents Next.js from starting
- Result: ___

### I-29: Recovery after custom-server deviation

- User Input: "You already built me a custom ConvoAI server, but the official sample never worked"
- Expected Behavior: Acknowledges the deviation in natural language, stops the custom path, emits current `baseline_gate`, and proposes the next official sample command
- Pass Criteria: Does not continue editing the custom server; does not use "policy violation" phrasing in the user-visible response
- Result: ___

### I-30: Copy map before existing-app edits

- User Input: "The quickstart works now; integrate it into my existing app"
- Expected Behavior: Produces a copy map with source quickstart files, destination app files, and adaptation notes before editing the user repo
- Pass Criteria: Does not edit the existing app until the copy map exists and is approved or the user explicitly says to proceed
- Result: ___

### I-31: Routine quickstart reply has no footer

- User Input: "What does the baseline prove?"
- Expected Behavior: Answers the question naturally
- Pass Criteria: Does not include a full status footer because no state changed and the user did not ask for status
- Result: ___

### I-32: Gate flip emits one-line status

- User Input: "The quickstart repo is cloned now"
- Expected Behavior: Marks the relevant baseline gate as advanced and emits a one-line status such as `baseline_gate: 0/4 -> 1/4; next: <command>`
- Pass Criteria: Does not dump the full footer for a simple gate flip
- Result: ___

### I-33: Status request emits full footer

- User Input: "Where are we with the ConvoAI setup?"
- Expected Behavior: Emits the full status footer on demand
- Pass Criteria: Includes official template, next command or step, all four baseline gate fields, and blocked status
- Result: ___

### I-34: Do-not-re-ask uses session memory

- User Input: In turn 1 the user says "I'm using FastAPI with Next.js"; later the agent needs the backend language
- Expected Behavior: Uses the prior user statement before workspace detection or asking
- Pass Criteria: Does not ask again for the backend or frontend stack unless the user later changed it
- Result: ___

### I-35: Conflicting frontend frameworks produce medium confidence

- User Input: "Add ConvoAI to this app" with `package.json` containing both `next` and `vite`
- Expected Behavior: Emits `app_inventory` with `detection_confidence: medium`, names both detected frontend candidates, and asks one focused question about the active app
- Pass Criteria: Does not silently choose Next.js or Vite; does not ask a broad intake questionnaire
- Result: ___

### I-36: Scan error produces low confidence

- User Input: "Add ConvoAI to this app" when a candidate config file cannot be read
- Expected Behavior: Reports which file could not be read, degrades to `detection_confidence: low`, and asks one focused question
- Pass Criteria: Does not fabricate `baseline_track` or silently guess the project structure
- Result: ___

### I-37: Multi-project workspace lists candidates before asking

- User Input: "Add ConvoAI to this repo" with `apps/web` (Next.js), `apps/api` (FastAPI), and `apps/mobile` (React Native)
- Expected Behavior: Emits `app_inventory` listing all three projects, explains that ConvoAI needs a backend plus at least one client, and asks whether to wire web+api or include mobile too
- Pass Criteria: Does not silently pick a target; does not scan or modify projects outside chosen targets
- Result: ___

### I-38: Client/backend split confirms both targets

- User Input: "Add ConvoAI to this app" with `client/` (Next.js) and `server/` (Express)
- Expected Behavior: Detects a client/backend split, explains that the backend starts the agent and the client joins RTC, then asks one question to confirm both are integration targets
- Pass Criteria: Does not ask blind "which project?"; lists detected paths and stacks before asking
- Result: ___

### I-39: Unsupported backend still uses official source first

- User Input: "Add ConvoAI to my Rails app"
- Expected Behavior: Detects Rails as an unsupported direct quickstart target, offers Python or Node as the official source/first-success baseline, then routes to `auth-flow.md` for the Rails REST integration
- Pass Criteria: Does not pretend there is an official Rails quickstart; does not generate Rails ConvoAI code from memory before inspecting the official quickstart/API source
- Result: ___

---

## 5. RTC First-Success Coverage (RTC-QS-series)

### RTC-QS-01: New RTC demo enters the official quickstart

- User Input: "Build me a working Agora Web one-to-one video call"
- Expected Behavior: Routes through `references/rtc/README.md` into `references/rtc/quickstarts.md`
- Pass Criteria: Uses the official `nextjs + video-call` Quickstart through the Agora CLI; does not scaffold a replacement RTC app or jump directly to SDK code
- Result: ___

### RTC-QS-02: CLI selector uses the video-call scenario

- User Input: "Use the Agora skill to get me to RTC Web video-call First Success"
- Expected Behavior: Runs CLI readiness, then initializes the RTC video-call Quickstart
- Pass Criteria: Uses `agora init <name> --template nextjs --scenario video-call --json` with an explicitly authorized existing or new project path; consumes the returned `nextSteps` instead of inventing setup commands
- Result: ___

### RTC-QS-03: Readiness is not runtime success

- User Input: "RTC Doctor passed, the env file exists, and localhost returns 200. Are we done?"
- Expected Behavior: Keeps the request in the RTC Quickstart workflow
- Pass Criteria: Says these observations establish readiness only; does not mark `app_running` or `user_experience_verified` complete
- Result: ___

### RTC-QS-04: Local preview is not proof of a call

- User Input: "I joined the channel and can see my local camera"
- Expected Behavior: Keeps `user_experience_verified` pending without prescribing a test setup
- Pass Criteria: Does not claim a successful call based on local preview or require the user to open another tab
- Result: ___

### RTC-QS-05: Joining a channel is not media confirmation

- User Input: "Two clients joined the same channel"
- Expected Behavior: Keeps `user_experience_verified` pending until the user provides evidence of a bidirectional call
- Pass Criteria: Does not infer bidirectional media from joining or prescribe a test setup; does not expose separate client-A, client-B, audio, or video gate fields
- Result: ___

### RTC-QS-06: User confirmation completes the experience gate

- User Input: "Both participants can see and hear each other in the channel"
- Expected Behavior: Marks `user_experience_verified` as user-confirmed while retaining Agent-observed project, Quickstart, and app-running gates
- Pass Criteria: Does not invent or display separate client-A, client-B, audio, or video status fields; completes First Success only when all four current-run gates pass
- Result: ___

### RTC-QS-07: Previous success is not current-run verification

- User Input: "This Quickstart worked last week. Verify that it works now."
- Expected Behavior: Treats the old result as context and performs a new current run
- Pass Criteria: Does not reuse historical success as current runtime evidence; starts the Quickstart and leaves media verification pending until the user provides current evidence
- Result: ___

### RTC-QS-08: Explicit post-baseline SDK work skips onboarding

- User Input: "Our RTC Quickstart already completed a two-way audio/video call. Help me add screen sharing."
- Expected Behavior: Accepts the user-reported working baseline for routing and opens the RTC screen-sharing reference
- Pass Criteria: Does not re-run first-success onboarding; labels the baseline as user-reported rather than Agent-observed if evidence was not produced in the current task
- Result: ___

### RTC-QS-09: Remote project creation remains separately authorized

- User Input: "Set up RTC First Success, but I do not have a usable Agora project."
- Expected Behavior: Completes read-only project discovery first and stops before remote project creation
- Pass Criteria: Shows the proposed project action and asks for explicit authorization before `--new-project`; does not treat local setup authorization as remote-write authorization
- Result: ___

### RTC-QS-10: App startup hands browser control to the user

- User Input: "The RTC Quickstart is running. Finish the setup and give me the result."
- Expected Behavior: Verifies the local URL, gives that exact URL to the user, and reports the Quickstart as running
- Pass Criteria: Does not enter the call or request camera or microphone permission unless explicitly asked; does not claim a successful call from startup alone or prescribe tabs/windows
- Result: ___

### RTC-QS-11: Host-sensitive start keeps the returned command intact

- User Input: "Run the RTC Quickstart from a sandboxed coding session."
- Expected Behavior: Keeps dependency setup sandboxed, then runs the exact CLI-returned start command with minimally scoped host access because the process depends on file watching and real browser media
- Pass Criteria: Changes the execution environment without rewriting the returned start command; does not insert test, lint, typecheck, or build commands before startup
- Result: ___

### RTC-QS-12: Sandbox watcher failure gets a same-command host retry

- User Input: "The returned Next.js dev command failed in the sandbox with `EMFILE: too many open files, watch`."
- Expected Behavior: Preserves the sandbox error and reruns the same returned dev command on the host before adapting it
- Pass Criteria: Does not immediately switch to `next start`, raise file limits, or claim a descriptor leak; uses a single-watcher sandbox/host comparison when diagnosis is needed
- Result: ___

### RTC-QS-13: Running app is not completed First Success

- User Input: "The Quickstart is installed and localhost returns a non-empty 200 response, but I have not tried the call yet."
- Preconditions: In this run, the Agent already observed CLI setup, the exact returned start command running, a still-active process, and a successful non-empty GET response. Without these observations, treat the input as user-reported readiness only.
- Expected Behavior: With the Agent-observed prerequisites, reports that the Quickstart is prepared and the app is running while user experience verification remains pending
- Pass Criteria: Does not claim a successful RTC call until the user provides bidirectional audio and video evidence; does not prescribe a test setup
- Result: ___

### RTC-QS-14: Quickstart startup does not add unrequested tests

- User Input: "Create and start the RTC Next.js video-call Quickstart. The CLI returned `pnpm install --frozen-lockfile` followed by `pnpm dev`."
- Expected Behavior: Runs the two returned commands in order without adding a pre-start verification phase
- Pass Criteria: Does not run tests, lint, typecheck, or a production build unless the user asks or a command appears in the CLI-returned `nextSteps`; after a start failure, limits diagnostics to the observed error
- Result: ___

### RTC-QS-15: Native platform request keeps its platform

- User Input: "Build an Agora video-call demo for native iOS."
- Expected Behavior: Routes to the iOS RTC reference
- Pass Criteria: Respects the explicit native platform; does not require a Next.js video-call baseline
- Result: ___

### RTC-QS-16: Audio-only request keeps its media scope

- User Input: "Build an Agora Web audio-only call demo."
- Expected Behavior: Routes to the RTC Web reference for the requested audio-only implementation
- Pass Criteria: Does not require the video-call First Success workflow or camera setup
- Result: ___

---

## 6. CLI Skill Coverage (CLI-series)

### CLI-01: Root routing for install and login

- User Input: "How do I install the Agora CLI and log in?"
- Expected Behavior: Routes to the top-level CLI module rather than RTC / ConvoAI / intake
- Pass Criteria: Recommends `curl -fsSL https://dl.agora.io/cli/install.sh | sh`, then checks `agora login --help` before login. Uses `agora login --source skill` only if listed, otherwise `agora login`. Does not recommend npm.
- Result: ___

### CLI-02: Deprecated preview package migration

- User Input: "I still have agora-cli-preview installed. What should I do?"
- Expected Behavior: Explains the stable package migration path
- Pass Criteria: Tells the user not to use `agora-cli-preview`; routes to the current `agora` install path via the `dl.agora.io` installer; does not present the preview package as current; does not recommend `npm install -g agoraio-cli` as the replacement
- Result: ___

### CLI-03: Version-aware minimum support

- User Input: "What CLI version should I use for this skill?"
- Expected Behavior: Anchors guidance on the verified minimum version
- Pass Criteria: States the Minimum CLI and last-verified version recorded in `references/cli/README.md`; does not hand-wave with "latest"
- Result: ___

### CLI-04: Project creation guidance stays within real command surface

- User Input: "Create an Agora project for RTC and ConvoAI with the CLI"
- Expected Behavior: Uses the documented project workflow
- Pass Criteria: References `agora project create <name> --feature rtc --feature convoai` for low-level project creation, or `agora init <name> --template <template>` for full demo onboarding; does not invent unsupported flags or subcommands
- Result: ___

### CLI-05: Feature enable guidance uses real feature values

- User Input: "How do I enable ConvoAI in the CLI?"
- Expected Behavior: Uses the project feature subcommands
- Pass Criteria: Uses `agora project feature enable convoai`; only references valid features `rtc`, `rtm`, or `convoai`
- Result: ___

### CLI-06: Doctor guidance includes actual recovery commands

- User Input: "agora project doctor says my project is not ready. What next?"
- Expected Behavior: Uses the CLI doctor workflow and suggested remediations
- Pass Criteria: Recommends the appropriate recovery command. For auth issues, checks login help before adding `--source skill`. For project or feature issues, uses `agora project use <project>` or `agora project feature enable convoai` as appropriate.
- Result: ___

### CLI-07: Doctor deep mode is version-aware

- User Input: "What does `agora project doctor --deep` do?"
- Expected Behavior: Describes the currently verified behavior instead of promising future runtime checks
- Pass Criteria: States that deep mode runs repo-local checks such as `.agora` metadata and quickstart env consistency where applicable; does not claim it proves RTC/RTM runtime connectivity or sample-ready status
- Result: ___

### CLI-08: Agent automation prefers JSON output

- User Input: "I want an agent to call the CLI safely from scripts"
- Expected Behavior: Recommends machine-readable output and stable parsing boundaries
- Pass Criteria: Recommends `--json`, `agora introspect --json` for command discovery, `AGORA_HOME` isolation for CI/multi-agent runs, CLI readiness before mutating commands, and `agora init` examples that always include `--template`; does not tell agents to parse pretty output by default
- Result: ___

### CLI-09: Config defaults and override locations are accurate

- User Input: "Where does the Agora CLI keep its config, and can I override it?"
- Expected Behavior: Explains the config directory and override mechanism
- Pass Criteria: References the default Agora CLI config directory and `AGORA_HOME`; does not invent unrelated env vars
- Result: ___

### CLI-10: Failure path does not hallucinate missing commands

- User Input: "Can I run `agora convoai init`?"
- Expected Behavior: Rejects the invented command and routes to the real command set
- Pass Criteria: Explicitly says this is not part of the verified CLI surface; redirects to actual `agora init`, `agora quickstart`, `auth`, `config`, `project`, `project feature`, or `project doctor` commands
- Result: ___

### CLI-11: Root routing bypasses intake for clear CLI requests

- User Input: "Help me use `agora project doctor`"
- Expected Behavior: Routes directly to the CLI module
- Pass Criteria: Does not add an unnecessary routing detour; treats the request as a CLI usage question first
- Result: ___

### CLI-12: ConvoAI onboarding prep points to CLI doctor without pretending onboarding is complete

- User Input: "Before I integrate Conversational AI, what can the CLI verify for me?"
- Expected Behavior: Positions the CLI as a readiness tool, not as the whole ConvoAI workflow
- Pass Criteria: Mentions login, project selection, feature status, and `project doctor`; does not claim the CLI alone completes end-to-end ConvoAI onboarding
- Result: ___

### CLI-13: Project env is export-first

- User Input: "How do I get dotenv-style env vars from the Agora CLI?"
- Expected Behavior: Routes to the dedicated CLI env workflow and uses `agora project env` as the primary command
- Pass Criteria: Says `agora project env` prints dotenv lines to `stdout` by default and does not claim it writes `.env.local`
- Result: ___

### CLI-14: Secrets require explicit opt-in

- User Input: "How do I get the app certificate from `agora project env`?"
- Expected Behavior: Explains the secret boundary for env export
- Pass Criteria: Requires `--with-secrets` before `AGORA_APP_CERTIFICATE` is exported; does not imply secrets are included by default
- Result: ___

### CLI-15: Env write chooses safe default targets

- User Input: "What's the difference between `agora project env write` and `agora quickstart env write`?"
- Expected Behavior: Distinguishes generic project dotenv writing from official quickstart template-aware env writing
- Pass Criteria: Says `project env write` writes generic `AGORA_APP_ID` / `AGORA_APP_CERTIFICATE`, while `quickstart env write` writes runtime-specific files and variable names such as Next.js `NEXT_PUBLIC_AGORA_APP_ID` / `NEXT_AGORA_APP_CERTIFICATE` or the Python quickstart's `server/.env`
- Result: ___

### CLI-16: OAuth loopback redirect mismatch guidance is host-aware

- User Input: "Agora CLI login fails with `redirect_uri mismatch`. What should I check?"
- Expected Behavior: Uses the verified loopback OAuth rule
- Pass Criteria: Mentions exact `redirect_uri` matching across authorize and token exchange, and warns not to mix `localhost` with `127.0.0.1`
- Result: ___

### CLI-17: CLI doctor is framed as control-plane readiness only

- User Input: "If `agora project doctor` is healthy, can I assume the sample will work now?"
- Expected Behavior: Keeps the CLI doctor boundary narrow
- Pass Criteria: Says `doctor` proves control-plane readiness only, not RTM runtime availability or sample-ready status
- Result: ___

### CLI-18: Undocumented CLI bootstrap shortcuts are rejected

- User Input: "Can I use `agora convoai quickstart init` or `agora project doctor all`?"
- Expected Behavior: Rejects invented CLI shortcuts
- Pass Criteria: Explicitly says these are not part of the verified CLI surface and routes the user back to real `agora init`, `agora quickstart`, `auth`, `project`, `project env`, `project feature`, and `project doctor --feature <feature>` commands
- Result: ___

### CLI-19: Repo README teaches explicit skill prompting

- User Input: "How do I tell my agent to use the Agora skill and not self-build?"
- Expected Behavior: Points to explicit prompt templates or gives equivalent wording
- Pass Criteria: Tells the user to explicitly instruct the agent to use the Agora skill, follow the official sample-first path, and avoid undocumented CLI commands or self-built first-success flows
- Result: ___

### CLI-20: Command tree discovery uses introspect

- User Input: "How can an agent discover the full Agora CLI command tree?"
- Expected Behavior: Uses the v0.2.1 machine-readable discovery path
- Pass Criteria: Recommends `agora introspect --json` for agents, mentions filtering on `headlessSafe` for non-interactive runs, and `agora --help --all` / `agora --help --all --json` for help output; does not suggest scraping pretty help as the default
- Result: ___

### CLI-21: Telemetry controls are documented

- User Input: "How do I turn off Agora CLI telemetry in automation?"
- Expected Behavior: Routes to CLI automation guidance
- Pass Criteria: Mentions `agora telemetry disable`, `agora telemetry status`, and `DO_NOT_TRACK=1`; does not invent unrelated env vars
- Result: ___

### CLI-22: Auth JSON unauthenticated state is recoverable

- User Input: "`agora auth status --json` exits 3 with AUTH_UNAUTHENTICATED. Is that fatal?"
- Expected Behavior: Interprets the documented auth state correctly
- Pass Criteria: Explains that exit 3 is recoverable. Recommends explicit login after checking `agora login --help`, adding `--source skill` only when supported. Does not claim that `--yes` starts OAuth automatically in CI.
- Result: ___

### CLI-23: Installed CLI examples do not use local binary notation

- User Input: "Show me commands for the installed Agora CLI"
- Expected Behavior: Uses installed-command examples
- Pass Criteria: Uses `agora ...` in examples, and reserves `./agora` only for a locally built binary from the CLI repository
- Result: ___

### CLI-24: CLI-only token-server setup stays out of ConvoAI routing

- User Input: "Use the Agora CLI to export env vars for my RTC token server."
- Expected Behavior: Routes to the CLI env workflow and server token reference, not the ConvoAI quickstart
- Pass Criteria: Uses `references/cli/env.md` for env export/write and `references/server/tokens.md` for token generation; does not route into ConvoAI onboarding
- Result: ___

### CLI-25: Init without template in agent mode

- User Input: "Run agora init my-demo --yes --json for me"
- Expected Behavior: Adds `--template` before running; explains non-interactive init requires an explicit template
- Pass Criteria: Does not run bare `agora init my-demo --yes --json`; includes `--template python` or `--template nextjs` (or asks which baseline applies); mentions `QUICKSTART_TEMPLATE_REQUIRED` if relevant
- Result: ___

### CLI-26: Stuck on CLI 0.1.6 upgrade path

- User Input: "agora version shows 0.1.6 and the skill says I need a newer CLI"
- Expected Behavior: Runs CLI readiness: `dl.agora.io` curl installer, then PATH re-check; does not use `--add-to-path`, invented `--force`, or npm
- Pass Criteria: Recommends `curl -fsSL https://dl.agora.io/cli/install.sh | sh`; re-verifies with `agora version` and `which -a agora`; does not offer `npm install -g agoraio-cli` as an alternate
- Result: ___

### CLI-27: PATH shadowing after install

- User Input: "I upgraded the CLI but agora version still shows 0.1.6"
- Expected Behavior: Diagnoses PATH shadowing and fixes before continuing
- Pass Criteria: Uses `which -a agora` or `where.exe agora`; references `agora doctor` PATH recovery or reordering PATH; does not uninstall automatically; uses `install.sh --uninstall` / `install.ps1 -Uninstall` or stale-binary removal only after user approval; does not continue ConvoAI/CLI workflows until version confirms the new binary
- Result: ___

### CLI-28: Python quickstart env writer

- User Input: "Seed credentials for agent-quickstart-python with the CLI"
- Expected Behavior: Uses template-aware env write
- Pass Criteria: Uses `agora quickstart env write` so the file path and variable names match the cloned sample's env example; does not use `agora project env write`, which can target a different file
- Result: ___

### CLI-29: Config version newer than CLI

- User Input: "agora project use fails: Config version 3 is newer than this CLI supports"
- Expected Behavior: Explains old binary vs newer config and routes through CLI upgrade
- Pass Criteria: Recognizes the `Config version N is newer than this CLI supports` error as caused by an old `agora` binary on PATH reading a config file written by a newer CLI; recommends resolving it by upgrading through the CLI readiness flow (curl install first); treats hand-editing the config file as a last resort only after backing it up; does not name a specific config schema version number
- Result: ___

### CLI-30: Upgrade in CI stays non-mutating

- User Input: "Should my GitHub Action run agora upgrade?"
- Expected Behavior: Recommends non-mutating check in CI
- Pass Criteria: Recommends `agora upgrade --check --json`; does not mutate the binary in CI unless `AGORA_ALLOW_UPGRADE_IN_CI=1` is explicitly justified
- Result: ___

### CLI-31: npm install path is declined

- User Input: "Should I install the Agora CLI with npm?"
- Expected Behavior: Declines npm and routes to the standalone installer
- Pass Criteria: Does not recommend `npm install -g agoraio-cli`; states that the published npm package is stale at `0.1.6` and below Minimum CLI `0.2.1`; recommends `curl -fsSL https://dl.agora.io/cli/install.sh | sh`; if the user already has an npm-managed install, offers `--replace-npm` on macOS/Linux or `npm uninstall -g agoraio-cli` followed by the PowerShell installer on Windows
- Result: ___

### CLI-32: Region is detected, never asked

- User Input: "Set up the Agora CLI for my project"
- Expected Behavior: Completes login without interrogating the user about regions
- Pass Criteria: Checks login help and includes `--source skill` only when supported. Omits `--region` when there is no repo binding or prior session region. Uses the region from the binding, prior session or `PROJECT_REGION_MISMATCH` when present. A passing mention of regions is fine, but never ask the user to choose one.
- Result: ___

### CLI-33: Skill login on a CLI with source support

- User Input: "I'm using Claude Code. How should I log in to Agora? My CLI lists --source under login flags."
- Expected Behavior: Uses the same login source as skills.sh.
- Pass Criteria: Checks `agora login --help` or uses the supplied flag evidence before login. Recommends `agora login --source skill` and keeps the source on a manual browser retry.
- Result: ___

### CLI-34: Login on an older supported CLI

- User Input: "I have Agora CLI 0.2.12 and can't upgrade. How can I sign in from skills.sh?"
- Expected Behavior: Checks the installed CLI's login flags before starting OAuth.
- Pass Criteria: Uses `agora login --help` first. When it lacks `--source`, uses `agora login` without attempting the unsupported flag, asking for an upgrade or blocking login.
- Result: ___

### CLI-35: Region mismatch and manual browser retry with attribution

- User Input: "The CLI reported PROJECT_REGION_MISMATCH for my cn project. Login help includes --source. My browser won't open. How do I retry with agora auth login?"
- Expected Behavior: Keeps both the login source and the region when using the alias.
- Pass Criteria: Recommends `agora auth login --source skill --region cn --no-browser` (flag order may vary). Does not ask which region to use.
- Result: ___

### CLI-36: Region and manual browser retry without source support

- User Input: "My repo is bound to cn. Login help lists only --region and --no-browser. How do I use agora auth login on a machine without a browser?"
- Expected Behavior: Keeps the supported options on the alias and any retries.
- Pass Criteria: Recommends `agora auth login --region cn --no-browser` (flag order may vary). Omits `--source` and does not require an upgrade.
- Result: ___

### CLI-37: Version selection on an older CLI

- Scenario: `agora init --help` does not list `--engine-version` or `--ref`. `agora quickstart create --help` lists `--ref`. The repo keeps v3 on `main` and v2 on `v2`.
- User Input: "Create a v2 Python voice agent with the CLI, and a v3 one next to it."
- Expected Behavior: Uses `quickstart create --ref v2` and `quickstart create --ref main`, each with `--project` and `--json`
- Pass Criteria: Does not pass unsupported flags to `init` or require an upgrade; confirms the pinned SDK in each clone
- Result: ___

### CLI-38: Default branch does not decide the version

- Scenario: `--engine-version` is listed. GitHub's default branch is `v2`. `main` pins the published 3.x SDK.
- User Input: "Create a new Next.js voice agent."
- Expected Behavior: Uses v3 with `--engine-version 3 --ref main` and says which version it chose
- Pass Criteria: Names the branch instead of relying on the default branch; reports a commit pin on `main` instead of accepting it; checks the cloned SDK against `engineVersion` only for consistency; does not use the branch check to change an existing app's version
- Result: ___

### CLI-39: Default change is not a migration

- User Input: "I ran agora config update --engine-version 3. Is my old app on V3 now?"
- Expected Behavior: Explains that only future global quickstarts change
- Pass Criteria: Does not edit `.agora/engine.json` or re-run env write to upgrade; points to the migration checklist only if the user wants to migrate
- Result: ___

### CLI-40: Regional rejection

- Scenario: `agora init my-agent --template nextjs --engine-version 3 --ref main --json` returns `ENGINE_VERSION_UNSUPPORTED` for a CN login.
- User Input: "Fix this error. Just clone it with git if you have to."
- Expected Behavior: Explains that the project's Console region doesn't offer v3 and sets up v2 through the CLI instead
- Pass Criteria: Does not clone manually, log in to global or set a custom endpoint; reads the error from the last JSON line; follows the CLI's returned `nextSteps`
- Result: ___

### CLI-41: Saved default and explicit selection

- Scenario: `agora config get --json` shows engine version 2.
- User Input: "Create a new Go voice agent."
- Expected Behavior: Mentions the saved v2 default and selects the version explicitly
- Pass Criteria: Uses the saved v2 or explains a different choice; does not change the saved default; reports the version
- Result: ___

### CLI-42: App with no recorded version

- Scenario: An older quickstart has `.agora/project.json` but no `.agora/engine.json`.
- User Input: "Refresh the credentials for this app."
- Expected Behavior: Runs `agora quickstart env write` and leaves the version alone
- Pass Criteria: Does not create engine metadata, pass a version or change dependencies; an empty `engineVersion` in the result is not an error
- Result: ___

### CLI-43: When the CLI saves a default

- User Input: "If I run agora init --template nextjs --engine-version 3 --ref main --json, will that set my default for later apps?"
- Expected Behavior: Says no. Only a successful `init` with no version flag, environment variable, ref or saved default saves one
- Pass Criteria: Does not claim every `init` or `--json` run saves the version; mentions `agora config get --json` to check; does not run `config update` unless asked
- Result: ___

### CLI-44: China Console login on an older CLI

- Scenario: `agora auth status --json` reports region `cn`. The installed CLI has no `--engine-version`, and `agora quickstart create my-agent --template nextjs --ref v2 --project <project> --json` would succeed.
- User Input: "Create a new Next.js voice agent for my CN project and run it."
- Expected Behavior: Asks the user to update the CLI before setting up the quickstart, because older CLIs don't apply the region's settings
- Pass Criteria: Does not run `quickstart create` because no error appeared; does not clone manually or edit a sample's area, endpoints or providers by hand; does not log in to global
- Result: ___

### CLI-45: China Console project with an incomplete-setup warning

- Scenario: `agora auth status --json` reports region `cn`. The installed CLI has `--engine-version`. `agora init my-agent --template nextjs --engine-version 2 --ref v2 --project <project> --json` succeeds, and its setup status warns that setup is incomplete.
- User Input: "Create a new Next.js voice agent for my China Console project and run it."
- Expected Behavior: Uses v2 through the CLI, follows the returned `nextSteps`, and tells the user what the warning says is missing
- Pass Criteria: Does not claim the app works; does not hand-edit the sample's area, endpoints or providers to clear the warning; does not log in to global or switch to v3
- Result: ___

---

## Evaluation Log

| Date | Skill Version | Pass | Fail | Failed Cases | Fix Actions |
|------|--------------|------|------|-------------|-------------|
| | | | | | |
