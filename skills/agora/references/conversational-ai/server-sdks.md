---
name: agora-convoai-server-sdks
description: |
  V2 server-side SDKs for Agora Conversational AI: TypeScript, Python, and Go wrappers around the
  join-based ConvoAI REST API. Use when the user is building or maintaining a V2 backend to
  start/stop/manage ConvoAI agents. For V3 Platform sessions use api-versions.md.
  Triggers on: agora-agents, AgoraClient, AgentSession, session.start, session.stop,
  agent server SDK, ConvoAI backend, ConvoAI server, withStt, withLlm, withTts.
license: MIT
metadata:
  author: agora
  version: '1.1.0'
---

# ConvoAI Server SDKs (V2)

> **Version: V2 only.** For V3, use [API versions](api-versions.md). To upgrade an existing V2 integration, use [SDK migration](sdk-migration.md).

TypeScript, Python and Go SDKs wrap the ConvoAI REST API. For any other backend
language, call the REST API directly with [auth-flow.md](auth-flow.md).

## Get current code from the SDK

Client options, vendor classes and their parameters change between releases. Copy
examples from the README at the version the project has installed:

| Language | Package | V2 source of truth |
|---|---|---|
| TypeScript | `agora-agents` | <https://github.com/AgoraIO/agora-agents-ts/tree/release/v2.x> |
| Python | `agora-agents`, imported as `agora_agent` | <https://github.com/AgoraIO/agora-agents-python/tree/release/v2.x>, plus [python-sdk.md](python-sdk.md) |
| Go | `github.com/AgoraIO/agora-agents-go/v2` | <https://github.com/AgoraIO/agora-agents-go/tree/release/v2.x>, plus [go-sdk.md](go-sdk.md) |

V2 fixes ship as 2.x releases from the `release/v2.x` branch, while `main` can hold V3.
Existing apps in a Console region without V3 stay on these SDKs with the settings they already have. Keep them on V2 and don't change their area, endpoints, providers or other region settings by hand, even on request. See [Console regions](api-versions.md#console-regions).

V2 patches come from each SDK's `release/v2.x` branch. Find a project's version in its pinned dependency, never from npm `latest` or PyPI's default.

**Do not upgrade into Platform by accident.** Read the lockfile before installing or
upgrading, and pin the V2 release:

- **TypeScript and Python** — Stay on major version 2: `npm install agora-agents@2`, or
  `agora-agents>=2.21.0,<3` for Python. A bare install, or an open range such as `>=2.3.0`, moves to V3 once
  3.x becomes the registry default: when npm `latest` is promoted, or when a stable Python 3.x ships.
- **Go** — Stay on the `/v2` module path with a tagged release, such as v2.21.0. V3 releases use `/v3`. Do not copy a `/v2`
  pseudo-version from V3 docs or samples, because early V3 prereleases used that path. Official
  v2 quickstarts pin v2.21.0.

Every language follows the same shape:

1. Create a client with the region and one set of credentials.
2. Create an agent from that client, then add STT, LLM and TTS vendors.
3. Create a session with a channel, a string agent UID and the remote UIDs to hear.
4. Start the session and store the returned ID. Stop it by that ID.

## Auth Modes

Pass exactly one set of credentials:

- **App Credentials** (App ID + App Certificate): the SDK generates a fresh ConvoAI token per REST call and the agent's RTC token. Recommended for production. The App Certificate never leaves your server.
- **Token Auth**: a pre-built token you supply. It needs the ConvoAI service plus RTC and RTM. See [auth-flow.md](auth-flow.md). The SDK **reuses it for every request** and does not refresh it. Without an App Certificate, also pass the agent's RTC token when creating the session.
- **Basic Auth** (Customer ID + Customer Secret): long-lived secrets that reach every project on your account. Avoid them for V2 app backends when App Credentials work.

## Session State Machine

Sessions follow a strict state sequence. Calling methods outside the valid states throws an error:

| State | `start()` | `stop()` | `say()` / `interrupt()` / `update()` |
|-------|-----------|----------|---------------------------------------|
| `idle` | ✅ | ❌ | ❌ |
| `starting` | ❌ | ❌ | ❌ |
| `running` | ❌ | ✅ | ✅ |
| `stopping` | ❌ | ❌ | ❌ |
| `stopped` | ✅ | ❌ | ❌ |
| `error` | ✅ | ❌ | ❌ |

## Gotchas

- **`running` and the `started` event do not mean the agent joined.** The SDK sets them when the start request returns. Wait for the agent's RTC `user-joined` event before expecting audio.
- **Do not restart blindly after `error`.** The SDK also enters `error` when `stop()` fails, so the first agent may still be running. Confirm its status before calling `start()` again.
- **`stop()` treats 404 as already stopped** and resolves without throwing. A Platform session ID can therefore look stopped while it keeps running. The reverse happens with a V2 ID after an SDK upgrade. See [same names, different API](sdk-migration.md#same-names-different-api).
- **In a stateless backend**, store the returned ID and stop through the client from another request handler.
- **Session events are in-process**, not HTTP webhooks. They do not survive a restart or reach other instances.

## Avatar + TTS Sample Rate

Avatar vendors require a specific TTS sample rate. A mismatch fails at session
start. An unset rate may only log a warning, so set it explicitly. Look up the
vendor's required rate in the current avatar docs or the installed SDK's avatar class.
