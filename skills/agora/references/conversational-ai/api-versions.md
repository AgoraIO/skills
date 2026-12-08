# ConvoAI API Version Selection

Use this file for API migrations, preview requests, or exact lifecycle/schema
questions. Establish the target before copying a payload or SDK example.

## Choose a Coherent Source

1. Read the user's requested API track and inspect the existing base URL,
   dependency lockfile, imports, and official sample revision. Preserve a working
   API integration unless migration is requested.
2. Use [documentation lookup](../doc-fetching.md) to open the ConvoAI guide and API
   indexes for the same documentation version. Read the page's version label;
   do not infer the REST API version from an index filename or SDK major number.
3. Follow that API page's OpenAPI link for the exact host, authentication,
   operation, resource identifier, and request/response schema. Verify the
   selected SDK release supports that API before adapting sample code.
4. For a new project without an explicit preview request, choose the documented
   generally available path. A published preview page or installable prerelease
   does not establish general availability. Check current release documentation.

An internal name such as "v3" is not sufficient evidence for a `/v3` URL or a
particular SDK major. If the name cannot be mapped to an authoritative API page,
ask for that source before producing version-specific implementation changes.
Do not silently switch an existing project to preview to resolve a missing field.

## Lifecycle Gotchas

- Distinguish saved agent configuration from a running conversation. For an API
  that separates agents and sessions, keep their identifiers separate and stop
  the running session when the conversation ends; deleting saved configuration
  is not a substitute for stopping a conversation.
- Do not assume that updating saved configuration changes an active session.
  Check the selected API's session-update semantics, including replacement versus
  merge behavior, before changing a running conversation.
- Verify the server-side stop operation and identifier in the same API version
  used to start the conversation. Do not transplant a legacy leave endpoint into
  a session-based API, or derive the HTTP method from the word "delete".
- Confirm startup through runtime events/media evidence, not merely a successful
  control-plane response. Preserve the existing first-success evidence rules.
- A server SDK, client toolkit, docs version, and REST API can have independent
  version numbers. Check compatibility rather than aligning their numbers.

## Source Entry Points

Discover the current Main and Preview guide/API indexes from
<https://docs.agora.io/llms.txt>. The following pages are useful entry points for
reviewing the Platform resource model; read their version labels and linked
schemas at task time rather than treating these links as a GA declaration:

- [Platform API overview](https://docs.agora.io/en/api-reference/api-ref/conversational-ai/platform.md)
- [Create an agent and start a session](https://docs.agora.io/en/ai/platform/get-started/start-stop-agent.md)

If the selected version's docs or schema are unavailable, report the missing
source and limit the answer to verified invariants. Do not fall back to another
version's payload, auth claims, limits, status enums, or provider configuration.
