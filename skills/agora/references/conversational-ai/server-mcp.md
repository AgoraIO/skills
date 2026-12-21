# MCP Servers and Agent Memory

> **Version: V2 wiring.** The security rules apply to both versions. For V3, check [API versions](api-versions.md#webhooks-tools-and-custom-llm) because the field names differ.

Connect the agent's LLM to an MCP server so it can call tools during a conversation.

- **Configuration:** [Use MCP tools](https://docs.agora.io/en/ai/v2/build/tools/mcp-tools)
- **Sample memory server (Python, Node.js, Go):** <https://github.com/AgoraIO-Conversational-AI/server-mcp>. It shows tools such as `save_memory` and `search_memory` over MCP Streamable HTTP. Read its README for the tool list, ports and build flags.

This MCP server runs tools for your agent. It is unrelated to the [Agora Docs MCP server](../mcp-tools.md), which searches documentation.

## Security rules

Treat the memory sample as a development reference. It takes the user ID from the URL, so anyone who can reach it can read or change another user's memory by guessing an ID. Before deploying one:

- Authenticate every request and reject missing credentials.
- Derive the user from a verified credential, not from the URL or a tool argument.
- Use HTTPS, bind to a private interface behind a proxy and restrict CORS.
- Give users a way to delete their data. Set retention limits.
- Validate tool arguments. The model chooses them, and speech can influence the model.

## Gotchas

- **Enable tools on the agent.** V2 needs `advanced_features.enable_tools: true` in addition to the MCP server entry. Without it the model never calls them.
- **Use a stable user ID for memory.** A channel name or session ID changes between calls, so memory appears to be lost.
- **The server must be reachable from Agora's cloud.** A localhost URL will not work without a tunnel.
- **Keep tools fast.** The user waits in silence while one runs.
