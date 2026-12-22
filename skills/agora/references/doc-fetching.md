# Documentation Lookup

## Level 1 — Bundled References

Check the relevant file under `skills/agora/references/`. These are inline-stable:
RTC init patterns, RTM messaging, token generation, ConvoAI gotchas and generation
rules. For current API contracts and release status, continue to Level 2 even when examples exist.

## Level 2 — Live Docs

For ConvoAI, follow [API versions](conversational-ai/api-versions.md). Check that MCP results, HTTP pages and fallback links describe the selected API before using them.

If Agora Docs MCP is available in the current runtime, prefer it for Level 2 lookup.
Follow [mcp-tools.md](mcp-tools.md) to discover the available tools and read their input schemas before calling them, and follow its rules for [data sent to the server](mcp-tools.md#data-sent-to-the-server).
Otherwise, use the HTTP fetch flow below. If MCP returns no useful content, use the same HTTP flow.
MCP is optional: do not ask the user to install it, and do not block on it.

1. Fetch the docs index:

   ```http
   GET https://docs.agora.io/llms.txt
   ```

2. It lists section indexes, not every page. Open the section index that matches the
   product, and any further index it links to, until you find the page.
3. Fetch the page and use its content to answer. Most docs URLs have a much smaller
   Markdown version when you append `.md`.

**ConvoAI version trap:** the docs publish separate indexes, labeled **Platform** (V3) and **Legacy** (V2, still maintained).
Match the label and the version banner on the page, never the number in an index
filename. An index ending in `-v2` can describe the Platform, which this skill calls V3.
See the [version table](conversational-ai/api-versions.md#select-the-target). From any
Platform page, the "Version index" link at the top opens the matching index.

Old links without `/v2` can open the Platform page.

With MCP search, check each result's `breadcrumbs` or page banner for the version.
An unfiltered query can mix both.

## Fallback

If `llms.txt` is unreachable or the fetched URL returns no useful content, try these
known markdown entry points directly:

| Product / Language | Markdown URL |
|---|---|
| RTC (Web/general) | <https://docs.agora.io/en/realtime-media/rtc/get-started-sdk.md> |
| RTM (Web/general) | <https://docs.agora.io/en/realtime-media/rtm/quickstart/web.md> |
| RTM (iOS) | <https://docs.agora.io/en/realtime-media/rtm/quickstart/ios.md> |
| RTM (Android) | <https://docs.agora.io/en/realtime-media/rtm/quickstart/android.md> |
| ConvoAI Platform (V3) | <https://docs.agora.io/en/ai.md> |
| ConvoAI Platform REST API (V3) | <https://docs.agora.io/en/api-reference/api-ref/conversational-ai.md> |
| ConvoAI Voice Agent (V2) | <https://docs.agora.io/en/ai/v2.md> |
| ConvoAI Voice Agent REST API (V2) | <https://docs.agora.io/en/api-reference/api-ref/conversational-ai/v2.md> |
| Cloud Recording | <https://docs-md.agora.io/en/cloud-recording/get-started/getstarted.md> |
| Server Gateway (C++) | <https://docs.agora.io/en/realtime-media/rtc-server-sdk/quickstart/linux-cpp.md> |
| Server Gateway (Java) | <https://docs.agora.io/en/realtime-media/rtc-server-sdk/quickstart/linux-java.md> |
| Server Gateway (Python) | <https://docs.agora.io/en/realtime-media/rtc-server-sdk/quickstart/python.md> |
| Server Gateway (Go) | <https://docs.agora.io/en/realtime-media/rtc-server-sdk/quickstart/go.md> |
| Tokens | <https://docs.agora.io/en/realtime-media/rtc/build/authenticate-users/deploy-token-server.md> |

## Agora Docs MCP Server (optional)

Agora also provides `agora-docs-mcp`, an MCP server that gives AI assistants
direct tool-call access to documentation — an alternative to the Level 2 HTTP
fetch above. It traverses docs only; it does not use Agora backend APIs, log in,
create projects, or inspect account state. If a user asks about installing or
using the Agora Docs MCP server, see [mcp-tools.md](mcp-tools.md).

## Agora CLI

For local `agora` command-line usage, check [cli/README.md](cli/README.md) first. Treat that file as the source of truth for the currently verified CLI baseline and command surface.

If the bundled CLI references do not cover a CLI-only detail, use the canonical CLI repository instead of general Agora product docs:

- <https://github.com/AgoraIO/cli>
- `README.md` — install, first run, command model, common workflows
- `docs/commands.md` — generated command reference
- `docs/automation.md` — JSON envelopes and automation contract
- `docs/error-codes.md` — stable error codes and recovery decisions
- `docs/telemetry.md` — telemetry preferences and environment controls
- `CHANGELOG.md` and GitHub Releases — version-specific changes

Do not invent CLI commands, flags, environment variables, or JSON fields. If the installed CLI exposes a command that is not in the bundled references, prefer `agora introspect --json` or `agora --help --all`, then cross-check the CLI repository docs before answering.
