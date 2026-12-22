# Agora CLI Automation and Machine-Readable Use

<!-- applies-from: v0.2.1 -->

Use this file when the user needs script-safe CLI usage, machine-readable output, environment overrides, or agent-oriented command discovery.

Last verified against Agora CLI `0.2.9`. Minimum CLI `0.2.1`.

> **Agents:** start with [CLI readiness](README.md#cli-readiness-agents) in [README.md](README.md) before any mutating command.

## Rule for Agents

If an agent or script needs to consume CLI output, prefer an explicitly machine-readable form:

```bash
agora ... --json
```

For command discovery, prefer:

```bash
agora introspect --json
```

Each `commands[]` record includes `headlessSafe` and `interactivity`. Prefer commands where `headlessSafe` is true; skip flows marked `interactive-browser` or similar in agent terminals.

For environment-variable discovery, prefer:

```bash
agora env-help --json
```

For curated workflow discovery, prefer:

```bash
agora skills list --json
```

For official recipe discovery, prefer:

```bash
agora recipes list --type all --json
agora recipes show <slug> --json
```

For project environment values, prefer:

```bash
agora project env --json
```

Do not tell agents to parse pretty output unless the user explicitly wants human-readable terminal text.

## Output Modes

Verified in `0.2.9`:

- default output mode: `pretty`
- one-shot override: `--json`
- persistent default: `agora config update --output json`
- stable JSON envelopes for most action commands include `ok`, `command`, `data`, and `meta`
- global `--quiet` suppresses success output; rely on exit code
- global `--debug` echoes structured logs to stderr without changing JSON envelopes
- global `--yes` / `-y` accepts defaults for confirmation prompts without starting new interactive OAuth flows in JSON, CI, or non-TTY contexts
- in non-interactive runs, `agora init` requires exactly one of `--template` or `--recipe`; omission returns `INIT_SOURCE_REQUIRED` and passing both returns `INIT_SOURCE_CONFLICT`
- non-interactive `quickstart create` requires a resolved project or explicit `--template-only`; otherwise it returns `QUICKSTART_PROJECT_REQUIRED` before cloning

> ⚠️ Deprecated in v0.2.0: `--verbose` and `AGORA_VERBOSE`. Use `--debug` and `AGORA_DEBUG` instead.

`agora project env` is special:

- it prints the selected export format directly
- `--json` or `--format envelope` returns the unified JSON envelope
- `--format shell` returns shell export lines for direct `source <(...)>`

Useful commands:

```bash
agora config path
agora config get
agora config update --output json
agora config update --debug=true
agora introspect --json
agora --help --all --json
agora env-help --json
agora skills list --json
agora recipes list --type ai --json
agora recipes show tool-calling --json
agora mcp serve
agora project env --json
agora auth status --json
source <(agora project env --format shell)
```

## Init JSON Fields

Successful `agora init --json` responses include `sourceType` (`quickstart` or `recipe`), `sourceId`, and `projectSelectionReason` (`explicit_project`, `new_project`, `most_recent`, etc.) for deterministic agent branching. Recipe-backed results additionally include `recipe`, `recipeUrl`, `recipeRawUrl`, `primaryPrompt`, and `cloneUrl`.

CLIs with an [engine version selector](quickstarts.md#engine-version-v2-or-v3) also return `engineVersion`, `ref` and `engineSelection` for Conversational AI quickstarts. Report the version to the user. `engineSelection.v2Command` creates a separate v2 app; add `--ref v2` and `--project <project>` before running it. `engineSelection.defaultCommand` changes the saved default to V2, so do not run it unless the user asks. Check both `status` and `envStatus`. If either is not ready, such as `setup-required`, `credentials-required` or `region-unsupported`, the app is not ready yet. Follow `nextSteps` and tell the user what is missing.

## Progress and MCP

Parse stdout line by line. Long-running commands emit NDJSON `progress` events on stdout before the terminal envelope, which is always last. On newer builds, an `engine:selected` event comes before cloning, so the chosen version is known even if a later step fails. Stages include `clone:start`, `clone:complete`, and `clone:override` when `AGORA_QUICKSTART_<TEMPLATE>_REPO_URL` overrides the clone URL. Recipe initialization resolves official API metadata before project creation, then emits the same clone stages.

MCP clients may pass `_meta.progressToken` to receive `notifications/progress` for long-running tools. When a tool's schema lists `engineVersion`, pass `"2"` or `"3"` as a string. MCP calls never prompt.

## Persisted Defaults

Use `agora config --help` and `agora introspect --json` for the current keys. Since `0.2.8`, API and OAuth endpoints are no longer stored in the config. They come from the login region or environment overrides.

## Local Isolation

For local testing, isolated automation, or CI-style runs, use:

```bash
AGORA_HOME=/custom/path
```

Use an isolated `AGORA_HOME` for CI, test runs, and multi-agent worktrees so one agent does not mutate another agent's selected project or auth/session files.

Other verified environment overrides are discoverable through `agora env-help --json`, including `AGORA_ENGINE_VERSION` on newer builds, `AGORA_NO_INPUT`, `AGORA_DEBUG`, `AGORA_PROJECT_CACHE_TTL_SECONDS`, `AGORA_DISABLE_CACHE`, `AGORA_QUICKSTART_<TEMPLATE>_REPO_URL`, and the `agora open` URL overrides.

## Suggested Agent Pattern

After [CLI readiness](README.md#cli-readiness-agents) passes:

```bash
agora doctor --json
agora auth status --json
```

On `AUTH_UNAUTHENTICATED`, follow the [login flow](install-auth.md#login-flow). Check `agora login --help` before choosing the flags. Once authenticated, continue with the project commands.

```bash
agora project use <project>
agora project env --json
agora project doctor --json
```

Full demo setup (name the branch; see [engine version](quickstarts.md#engine-version-v2-or-v3)):

```bash
agora quickstart create my-python-demo --template python --ref main --project <project> --json
```

Official recipe setup:

```bash
agora recipes list --type ai --json
agora recipes show tool-calling --json
agora init my-tool-agent --recipe tool-calling --project <project-id-or-name> --json
```

The recipes API returns only official entries. If a listed recipe lacks `cli.env`, initialization returns `RECIPE_INIT_UNSUPPORTED`; do not infer an env layout.

Official quickstart repo (template-aware env keys):

```bash
agora quickstart env write
```

Generic project dotenv only when the repo is not an official quickstart:

```bash
agora project env write
```

Upgrade guidance:

```bash
agora upgrade --check --json
```

In CI, installer-managed `agora upgrade` is blocked by default (`ciBlocked: true` in JSON). Use `--check` only unless `AGORA_ALLOW_UPGRADE_IN_CI=1` is intentionally set.

`agora open --target docs` defaults to URL-only output in CI/non-TTY unless `--browser` is passed.

## Auth and Error Handling

Unauthenticated `agora auth status --json` is recoverable. It exits `3` with `AUTH_UNAUTHENTICATED`.

`agora doctor --json` exit codes:

- `0`: healthy install
- `1`: blocking install issues
- `2`: warnings
- `3`: auth or session issues

Branch on documented `error.code` values first. Level 2 catalog: `https://agoraio.github.io/cli/md/error-codes.md`

## Telemetry

```bash
agora telemetry status
agora telemetry disable
agora telemetry enable
DO_NOT_TRACK=1 agora <command>
```

Official builds since `0.2.11` can send usage telemetry by default, depending on region. Tell the user before relying on the default in a restricted environment, and check `agora telemetry status`. See the CLI's `docs/telemetry.md` for what is collected.

## Things Not to Promise

- Do not claim pretty output is a stable API.
- Do not recommend `agora project show --json` as the primary env-export workflow when `agora project env` is available.
- Do not use `project env write` for official quickstart credential seeding when `quickstart env write` is required.
- Do not use `./agora` in user-facing examples unless running a locally built CLI repo binary.
