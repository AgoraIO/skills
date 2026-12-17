# Conversational AI API versions

## Select the target

- **V3 / Conversational AI Platform** uses [Platform guides](https://docs.agora.io/en/ai/platform)
  and the [Platform REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform).
  Follow this route for explicit V3 requests even when the site labels it Preview.
- **V2 / join-based Voice Agent** uses the [V2 REST reference](https://docs.agora.io/en/api-reference/api-ref/conversational-ai).
  Maintain existing integrations on their requested version. In V2, `/join` returns
  a runtime `agent_id`. A Studio `pipeline_id` identifies configuration.
- For an existing app, inspect the backend requests, locked SDK and sample revision.
  If the requested target differs, explain the mismatch before adapting the code.
  For new work without a version preference, follow the current generally available
  guide and compatible quickstart. Check release notes before claiming availability.

## V3 lifecycle and migration from V2

1. Choose a saved agent for reusable configuration. Create it once or reuse a
   verified agent in the same project. For per-call inline configuration, check
   [ephemeral sessions](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform/start-ephemeral-session).
   This is the closest fit for an app that builds its V2 configuration on every call.
2. [Start a session](https://docs.agora.io/en/ai/platform/get-started/start-stop-agent)
   on the server. Keep reusable configuration separate from channel, participant
   identity and media credentials. Verify Studio ID compatibility before reuse.
   Keep provider credentials server-side and follow the selected guide for managed
   models or provider secret references.
3. In Platform, `agent_id` identifies saved configuration. Store the returned
   `agent_session_id` per conversation. Update persistence, client responses,
   webhook correlation, logging and test fixtures that assumed a V2 runtime ID.
   Two simultaneous calls using one agent must be independently controllable.
4. Confirm RTC presence and actual media exchange. A successful start response
   alone proves neither. Use session operations for live state and changes.
   Check update semantics before replacing nested settings or renewing tokens.
5. [Stop the session](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform/stop-session)
   by its runtime ID on hangup or failure. Preserve the saved agent. During rollout,
   retain the API version with each active call so V2 calls finish on V2.

## Verify before generating code

Use [live lookup](../doc-fetching.md) for the selected operation and its matching
OpenAPI schema when available. Verify host, method, auth, IDs, payload and response.
Never derive a URL from “V3”, a docs label or an SDK major. If sources conflict or
omit a field, identify the gap and use only verified details. Ask for the matching
spec or revision if needed. Never fill gaps with another version's examples.

For Platform SDKs, check the installed package against the official
[TypeScript](https://docs.agora.io/en/api-reference/api-ref/server-sdk/platform/typescript),
[Python](https://docs.agora.io/en/api-reference/api-ref/server-sdk/platform/python) or
[Go](https://docs.agora.io/en/api-reference/api-ref/server-sdk/platform/go) reference.
Check the actual session calls and dependency pins of any SDK branch, quickstart,
CLI template or recipe before using it. If it still targets V2, find a matching
official revision or report the gap. Keep the requested target and the
[quickstart evidence rules](quickstarts.md) for demos.

## MLLM

V3 includes multimodal LLM (MLLM) support. A missing preview section does not
establish lack of support or confirm availability for a specific provider.
Preserve the requested multimodal path. Check the matching provider guide, schema
or verified SDK example for model, credentials, location and audio settings.
If details are absent, explain what remains unverified. Do not substitute a
cascading ASR → LLM → TTS pipeline or convert [sample environment variables](agent-samples.md)
into Platform request fields.
