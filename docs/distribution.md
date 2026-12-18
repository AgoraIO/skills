# Skills-only distribution

The canonical content is `skills/agora/`. Build the Codex / ChatGPT and Grok
submission package from it instead of maintaining separate copies of the skill.
The Claude plugin retains its existing bundled MCP configuration.

## Build and verify

```bash
bash scripts/validate-skills.sh
python3 -m unittest discover -s tests -p 'test_plugin_export.py'
python3 -m pip install jsonschema==4.26.0
python3 scripts/validate-distribution.py
python3 scripts/export-skills-plugin.py
```

The export is `.build/agora-skills-only.zip`, with `plugin.json`, `skills/`,
`assets/`, `LICENSE`, and `.grok-plugin/plugin.json` at its root. The Grok
manifest is generated from the same metadata; it is not a second maintained
copy. The script reads the shared publisher and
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

The distribution validator fetches the versioned official plugin and registry
schemas. For offline checks, pass `--schema-dir DIRECTORY` containing those
schemas as `plugin.schema.json` and `server.schema.json`. It also checks listing
text limits, asset references, and the absence of bundled server configuration.
See [audit evidence](distribution-audit.md) for tested versions and limitations.

## Tagged GitHub Releases

Pushing a new stable tag (`vMAJOR.MINOR.PATCH`) runs
`.github/workflows/release.yml`. The workflow checks out the triggering commit,
requires it to be an ancestor of `origin/main`, validates the skill and export,
and requires the tag to match the version in
`.claude-plugin/plugin.json`. It then publishes a GitHub Release with generated
release notes and two assets:

- `agora-skills-only-vMAJOR.MINOR.PATCH.zip`
- `agora-skills-only-vMAJOR.MINOR.PATCH.zip.sha256`

The build job has read-only repository access; only the publication job has
permission to create the release. Publication uses the tested build artifact.
The workflow does not overwrite an existing release or its assets.

To release, merge the reviewed changes first, including the version updates in
the skill and platform manifests. From the intended release commit, create and
push a new matching tag, replacing `MAJOR.MINOR.PATCH` with the version in the manifests:

```bash
git switch main
git pull --ff-only origin main
git tag -a vMAJOR.MINOR.PATCH -m "Release vMAJOR.MINOR.PATCH"
git push origin vMAJOR.MINOR.PATCH
```

Use an unused version and confirm the tagged commit passed normal PR validation.
The root changelog remains under Unreleased until publication; merging the PR
alone does not mean the version was released. Keep the skill and both maintained plugin manifests at the same release
version; CI checks their agreement.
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

1. Review the exported skill content, version, optional-MCP behavior, and
   privacy guidance. Publish from the reviewed, merged source.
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

## Local installation smoke tests

These commands test package discovery and installation, not a live Agora call.
Use a fresh directory and an unused marketplace name. The following setup shares
one extracted package between the two clients:

```bash
mkdir -p .build/plugin-test/.agents/plugins
python3 -m zipfile -e .build/agora-skills-only.zip .build/plugin-test/plugins/agora
cat > .build/plugin-test/.agents/plugins/marketplace.json <<'JSON'
{
  "name": "agora-local-testing",
  "interface": { "displayName": "Agora local testing" },
  "plugins": [{
    "name": "agora",
    "source": { "source": "local", "path": "./plugins/agora" },
    "policy": { "installation": "AVAILABLE", "authentication": "ON_INSTALL" },
    "category": "Developer Tools"
  }]
}
JSON
codex plugin marketplace add ./.build/plugin-test --json
codex plugin add agora@agora-local-testing --json
codex plugin list --marketplace agora-local-testing --json
```

Check the reported installed path for `skills/agora/SKILL.md`, its references,
and the matching manifest version. Neither `.mcp.json` nor `mcp.json` should
exist in the package. Remove the test installation when finished:

```bash
codex plugin remove agora@agora-local-testing --json
codex plugin marketplace remove agora-local-testing --json
```

For Grok, first check `grok plugin list` to avoid replacing an existing Agora
installation. After inspecting the extracted package, run:

```bash
grok plugin validate .build/plugin-test/plugins/agora
grok plugin install ./.build/plugin-test/plugins/agora --trust
grok plugin details agora
grok plugin uninstall agora --confirm
```

CLI commands above were tested with Codex 0.173.0 and Grok 1.0.106. Consult their
current `plugin --help` if using a different version. For host behavior checks,
use the existing [eval cases](../tests/eval-cases.md), especially F-12 for HTTP
fallback without MCP and F-11 for sanitizing MCP context. Installation alone
does not prove those model-driven behaviors.

## awesome-agent-skills

Prepared target: [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills).
Check its open PRs for duplicates before submission. Its
[contribution rules](https://github.com/VoltAgent/awesome-agent-skills/blob/main/CONTRIBUTING.md)
require demonstrated usage and a description of ten words or fewer.

PR title: `Add skill: AgoraIO/agora`

Entry for the end of the **Development and Testing** community category:

```markdown
- **[AgoraIO/agora](https://github.com/AgoraIO/skills/tree/main/skills/agora)** - Build voice AI, video calls, messaging, and recording with Agora.
```

Link to the canonical skill. Include evidence of existing adoption in the PR;
do not invent usage figures or submit generated copies of the skill.

## Other channels and dependencies

- **Claude directory:** The repository includes listing metadata, an icon,
  privacy disclosure, and directory validation. Submission remains gated on
  pending legal approval, publication of the approved privacy policy, and
  brand approval of the icon. Validate the final package before submitting.
- **Official MCP Registry and GitHub MCP Registry:** the draft [server.json](../server.json)
  and [submission runbook](registry-submissions.md) are prepared. Publication
  remains gated on legal approval. No registry publication or partnership email
  is triggered by building or releasing the skills ZIP.

Vercel quickstart changes and nightly recipe testing are outside this work's scope.

For the channel experiment, record submission and publication dates, referral
traffic, and resulting quickstart activations where existing analytics supports
them. Use channel-specific links on landing pages rather than adding tracking
or telemetry to the skill package.
