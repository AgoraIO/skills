# Agora RTC (Video/Voice SDK)

Real-time audio and video communication. Users join channels, publish local tracks, and subscribe to remote tracks.

## Route the Request

First decide whether the user needs a working starting point or a focused RTC
implementation answer.

| Mode | When | Route to |
|---|---|---|
| `quickstart` | Create, run, or reach First Success for a Web one-to-one video call without a working RTC baseline | [quickstarts.md](quickstarts.md) |
| `sdk-implementation` | Explicit SDK/API question, focused code change, review, debugging, non-Web platform, or audio-only request | The matching platform or feature reference below |
| `post-baseline` | The user reports that a real RTC call already worked and now wants another feature | Read the matching feature reference before answering; for Web screen sharing, read [screen-sharing.md](screen-sharing.md), including explanation-only plans |

Respect the requested platform and media type: iOS, Android, React Native,
Flutter, and audio-only requests use the matching reference below, without a
mandatory Next.js video-call baseline. If the platform is unclear, inspect the
existing project first and ask one focused clarification only if still needed.

For Web audio-only requests, read [web.md](web.md) before answering, including
explanation-only plans. Use its audio track lifecycle without adding camera
tracks or requiring a video quickstart. Read the matching feature reference for
post-baseline plans even when no implementation is requested.

A working RTC baseline means the user has confirmed a bidirectional call in the
same channel. A cloned repository, configured env file, healthy Doctor result,
successful build, HTTP response, token response,
local preview, or single-client join does not establish that baseline.

For a request to verify RTC now, prior success is context only. Use current-run
evidence; follow [quickstarts.md](quickstarts.md) when the Web video-call
workflow applies. For a post-baseline feature request, a user's explicit
statement that the call already worked is sufficient
for routing, but label it as user-reported rather than current Agent-observed
evidence.

## Critical Rules

1. **Register event handlers BEFORE joining** the channel, or you will miss events for users already present.
2. **`user-published` fires separately** for audio and video. A user publishing both triggers two events — handle each.
3. **Track cleanup**: Always `stop()` then `close()` local tracks before setting to null. Failure to clean up causes memory leaks and device locks. (React SDK hooks handle this automatically — see `react.md`.)
4. **HTTPS required** for Web SDK (except `localhost`).
5. **Token management is mandatory in production**. Handle `token-privilege-will-expire` (Web) / `onTokenPrivilegeWillExpire` (native) to renew tokens. UID in token must match UID used to join.
6. **Stream bombing prevention**: In production, generate tokens with subscriber role (`kRoleSubscriber` / `RtcRole.SUBSCRIBER`) for audience-only users **and enable co-host authentication for the project**. Without it, a subscriber token does not block publishing.
7. **Audio autoplay (non-standard flows only)**: Browser autoplay policy is not an issue in typical RTC flows because the user has already clicked to join (satisfying the gesture requirement). However, if you auto-join on page load, trigger audio from a non-user event, or run in a headless/test environment, `audioTrack.play()` may be silently blocked. Wrap the join + publish sequence in a user gesture handler in these cases.

## Channel Profiles

- `rtc` (communication): All peers are equal. Best for video calls, conferencing.
- `live` (live streaming): Host/audience roles. Higher bitrate, lower latency for hosts.

## Video Encoder Profiles (Web)

```text
"120p_1"  → 160×120,   15fps, 65kbps
"180p_1"  → 320×180,   15fps, 140kbps
"360p_1"  → 640×360,   15fps, 400kbps
"480p_1"  → 640×480,   15fps, 500kbps
"720p_1"  → 1280×720,  15fps, 1130kbps
"720p_2"  → 1280×720,  30fps, 2000kbps
"1080p_1" → 1920×1080, 15fps, 2080kbps
"1080p_2" → 1920×1080, 30fps, 3000kbps
```

Or use custom config: `{ width: 640, height: 360, frameRate: 24, bitrateMin: 400, bitrateMax: 1000 }`

## Audio Encoder Profiles (Web)

```text
"speech_low_quality"      → mono, 16kHz, 24kbps
"speech_standard"         → mono, 32kHz, 24kbps
"high_quality"            → mono, 48kHz, 40kbps
"high_quality_stereo"     → stereo, 48kHz, 128kbps
```

## Dual Stream (Simulcast)

Send high+low quality streams simultaneously. Subscribers choose which to receive, enabling large-scale calls:

```javascript
// Web: Enable after joining
await client.enableDualStream();
client.setLowStreamParameter({
  width: 160,
  height: 90,
  framerate: 24,
  bitrate: 200,
});
// Switch remote user to low stream
client.setRemoteVideoStreamType(uid, 1); // 0=high, 1=low
```

## Screen Sharing (Web)

Use a separate client instance so screen publishing does not replace the camera
track. Read [screen-sharing.md](screen-sharing.md) for identity, token, system
audio, `track-ended`, and cleanup handling.

## Cross-Platform Interop Notes

When Web, iOS, and Android clients share the same channel:

- **Codec**: `"vp8"` and `"vp9"` scale better in multi-user calls — prefer these over `"h264"`, which does not scale well beyond small groups. If codecs differ between Web and native clients, Agora's server transcodes transparently (works but adds latency).
- **UID types**: iOS uses `UInt` (unsigned 32-bit), Android uses `Int` (signed 32-bit), Web uses `number`. UIDs > 2,147,483,647 wrap to negative on Android. RTM uses **string UIDs** — use `String(rtcUid)` as a mapping convention.
- **Audio profiles**: Align encoder settings across platforms to avoid one side sending stereo 128kbps while another expects mono. Use `"speech_standard"` (Web) / `AUDIO_PROFILE_DEFAULT` (native) for voice calls.
- **Orientation**: Mobile uses adaptive orientation (rotates with device). Web cameras are typically landscape. Handle aspect ratio changes on the viewer side.
- **Dual stream**: Enable on all platforms for large calls, not just Web.

## Platform Reference Files

Read the file matching the user's platform:

- **[quickstarts.md](quickstarts.md)** — official Next.js video-call onboarding and real-device First Success
- **[web.md](web.md)** — `agora-rtc-sdk-ng` (JS/TS): client creation, tracks, events, complete examples
- **[screen-sharing.md](screen-sharing.md)** — Web dual-client screen sharing, system audio, identity, and cleanup
- **[large-scale-subscriptions.md](large-scale-subscriptions.md)** — Web multi-channel viewing and dynamic subscription policy
- **[react.md](react.md)** — `agora-rtc-react` hooks and components
- **[nextjs.md](nextjs.md)** — Next.js / SSR dynamic import patterns (App Router + Pages Router)
- **[ios.md](ios.md)** — `AgoraRtcEngineKit` (Swift): engine setup, delegation, permissions
- **[android.md](android.md)** — `RtcEngine` (Kotlin/Java): engine setup, callbacks, permissions
- **[react-native.md](react-native.md)** — `react-native-agora`: engine init, events, video views, complete example
- **[flutter.md](flutter.md)** — `agora_rtc_engine` (Dart): engine init, events, AgoraVideoView, complete example
- **[cross-platform-coordination.md](cross-platform-coordination.md)** — UID strategy, codec interop, screen sharing across platforms, audio routing, common cross-platform bugs
- **[../conversational-ai/audio-input-diagnostics.md](../conversational-ai/audio-input-diagnostics.md)** — custom or embedded-hardware audio input: verifying sample rate, channel count, cadence, and echo when a ConvoAI agent mishears or misses interruptions

For additional platforms and advanced features: <https://docs.agora.io/en/realtime-media/rtc/get-started-sdk>

For test setup and mocking patterns, see [references/testing-guidance/README.md](../testing-guidance/README.md).

## When to Fetch More

Always use Level 2 fetch for: encoder profile parameter details, error code listings, release notes, Windows/Electron/Unity platform quick-starts. See [../doc-fetching.md](../doc-fetching.md).
