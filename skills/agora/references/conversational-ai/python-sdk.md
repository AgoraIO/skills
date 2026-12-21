---
name: agora-server-sdk-python
description: |
  V2 Python SDK for Agora Conversational AI server-side integration. Use when the user is
  building or maintaining a V2 Python backend to start/stop/manage ConvoAI agents. For V3
  Platform sessions use api-versions.md. Triggers on:
  agora-agents Python, agent_server_sdk_python, AsyncAgora, AsyncAgentSession,
  pip install agora-agents, Python ConvoAI server, agora_agent.
license: MIT
metadata:
  author: agora
  version: '1.2.0'
---

# ConvoAI Server SDK — Python (V2)

> **Version: V2 only.** For V3, use [API versions](api-versions.md). To upgrade an existing V2 integration, use [SDK migration](sdk-migration.md).

**Package:** `agora-agents` on PyPI. The import name is `agora_agent`.
**Examples and vendor options:** <https://github.com/AgoraIO/agora-agents-python/tree/release/v2.x>

Read the README at the installed version before writing code. Keep a V2 project
on `agora-agents>=2.21.0,<3`. Later majors, including their betas, target Platform. Auth modes, session states and shared gotchas are in
[server-sdks.md](server-sdks.md).

## Sync vs Async

Two parallel APIs exist:

| Use case | Client | Create the session with |
|----------|--------|-------------------------|
| Sync (scripts, Flask, Django) | `Agora` | `agent.create_session(...)` |
| Async (FastAPI, aiohttp, asyncio apps) | `AsyncAgora` | `agent.create_async_session(...)` |

- **Match both halves.** `create_session()` returns a sync session even when the client is async.
- Use the async pair in any async framework. A sync call blocks the event loop.
- Await `start()`, `stop()` and `client.stop_agent(...)` on the async path.

## Gotchas

- `Agent` requires the `client`. The unique name belongs to the session, not the agent.
- `agent_uid` is a string and `remote_uids` is a required list of strings.
- Token helpers are package functions, not client methods.
- Method names are snake_case versions of the TypeScript ones.
- Enable debug logging only in development. It redacts known credentials, but prompts and other request data still appear in logs.
- Run tests with `DeprecationWarning` enabled to find options that will be removed. Do not rely on a fixed list.
