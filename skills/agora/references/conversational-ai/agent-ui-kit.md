# Agent UI Kit

> **Version support:** these components display data from the client toolkit. For V3, read [API version support](agent-toolkit.md#api-version-support) first.

React components for ConvoAI interfaces: microphone controls, visualizers, transcripts, avatar video, settings and layout.

- **npm:** `agora-agent-uikit`
- **Components, props and theming:** <https://github.com/AgoraIO-Conversational-AI/agent-uikit>

## Gotchas

- **Some components use subpath imports.** Components that call RTC directly come from `agora-agent-uikit/rtc`. Session-connected ones come from `agora-agent-uikit/session`. A missing export usually means the wrong entry point.
- **Each entry point has its own peer dependencies.** Install only what the README lists for the ones you import.
- **Check toolkit compatibility before using `/session`.** Compare its peer range with the installed `agora-agent-client-toolkit`. If they differ, pass data to the base components yourself.
- **The components do not start agents or manage RTC and RTM.** Set up the [toolkit](agent-toolkit.md) first.
