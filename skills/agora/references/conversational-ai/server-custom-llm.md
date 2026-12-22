# Custom LLM Server

> **Version: V2 wiring.** The security rules apply to both versions. For V3, check [API versions](api-versions.md#webhooks-tools-and-custom-llm) because the field names differ.

Put your own OpenAI-compatible endpoint between the agent and the model to add RAG, tool calling or conversation memory.

- **Contract and examples:** [Connect your own LLM service](https://docs.agora.io/en/ai/v2/build/custom-model-integration/custom-llm)
- **Sample servers (Python, Node.js, Go):** <https://github.com/AgoraIO-Conversational-AI/server-custom-llm>. Read its README for endpoints, ports, features and setup.

## Security rules

The agent calls your endpoint from Agora's cloud, so the URL must be publicly reachable. Treat it as a public API:

- **Require authentication on every LLM route.** Return 401 when the bearer token is missing or wrong. Pass the token to the agent through the LLM `api_key` field.
- **Never fall back to the server's model key for an unauthenticated caller.** That makes an open relay where anyone can spend your LLM budget.
- Use HTTPS and compare tokens in constant time. Rate-limit callers.
- Older clones of the sample may lack these checks. Update them before deploying.
- Do not log prompts, transcripts or authorization headers by default.

## V2 gotchas

- **Stream standard `chat.completion.chunk` SSE responses.** Non-streaming replies add delay or fail.
- **The first chunk can block interruption.** Send `{"object": "chat.completion.custom_metadata", "metadata": {"interruptable": false}}` first so the user cannot cut off a critical response such as a disclaimer. Follow it with normal chunks.
- **Execute tools on the server side** within your endpoint, and cap the number of passes so a tool loop cannot run forever.
- **Key conversation memory by a trusted user or session ID.** Set size and retention limits.
