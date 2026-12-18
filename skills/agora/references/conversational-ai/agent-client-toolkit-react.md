---
name: agora-agent-client-toolkit-react
description: |
  React hooks for Agora Conversational AI client integration. Use when the user is building
  a React app with Agora ConvoAI and needs agora-agent-client-toolkit-react hooks.
  Triggers on useTranscript, useAgentState, useAgentError, useAgentMetrics,
  ConversationalAIProvider, agora-agent-client-toolkit-react, React ConvoAI hooks,
  agent transcript React, agent state React hook.
license: MIT
metadata:
  author: agora
  version: '1.1.0'
---

# Agent Client Toolkit — React

> **Version support:** the start flags mentioned here are V2 only. For V3, read [API version support](agent-toolkit.md#api-version-support) first.

React hooks over the `AgoraVoiceAI` singleton. Use them alongside `agora-rtc-react`, which handles microphone tracks, joining, publishing and remote users.

**Examples and hook reference:** [package README](https://github.com/AgoraIO-Conversational-AI/agent-client-toolkit-ts/blob/main/packages/react/README.md)

## Pattern

Create and log in the RTM client before rendering the provider. Subscribe it to the channel before the agent starts.

```tsx
import { useMemo } from 'react';
import { AgoraRTCProvider } from 'agora-rtc-react';
import { ConversationalAIProvider, useTranscript } from 'agora-agent-client-toolkit-react';

// rtmClient is already logged in and has run: await rtmClient.subscribe(channel)
function Conversation({ rtcClient, rtmClient, channel }) {
  const config = useMemo(() => ({ channel, rtmEngine: rtmClient }), [channel, rtmClient]);

  return (
    <AgoraRTCProvider client={rtcClient}>
      <ConversationalAIProvider config={config}>
        <Transcript />
      </ConversationalAIProvider>
    </AgoraRTCProvider>
  );
}

function Transcript() {
  const transcript = useTranscript(); // full history; render it as-is
  return (
    <ul>
      {transcript.map((item) => (
        <li key={`${item.uid}-${item.turn_id}`}>{item.text}</li>
      ))}
    </ul>
  );
}
```

`useConversationalAI` is a single-hook alternative for simple apps. Use the provider when several components need the data.

## Critical Rules

1. **RTM must be ready before the provider mounts.** The toolkit re-initializes only when the RTC client or channel changes. An `rtmEngine` or `renderMode` supplied later is silently ignored, so delay rendering until the RTM client has logged in.
2. **Subscribe the RTM client to the channel yourself.** The provider does not manage RTM login, channel subscription or logout.
3. **Pass `rtmEngine` at the top level of `config`**, not inside `rtmConfig`.
4. **`AgoraRTCProvider` must be the outer wrapper.** `ConversationalAIProvider` throws without it.
5. **Standalone hooks need `ConversationalAIProvider`.** They receive nothing without it.
6. **Keep `config` stable with `useMemo`.**
7. **Create RTC and RTM clients once, outside render.** In Next.js, create them only in the browser. See [nextjs.md](../rtc/nextjs.md).
8. **Keep the React and core packages on the same version.**
9. **The RTM user ID must match the RTM token subject**, usually `String(rtcUid)`.

Agent state, metrics and error hooks also depend on the [V2 start flags](agent-toolkit.md#critical-rules).
