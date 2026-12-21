# ConvoAI Studio Agent ID

Use this file when the user already configured an agent in Agora Studio and wants to reuse it. Studio is the source of truth, so do not re-ask for STT, LLM or TTS choices unless the user wants to replace that configuration.

## Identify which Studio created it

Agora Console opens the Platform Studio by default. The previous Studio is still reachable, and its agents are separate.

| Created in | API | How to use the ID |
|---|---|---|
| Previous (legacy) Studio | V2 | Send it as `pipeline_id` in the `/join` request |
| Current Studio | V3 Platform | Deploy the agent, then use its agent ID to start a [Platform session](api-versions.md#v3-lifecycle-and-migration-from-v2). See [Connect your agent](https://docs.agora.io/en/ai/studio/deploy/connect-agent) |

If the user does not know, ask whether the agent appears in the Studio that Console
opens by default, or check which API their app already calls. Do not assume an ID from one works in the
other. Read the [Studio overview](https://docs.agora.io/en/ai/studio) if this has changed.

## Three IDs that are easy to confuse

- **Studio Agent ID** identifies saved configuration.
- **V2 runtime `agent_id`** comes back from `/join` and identifies one live agent.
- **V3 `agent_session_id`** comes back from starting a session and identifies one live session.

Stop a conversation with its runtime ID, never with the Studio Agent ID.

## V2 request rules

- Copy the Agent ID from the Studio Agents page and send it as `pipeline_id`. Never rename that field to `agent_id`. The agent must be published.
- Keep `name` unique per project. Reusing the channel name works only if channels are unique.
- Pass `channel`, `agent_rtc_uid` (string), `remote_rtc_uids` (array of strings) and `token` inside `properties`.
- Use an agent token whose UID matches `agent_rtc_uid`. The same token can go in the `Authorization` header and `properties.token`. See [auth-flow.md](auth-flow.md).
- Omit `llm`, `tts` and `asr` unless the user wants to override the Studio settings.
- Check the current [V2 REST reference](api-versions.md#select-the-target) for required fields and the response shape before generating code.

## Workflow

1. Start from the official quickstart that matches the version. For an existing app, also follow [integration-from-quickstart.md](integration-from-quickstart.md).
2. Find where the sample builds its agent configuration. Replace only that part with the Studio Agent ID.
3. Store the ID as `AGORA_STUDIO_AGENT_ID` in the sample's existing config style. Keep its token flow, channel handling and UI.
4. Save the runtime ID from the start response and use it to stop the conversation.
5. Verify a real conversation before saying it works.
