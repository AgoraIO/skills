# Skills-only distribution

The canonical content is `skills/agora/`. Build the Codex / ChatGPT and Grok
submission package from it instead of maintaining separate copies of the skill.
The Claude plugin retains its existing bundled MCP configuration.

## Build and verify

```bash
bash scripts/validate-skills.sh
python3 -m unittest discover -s tests -p 'test_plugin_export.py'
python3 scripts/export-skills-plugin.py
```

The export is `.build/agora-skills-only.zip`, with `plugin.json`, `skills/`,
`assets/`, and `LICENSE` at its root. The script reads the shared publisher and
version fields from `.claude-plugin/plugin.json`. It includes only tracked
Markdown files under `skills/agora/` and explicitly selected package assets.
It packages working-tree content, so review the diff before building a release.
Stage new skill files before exporting them; untracked files are excluded.

The ZIP excludes `.mcp.json`, `agora/mcp.json`, hooks, repository configuration,
environment files, and review transcripts. References may still describe MCP:
the skill uses it when separately connected and uses HTTP documentation lookup
otherwise. This export does not establish an MCP connection.

CI checks the export and attaches the ZIP for review. Download the artifact,
then use the plugin ZIP inside it. Local packaging checks do not replace a clean
installation test in each host or the directory's review.

## Tagged GitHub Releases

Pushing a new stable tag (`vMAJOR.MINOR.PATCH`) runs
`.github/workflows/release.yml`. The workflow checks out the triggering commit,
validates the skill and export, and requires the tag to match the version in
`.claude-plugin/plugin.json`. It then publishes a GitHub Release with generated
release notes and two assets:

- `agora-skills-only-vMAJOR.MINOR.PATCH.zip`
- `agora-skills-only-vMAJOR.MINOR.PATCH.zip.sha256`

The build job has read-only repository access; only the publication job has
permission to create the release. Publication uses the tested build artifact.
The workflow does not overwrite an existing release or its assets.

To release, merge the reviewed changes first, including the version updates in
the skill and platform manifests. From the intended release commit, create and
push a new matching tag. For example, if releasing package version `1.9.1`:

```bash
git tag -a v1.9.1 -m "Release v1.9.1"
git push origin v1.9.1
```

Use an unused version and confirm the tagged commit passed normal PR validation.
The workflow must be present in that commit. Existing tags are not rebuilt
automatically, and prerelease tags are currently rejected. For a failed build,
fix the source and use a new version instead of moving a published tag. A failed
publication can be retried if no release was created; inspect any partially
created release before retrying rather than replacing assets automatically.

Download the release ZIP for platform submissions. GitHub Release publication
does not submit to any marketplace or change the existing Claude/Cursor install
sources. MCP registry and marketplace approval requirements still apply.

## Codex / ChatGPT

Follow the current [package guide](https://developers.openai.com/plugins/build/plugins)
and [submission guide](https://developers.openai.com/plugins/deploy/submission).
The export uses the portable Agent Plugins manifest with OpenAI listing metadata.

1. Review the exported skill content and version. This branch depends on the
   optional-MCP and privacy guidance from PRs #58 and #61; publish from the
   reviewed, merged source.
2. Replace or obtain brand approval for `agora/assets/logo.svg`. The existing
   Cursor wrapper asset is a generic mark, not a verified official Agora logo.
3. Extract the ZIP into a clean directory and test a local plugin installation
   following the package guide. Exercise routing and the existing F-12 eval
   without an Agora MCP connection. Exercise actual quickstart setup separately;
   a successful archive check does not prove a working voice call.
4. Upload the ZIP through the plugin dashboard using Agora's verified publishing
   identity. Resolve automated metadata and skill findings before submission.
5. Record the submission URL, date, version, and review result. Publication is a
   separate step after approval.

Checked against the official docs on 2026-12-07: ChatGPT and Codex share the
directory. Adding MCP to an existing skills-only plugin is not currently
supported. Choose this as a standalone skills offering; do not promise an
in-place MCP upgrade. Workflows that execute the local CLI need a suitable local
coding environment; confirm the applicable desktop distribution requirements
in the portal before submission.

## Grok Build

Use the same exported skill content. Follow the current
[plugin guide](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md)
and [official catalog instructions](https://github.com/xai-org/plugin-marketplace).

For an upstream catalog PR, extract the package into
`external_plugins/agora/` in a checkout of `xai-org/plugin-marketplace`.
Add this entry to its `.grok-plugin/marketplace.json` plugins array:

```json
{
  "name": "agora",
  "description": "Official Agora skills for voice AI, RTC, RTM, recording, tokens, and CLI onboarding.",
  "category": "development",
  "homepage": "https://github.com/AgoraIO/skills",
  "source": { "type": "local", "path": "./external_plugins/agora" }
}
```

Run `grok plugin validate external_plugins/agora`, test installation without
MCP, then run the catalog's `scripts/generate-plugin-index.py` and
`scripts/validate-catalog.py` before opening the PR. Check existing entries and
PRs first. Refresh the vendored content from a reviewed export when updating.

Do not point a remote catalog entry at this repository root for the skills-only
offering: it includes the Claude `.mcp.json`. A future dedicated distribution
repository could use a remote entry pinned to a full commit SHA instead.

## awesome-agent-skills

Suggested target: [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills).
Confirm this is the intended list and check its open PRs for duplicates. Its
[contribution rules](https://github.com/VoltAgent/awesome-agent-skills/blob/main/CONTRIBUTING.md)
require demonstrated usage and a description of ten words or fewer.

PR title: `Add skill: AgoraIO/agora`

Suggested entry for the matching development category:

```markdown
- **[AgoraIO/agora](https://github.com/AgoraIO/skills/tree/main/skills/agora)** - Build voice AI, video calls, messaging, and recording with Agora.
```

Link to the canonical skill. Include evidence of existing adoption in the PR;
do not invent usage figures or submit generated copies of the skill.

## Other channels and dependencies

- **Claude directory:** PR #60 holds the metadata, icon, disclosure, and CI
  changes. Keep submission gated on the legal approval discussed with chenzhen
  and brand approval of the icon. Do not duplicate that PR here.
- **Official MCP Registry and GitHub MCP Registry:** remain gated on legal
  approval. A `server.json` alone does not resolve that gate. Prepare publication
  only once the endpoint identity, ownership verification, and approved policy
  are ready. No registry publication or partnership email is part of this export.
- **Vercel:** update the existing
  [Agent Quickstart](https://github.com/AgoraIO-Conversational-AI/agent-quickstart-nextjs)
  in its own repository. Review its locked dependencies, server-only credential
  handling, environment setup, lifecycle cleanup, and deployment instructions.
  Verify install, checks, production build, and a deployed session before gallery
  submission. Keep the ticketing-backed customer support template separate.
- **Nightly recipe report:** implement beside the authoritative recipe catalog,
  reusing its official recipe list and each recipe's existing validation commands.
  Confirm the owning repository first. Use scheduled and manual dispatch, isolate
  recipe failures, and attach a summary plus per-recipe logs and tested SHAs.
  Distinguish install/build checks from credentialed live sessions; explicitly
  report skipped checks and unsupported recipes. Do not call a build-only report
  end-to-end validation. Live checks need cleanup, timeouts, and scoped CI secrets.

For the channel experiment, record submission and publication dates, referral
traffic, and resulting quickstart activations where existing analytics supports
them. Use channel-specific links on landing pages rather than adding tracking
or telemetry to the skill package.
