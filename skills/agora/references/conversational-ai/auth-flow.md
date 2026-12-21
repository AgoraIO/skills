---
name: agora-convoai-auth-flow
description: |
  End-to-end token and authentication flow for V2 (join-based) Agora Conversational AI — for
  implementors calling the REST API directly (Java, Ruby, PHP, C#, or any language without an SDK).
  The TypeScript/Python/Go SDKs handle ConvoAI token generation automatically in App
  Credentials mode — use server-sdks.md for those. For V3 use api-versions.md.
  Use this file when: the user needs to understand which token goes where, is building a
  non-SDK backend, or explicitly asks about token types / buildTokenWithRtm / auth flow.
  Triggers on: RTC token, RTM token, ConvoAI token, token flow, auth flow, buildTokenWithRtm,
  three tokens, REST API auth, Java backend, direct REST.
license: MIT
metadata:
  author: agora
  version: '1.1.0'
---

# ConvoAI Auth Flow — End to End (V2)

> **Version: V2 only.** For V3, use [transport and authentication](api-versions.md#v3-transport-and-authentication) for telephony, product-scoped tokens and RTC access.
>
> **Architecture first:** For the full system diagram, start/stop sequence, and component roles, read [architecture.md](architecture.md).
>
> **SDK users:** Pass the App ID and App Certificate to the SDK client and it generates the ConvoAI token and the agent's RTC token. You only mint the two client tokens. See [server-sdks.md](server-sdks.md).

## The Three Tokens

Developers routinely confuse these because all of them use the same App ID and App Certificate.

| Token | Subject | Used by | Where |
|-------|---------|---------|-------|
| **Agent token** (ConvoAI + RTC + RTM) | The agent's UID | Your server and the agent | `Authorization: agora token=<value>` **and** `properties.token` |
| **RTC client token** | The user's UID | Browser or mobile RTC client | RTC `join` |
| **RTM client token** | The user's RTM ID | Browser or mobile RTM client | RTM `login` |

You can issue the two client tokens as one combined RTC + RTM token. Never send the
agent token to a client. It can call the ConvoAI REST API.

## Rules

- **Build the agent token with `ConvoAITokenBuilder`.** It adds the ConvoAI service to
  RTC and RTM. `RtcTokenBuilder.buildTokenWithRtm` does not. Existing integrations may
  still use it, but check the [V2 authentication guide](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/v2/authentication)
  for current support before using it in new code.
- **The agent token must match the request.** Its channel equals `properties.channel` and
  its account or UID equals `properties.agent_rtc_uid`. A token minted for one identity
  and used with another can fail after the start request succeeds.
- **Give the agent a different UID from the user.** Choose a fixed UID instead of `"0"`
  when you mint the token yourself.
- **Mint the RTM client token for the exact RTM login ID**, usually `String(rtcUid)`.
  A mismatch often looks like a generic startup failure.
- **Refresh before expiry.** Tokens last 24 hours at most.
- **Prefer tokens over Basic auth.** A Customer ID and Secret reach every project on the
  account and do not expire. Use them only when the user needs that mode, and keep them
  on the server.

## Protect your session endpoint

Your app needs a server route that mints client tokens and starts an agent. Anyone who
can call it can join channels and start billable agents, so:

1. Authenticate the user with your app's normal login.
2. Derive the UID from that user. Do not trust a `uid` in the request body.
3. Create the channel name on the server, or check that the user may join it.
4. Rate-limit starts per user and limit concurrent agents.
5. Return only the channel, the client tokens and an identifier for this session.
   Check that the caller owns the session before stopping it.

## Sequence

```text
Client                    Your server                     ConvoAI
  |-- start (app login) ------>|                             |
  |                            |-- check user, choose UIDs   |
  |<-- channel, client tokens -|                             |
  |-- RTM login + subscribe    |                             |
  |-- ready ------------------>|-- POST /join -------------->|
  |                            |   header + properties.token |
  |                            |<-- agent_id ----------------|
  |-- RTC join --------------------------------------------->| agent joins channel
  |<== audio, transcripts and state =========================|
```

Subscribing before the agent starts avoids missing early events. If your endpoint
returns tokens and starts the agent in one call, treat the first state events as
possibly missed. For auto-assigned UIDs, see [integration patterns](../integration-patterns.md).

Client setup is in [agent-toolkit.md](agent-toolkit.md). Request fields and token
builder examples in each language are in the [V2 authentication guide](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/v2/authentication).
