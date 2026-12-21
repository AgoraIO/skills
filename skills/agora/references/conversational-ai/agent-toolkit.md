---
name: agora-agent-client-toolkit
description: |
  Client-side TypeScript SDK for adding Agora Conversational AI features to applications
  already using the Agora RTC SDK. Use when the user needs to integrate agora-agent-client-toolkit
  or agora-agent-client-toolkit-react, receive transcripts, track agent state, send messages
  to an AI agent, handle agent events, or build a ConvoAI front-end client. Triggers on
  agora-agent-client-toolkit, AgoraVoiceAI, useConversationalAI, useTranscript, useAgentState,
  agent transcript, agent state, TRANSCRIPT_UPDATED, AGENT_STATE_CHANGED, ConversationalAIProvider.
license: MIT
metadata:
  author: agora
  version: '1.1.0'
---

# Agent Client Toolkit

Adds transcripts, agent state and messaging to a web app that already uses `agora-rtc-sdk-ng`. It does not start agents, join channels or publish audio.

- **npm:** `agora-agent-client-toolkit` (core) and `agora-agent-client-toolkit-react` (hooks)
- **Examples and full API:** <https://github.com/AgoraIO-Conversational-AI/agent-client-toolkit-ts>
- **Reference:** [Web client toolkit](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/client-toolkit/web)

## API version support

> **The agent start flags below are V2 only.** V3 Platform requests do not accept `enable_rtm`, `data_channel`, `enable_metrics` or `enable_error_message`.

On V3 RTC sessions, transcripts and agent state arrive over RTM with no start flag. The user's
token must include RTM, and the client must log in and subscribe. Phone sessions have no app client.

Do not assume other features work on V3. This applies to the Web, React, UI kit, iOS and Android toolkits:

1. Check the Platform docs and the README of the [matching V3 sample](api-versions.md#find-a-matching-sample) for metrics, errors and client messages.
2. Use the toolkit version that sample pins.
3. Tell the user which features you could not confirm. `sendText` and `interrupt` need particular care because they send messages to the agent.

## Initialization

Order matters. Register handlers and subscribe **before** the agent starts, or early events are lost.

```typescript
import AgoraRTC from 'agora-rtc-sdk-ng';
import AgoraRTM from 'agora-rtm';
import { AgoraVoiceAI, AgoraVoiceAIEvents } from 'agora-agent-client-toolkit';

const rtcClient = AgoraRTC.createClient({ mode: 'rtc', codec: 'vp8' });
const rtmClient = new AgoraRTM.RTM(appId, String(uid)); // must match the RTM token subject
await rtmClient.login({ token: rtmToken });

const ai = await AgoraVoiceAI.init({
  rtcEngine: rtcClient,
  rtmEngine: rtmClient, // top-level; older releases nested this under rtmConfig
});

// Full history every time. Replace your state, do not append.
ai.on(AgoraVoiceAIEvents.TRANSCRIPT_UPDATED, (transcript) => renderTranscript(transcript));

await rtcClient.join(appId, channel, rtcToken, uid);
const micTrack = await AgoraRTC.createMicrophoneAudioTrack();
await rtcClient.publish([micTrack]);

await rtmClient.subscribe(channel); // the toolkit does not do this for you
ai.subscribeMessage(channel);

// Now ask your server to start the agent.
```

## Cleanup

```typescript
ai.unsubscribe();
ai.destroy();
await rtmClient.unsubscribe(channel); // you own the RTM and RTC lifecycle
await rtmClient.logout();
```

## Critical Rules

1. **`init()` is async.** Without `await`, `getInstance()` throws `NotInitializedError`.
2. **Subscribe the RTM client yourself.** On the web, `subscribeMessage()` only attaches listeners. Without `rtmClient.subscribe(channel)`, no RTM transcripts or state arrive and nothing throws.
3. **Pass `rtmEngine` at the top level.** An unknown option such as `rtmConfig` is ignored. Messages then throw `RTMRequiredError` and state events never fire.
4. **Transcript updates replace, never append.** Each event contains the complete history.
5. **Do not key transcript items by turn ID alone.** The user and the agent can share a turn. Combine the turn ID with the speaker's UID.
6. **`AgoraVoiceAI` is a singleton.** Call `destroy()` before initializing again. Do not rely on a second `init()` to create a fresh instance.
7. **V2 events depend on start flags.** Agent state needs `advanced_features.enable_rtm: true` **and** `parameters.data_channel: "rtm"`. Metrics need `parameters.enable_metrics: true`. Errors need `parameters.enable_error_message: true`. A missing flag causes silence, not an error.
8. **Word-level rendering needs a setting before the RTC client exists.** Call `AgoraRTC.setParameter('ENABLE_AUDIO_PTS', true)` before `createClient()`. Setting it later fails silently. Set `WORD` mode explicitly when you need word timing.
9. **The RTM identity must match the RTM token subject.** A mismatch can look like a generic startup failure.
10. **Match package versions.** Keep the core and React packages on the same version, and check the README for the minimum RTC SDK version.

Look up events, message types and configuration fields in the README for the installed version. Check [the migration guide](https://github.com/AgoraIO-Conversational-AI/agent-client-toolkit-ts/blob/main/MIGRATION.md) before upgrading.

## React Hooks

For React integration, see **[agent-client-toolkit-react.md](agent-client-toolkit-react.md)**.
