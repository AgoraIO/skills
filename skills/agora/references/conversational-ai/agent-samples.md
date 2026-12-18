# Agent Samples

> **Version: V2.** These samples use the join-based API. For V3, [find a matching sample](api-versions.md#find-a-matching-sample).

Backend and frontend clients for Agora Conversational AI, for use after the first quickstart works.

- **Repo:** <https://github.com/AgoraIO-Conversational-AI/agent-samples>
- **Coding guide:** <https://github.com/AgoraIO-Conversational-AI/agent-samples/blob/main/AGENT.md>

The repo includes a Python backend, React voice and video-avatar clients, and simple
HTML clients. Read `AGENT.md` at the cloned revision for setup commands, ports,
runtimes and current provider settings.

## Profile system

- Config uses `<PROFILE>_<VARIABLE>` names. A client that sends `profile=VOICE` makes the backend load the `VOICE_*` variables. Profile names are case-insensitive.
- Inspect the current sample config before describing a profile's pipeline.

## Gotchas

- **MLLM uses `LOCATION`, not `REGION`.** The sample reads `<PROFILE>_MLLM_LOCATION`. A missing location is a common cause of agent creation failures.
- **These env vars are not API fields.** Do not turn them into a V2 or V3 JSON request by name. For V3, see [MLLM](api-versions.md#mllm).
- **Read current model and voice values** from the sample config or provider docs.
- **`NEXT_PUBLIC_*` variables must be set at both build time and run time** in production.
- **An RTM "user offline" error can hide a failed start.** The agent never joined. Check the backend log for the ConvoAI response first.
- **Authorization is optional in the backend config.** Without an explicit header, the backend generates a token from the App ID and App Certificate. See [V2 authentication](auth-flow.md).
- **Add user authentication before exposing the backend.** See [protect your session endpoint](auth-flow.md#protect-your-session-endpoint).

## Companion servers

- [Custom LLM server](server-custom-llm.md)
- [MCP server](server-mcp.md)
