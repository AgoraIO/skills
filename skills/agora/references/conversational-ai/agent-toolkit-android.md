# ConvoAI Agent Toolkit — Android (Kotlin)

> **Version support:** the V2 start flags and limits are in [API version support](agent-toolkit.md#api-version-support). Read it first for V3.

`ConversationalAIAPIImpl` adds transcripts, agent state, messages and interrupts to an app that already uses the Agora RTC and RTM SDKs. It does not start agents.

- **Install, examples and requirements:** <https://github.com/AgoraIO-Conversational-AI/agent-client-toolkit-kotlin>
- **Reference:** [Android client toolkit](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/client-toolkit/android)

Install the Maven package `io.agora.agents:agora-agent-client-toolkit` as the README describes. Older guidance to copy source files from the demo app is obsolete.

## Setup

```kotlin
import io.agora.conversational.api.*

// rtcEngine is created; rtmClient is created and logged in
val api = ConversationalAIAPIImpl(
    ConversationalAIAPIConfig(rtcEngine = rtcEngine, rtmClient = rtmClient)
)
api.addHandler(eventHandler) // IConversationalAIAPIEventHandler

api.subscribeMessage(channelName) { error ->
    // When error is null, ask your server to start the agent
}

api.loadAudioSettings() // before every join
rtcEngine.joinChannel(token, channelName, uid, channelMediaOptions)
```

## Cleanup

```kotlin
api.unsubscribeMessage(channelName) { }
api.removeHandler(eventHandler)
api.destroy() // the instance cannot be reused
```

## Gotchas

- **Call `loadAudioSettings()` before every `joinChannel`.** With an avatar, pass `Constants.AUDIO_SCENARIO_DEFAULT` because it needs audio mixing.
- **Add the handler and subscribe before the agent starts**, or early events are lost. Unlike the web toolkit, `subscribeMessage` also subscribes to the RTM channel.
- **Callbacks arrive on the main thread.** Keep them short.
- **Implement every abstract handler method.** Generate the stubs in Android Studio. New releases can add required callbacks.
- **Transcript updates are frequent.** Match existing rows on turn ID **and** speaker type. A user and an agent can share a turn ID.
- **Keep base64 images under 32 KB for the whole message.** Use a URL for larger ones.
- **Keep word-mode fallback on.** Without it, transcripts can stay blank when the server sends no word timing.
- **The RTM login ID must match the RTM token subject.**
