# Distribution audit — 2026-12-07

This records what was actually tested, rather than treating a valid manifest as
marketplace approval. Vercel and nightly recipe checks are outside scope.

## Results

| Channel | Evidence | Still required before submission/publication |
| --- | --- | --- |
| Codex / ChatGPT | Portable manifest passes Agent Plugins 1.0.0 schema; listing lengths and asset references checked. Codex 0.173.0 installed `agora@agora-audit` version 1.9.1. Every installed ZIP member matched the export; no MCP configuration was present. Test plugin and marketplace removed afterward. | Brand-approved icon, verified publisher identity, portal skill/metadata scans, and representative model-driven workflow checks. CLI install is not ChatGPT desktop UI validation. |
| Grok Build | Grok 1.0.106 validates and installs the package, and `plugin details agora` discovers version 1.9.1 and one skill directory. Test installation removed afterward. Official catalog scripts generate and validate a one-entry fixture with the skill and version. | Upstream catalog PR with vendored package, full catalog regeneration/checks in that PR, and reviewer approval. |
| Claude directory | PR #60's package, commit `6f44d531b936430d47151bef1769094cf6f898d5`, passes Claude 2.1.336 directory validation with zero directory findings. The only content warning is the expected repository-root `CLAUDE.md` warning. Bundled skill and MCP configuration are discovered. | Legal approval and policy publication, icon approval, clean final package validation, and directory review. |
| Official MCP Registry | `server.json` passes the 2025-12-11 schema and `mcp-publisher 1.8.23 validate server.json` returns valid. curl initialization succeeds over Streamable HTTP, followed by discovery of four tools. No search calls were made. | Legal approval, approved policy live, authorized namespace publisher, record/version availability check, and publication. |
| GitHub MCP Registry | Draft request and official-registry prerequisite documented in [registry-submissions.md](registry-submissions.md). | Official registry record first, then an explicitly authorized email and GitHub review. No email sent. |
| awesome-agent-skills | VoltAgent contribution format checked: org-prefixed name, canonical skill link, ten-word description, Development and Testing category. Repository contains no Agora entry; GitHub issue/PR search found no Agora matches at audit time. | Include verifiable existing usage evidence, recheck duplicates, and submit the upstream PR for maintainer review. |
| GitHub Releases | Export regression tests and actionlint 1.7.7 pass; tag/package mismatch fails before ZIP creation. Versioned local export succeeds. | First actual tag-triggered Actions run. No release or tag created during the audit. |

## Fixes resulting from the audit

- Added a generated `.grok-plugin/plugin.json`: the official catalog tooling
  does not use the portable root manifest for version discovery.
- Added the remote-only `server.json` draft without linking registry publishing
  to skills release tags. The registry metadata version is independent.
- Added official schema and listing-limit checks to validation and release CI.
- Enabled normal validation on stacked PRs, not just PRs targeting `main`.
- Added tested CLI installation and cleanup commands. Codex local marketplace
  paths need the explicit `./` prefix.
- Documented the current organization-namespace authentication limitation and
  the separate, approval-gated OIDC publication path.

## Source snapshots and limits

Release preparation on 2026-12-08 advances the coordinated package version to
`1.10.0` for the new distribution capabilities. The installation checks above
record the earlier `1.9.1` audit build. The `1.10.0` export was subsequently
rebuilt and checked for manifest/skill version agreement, schemas, checksum,
and workflow validity; the host installation tests were not repeated for the
metadata-only version change. The registry draft remains independently versioned
at `1.0.0`. Release tags now require their commit to be merged into `main`.

The catalog fixture used the unmodified Python scripts from
`xai-org/plugin-marketplace` commit `a95595e9498f958008eea4a7176aac4b03089f2a`.
This validates our entry in isolation; it does not claim all other upstream
remote plugins were fetched or the entire upstream catalog was regenerated.

The registry docs were inspected at `modelcontextprotocol/registry` commit
`5e7f5d0a28bb3fa1f774111a0be87d4234c4a4eb`; the downloaded publisher's archive
matched its published SHA-256 checksum. VoltAgent's contribution instructions
were inspected at commit `6a3d3a40155deeb34eaa7787d2f960e67171fbc3`.

The initial Python HTTP probe of the Agora endpoint returned 403. curl's
initialize and tools/list probes succeeded; the server identified itself as
`algolia-mcp` version `1.58.3`, negotiating protocol `2025-03-26`. That establishes
connectivity from this environment, not universal client/network compatibility.
Current tools require intent/session fields. Continue discovering schemas at
runtime and sanitizing context; do not copy this snapshot into permanent tool
definitions. No conclusion about retention or legal compliance follows from
these technical tests.

The release preparation consolidates the distribution, optional-MCP, privacy,
and Claude listing changes. Keep the skill/Claude/Cursor package versions
coordinated and validate the final merged package before tagging or submitting.
The dated commit references above record historical audit evidence, not
outstanding merge dependencies.

The generic logo already in the Cursor wrapper is still not an approved Agora
brand asset. An accepted image file format is not brand approval. OpenAI's
current restriction on adding MCP to an existing skills-only plugin also
remains a product decision before submission.

Authoritative process links are maintained in
[distribution.md](distribution.md) and [registry-submissions.md](registry-submissions.md).
These checks do not claim a live voice call, successful model behavior on every
eval, or approval by any marketplace.
