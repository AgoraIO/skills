---
name: agora-server-sdk-go
description: |
  V2 Go SDK for Agora Conversational AI server-side integration. Use when the user is
  building or maintaining a V2 Go backend to start/stop/manage ConvoAI agents. For V3
  Platform sessions use api-versions.md. Triggers on:
  agora-agents-go, github.com/AgoraIO/agora-agents-go, agentkit Go,
  AgentSession Go, Go ConvoAI server, context.Context agent, go get agora agent.
license: MIT
metadata:
  author: agora
  version: '1.1.0'
---

# ConvoAI Server SDK — Go (V2)

> **Version: V2 only.** For V3, use [API versions](api-versions.md). To upgrade an existing V2 integration, use [SDK migration](sdk-migration.md).

**Module:** `github.com/AgoraIO/agora-agents-go/v2`
**Examples and vendor options:** <https://github.com/AgoraIO/agora-agents-go/tree/release/v2.x>

**Keep the `/v2` suffix** in `go get` and in every import. Without it, Go resolves an
old release whose module name does not match. V3 releases use `/v3`. Use a tagged `/v2`
release such as v2.21.0, because some untagged `/v2` builds are early V3 prereleases. Leave the pin in an official `v2` quickstart as it is.

Read the README at the version in `go.mod` before writing code. Auth modes, session
states and shared gotchas are in [server-sdks.md](server-sdks.md).

## context.Context Pattern

Session and client calls take `ctx context.Context` first. Use it to bound each call:

```go
startCtx, cancel := context.WithTimeout(ctx, 10*time.Second)
defer cancel()

agentID, err := session.Start(startCtx)
if err != nil {
    return fmt.Errorf("start agent: %w", err)
}

// From another request handler, use a fresh context instead of the one used to start.
if err := client.StopAgent(stopCtx, agentID); err != nil {
    return fmt.Errorf("stop agent: %w", err)
}
```

- The timeout covers the REST request. Success does not mean the agent joined the channel.
- If a start times out, check for a running agent before retrying.
- Do not stop an agent with a request context that is already canceled.

## Gotchas

- `NewAgent` requires the client. A `nil` client panics.
- General settings are functional options on `NewAgent`. STT, LLM and TTS are chained methods on the agent.
- Vendor types live in the `agentkit/vendors` package.
- Agent and remote UIDs are strings.
- `Status()` is a method, not a field.
- `Stop` returns `nil` when the agent is already stopped (404).
