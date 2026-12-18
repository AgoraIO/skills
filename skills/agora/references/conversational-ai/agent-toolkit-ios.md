# ConvoAI Agent Toolkit — iOS (Swift)

> **Version support:** the V2 start flags and limits are in [API version support](agent-toolkit.md#api-version-support). Read it first for V3.

`ConversationalAIAPIImpl` adds transcripts, agent state, messages and interrupts to an app that already uses the Agora RTC and RTM SDKs. It does not start agents.

- **Install, examples and requirements:** <https://github.com/AgoraIO-Conversational-AI/agent-client-toolkit-swift>
- **Reference:** [iOS client toolkit](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/client-toolkit/ios)

Install it with CocoaPods or Swift Package Manager as the README describes. Older guidance to copy source files from the demo app is obsolete.

## Setup

```swift
import AgoraRtcKit
import AgoraRtmKit
import AgoraAgentClientToolkit

// rtcEngine is created; rtmKit is created and logged in
let config = ConversationalAIAPIConfig(rtcEngine: rtcEngine, rtmEngine: rtmKit, renderMode: .words)
let api = ConversationalAIAPIImpl(config: config)
api.addHandler(handler: self) // ConversationalAIAPIEventHandler

api.subscribeMessage(channelName: channelName) { error in
    // On success, ask your server to start the agent
}

api.loadAudioSettings() // before every join
rtcEngine.joinChannel(byToken: token, channelId: channelName, info: nil, uid: userId)
```

## Cleanup

```swift
api.unsubscribeMessage(channelName: channelName) { _ in }
api.removeHandler(handler: self)
api.destroy() // the instance cannot be reused
```

## Gotchas

- **Call `loadAudioSettings()` before every `joinChannel`.** With an avatar, use `loadAudioSettings(scenario: .default)` because it needs audio mixing.
- **Add the handler and subscribe before the agent starts**, or early events are lost. Unlike the web toolkit, `subscribeMessage` also subscribes to the RTM channel.
- **Update UI on the main thread.** Dispatch from handlers explicitly.
- **Transcript updates are frequent.** Match existing rows on turn ID **and** speaker type. A user and an agent can share a turn ID.
- **Keep base64 images under 32 KB for the whole message.** Use a URL for larger ones.
- **Keep word-mode fallback on.** Without it, transcripts can stay blank when the server sends no word timing.
- **The RTM login ID must match the RTM token subject.**
- **Let Xcode generate handler stubs and message initializers.** Names and labels change between releases.
