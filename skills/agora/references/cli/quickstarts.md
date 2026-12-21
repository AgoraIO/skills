# Agora CLI Init, Quickstarts, and Recipes

<!-- applies-from: v0.2.1 -->

Use this file when the user wants `agora init`, `agora recipes ...`, `agora quickstart ...`, or repo-local project binding for an official quickstart or recipe.

Last verified against Agora CLI `0.2.9`. Minimum CLI `0.2.1`.

> **Agents:** complete [CLI readiness](README.md#cli-readiness-agents) in [README.md](README.md) before any command here.

## Core Decision

Use:

```bash
agora init <name> --template <template>
```

when the user wants a new runnable demo with project binding and env writing handled by the CLI.

Use:

```bash
agora recipes list --type all|ai|rtc
agora recipes show <slug>
agora init <name> --recipe <slug>
```

to discover official recipes and initialize one whose API detail includes a supported `cli.env` contract. Discovery is read-only; only `init --recipe` clones or writes files.

Use:

```bash
agora quickstart create <name> --template <template> --project <project>
agora quickstart env write <path-or-repo> --project <project>
```

when the user wants to clone or re-bind an official quickstart separately from project creation.

Use low-level `agora project ...` commands when the workflow must be decomposed, resumed, or inspected step by step.

### RTC video-call scenario

For an RTC one-to-one video-call First Success, first verify that live CLI
discovery exposes the `nextjs + video-call` combination:

```bash
agora quickstart list --show-all --details --json
agora introspect --json
```

The RTC scenario is not implied by the general minimum CLI version in this
reference. If the live catalog does not return `id: nextjs-video-call`, do not
run an invented selector or fall back to a self-built RTC app. Use a released or
explicitly selected local CLI build that contains the scenario.

Initialize against an existing authorized project with:

```bash
agora init my-rtc-demo --template nextjs --scenario video-call --project <project> --json
```

Creating a new remote project requires separate authorization before using
`--new-project`. The selected scenario requires `rtc` and writes the Next.js
Quickstart env layout. Its repository must contain an `agora.quickstart.json`
manifest identifying `template: nextjs` and `scenario: video-call`.

After clone, the CLI resolves the Quickstart's declared package manager against
the current machine. Consume the successful result's `nextSteps` in order and
as returned. Do not replace them with remembered pnpm, npm, npx, framework,
port, or wrapper commands. The returned package-manager readiness and successful
setup establish local preparation only; use the RTC First Success workflow for
two-client media proof.

## Commands

```bash
agora init my-nextjs-demo --template nextjs
agora init my-python-demo --template python
agora init my-go-demo --template go
agora init my-demo --template python --project my-existing-project
agora init my-demo --template python --new-project
agora init my-rtm-demo --template nextjs --new-project --feature rtc --feature rtm --rtm-data-center AP
agora init my-app --template nextjs --add-agent-rules cursor
agora init my-tool-agent --recipe tool-calling --project my-existing-project
```

Agent-safe non-interactive example:

```bash
agora init my-python-demo --template python --new-project --json
```

`agora init` creates or binds an Agora project, clones the selected quickstart, writes its env file, persists repo-local project context, and prints next steps. Newly created projects default to `rtc`, `rtm`, and `convoai`; `convoai` also implies `rtm`.

In `--json`, `--yes`, CI, or non-TTY runs, pass exactly one of `--template` or `--recipe`. Without either source the CLI fails fast with `INIT_SOURCE_REQUIRED`; passing both returns `INIT_SOURCE_CONFLICT`. Do not run bare `agora init <name>` in agent terminals because interactive source prompts cannot be answered there.

Recipe detail comes from the versioned official API at `recipes.agora.io`. The API returns only official recipes. A recipe can be listed and shown without being CLI-initializable: when its detail omits `cli.env`, `init --recipe` stops before project creation or cloning with `RECIPE_INIT_UNSUPPORTED`. Do not guess env paths or credential keys; follow the recipe document manually or choose a supported recipe.

Recipes can target V2. Keep each one on [the version its code uses](../conversational-ai/api-versions.md#recipes), and do not pass an engine version with `--recipe`. If `AGORA_ENGINE_VERSION` is set, clear it for that command:

```bash
env -u AGORA_ENGINE_VERSION agora init my-tool-agent --recipe tool-calling --project <project> --json
```

```bash
agora quickstart list
agora quickstart list --details
agora quickstart list --show-all
agora quickstart create my-python-demo --template python --project my-project
agora quickstart env write my-python-demo --project my-project
agora quickstart env write /abs/path/to/my-python-demo --json
```

For CI or source-only work without an Agora login session, request clone-only behavior explicitly:

```bash
agora quickstart create my-nextjs-demo --template nextjs --template-only
```

This clones the official template without resolving a remote project or writing credentials. Without a resolved project or `--template-only`, non-interactive runs fail before cloning with `QUICKSTART_PROJECT_REQUIRED`. Configure and verify the template's env file separately when CI credentials are available.

`quickstart create` shells out to `git clone`. Clone subprocesses disable git credential helpers so agent and CI runs do not hang on macOS keychain prompts.

Typed clone failures:

| Code | Recovery |
|------|----------|
| `QUICKSTART_GIT_MISSING` | Install `git` and retry |
| `QUICKSTART_REF_INVALID` | Pass a valid `--ref` (no leading `-`) |
| `QUICKSTART_REPO_OVERRIDE_INVALID` | Fix or unset `AGORA_QUICKSTART_<TEMPLATE>_REPO_URL` |

### Engine version (V2 or V3)

Each official quickstart repo keeps maintained v2 on the `v2` branch. During the transition, v3 is on the `v3` branch,
and `main` becomes the v3 branch only after Agora announces that the repo is ready. Until this skill is updated with
that notice, use `v3` even if `main` looks ready. **Do not infer the version from GitHub's default branch.** It points
at `v2` during the transition so that older CLIs keep their behavior. Choose the version with
[the version rules](../conversational-ai/api-versions.md#which-version-to-use) and always name the branch.

**Check the branch contents for consistency.** Before scaffolding a new app, read the chosen branch's pinned SDK and
README. `v2` should pin a 2.x SDK. Until a repo's readiness notice, `v3` may pin an SDK commit you can trace
to the SDK's V3 work, such as a commit on `release/v3-platform` or another V3 branch. A commit you cannot trace
there is not evidence of V3 compatibility, so report it. After the notice, the repo
must pin the [published V3 release](../conversational-ai/api-versions.md#verify-before-generating-code)
(Python `3.0.0b1`, Go `v3.0.0`, TypeScript `^3.0.0`). Treat a commit pin then, and on `main` at any time, as an
exception that needs confirmation from the repo owner. If a branch pins the other major, report it instead of
switching branches.
This check never decides which branch to use, and never infers or changes the version of an existing app.

**Check the installed CLI.** Run `agora init --help` and `agora quickstart create --help`, then use the first form
that is listed. Always pass `--ref`, also with `--engine-version`.

With `--engine-version` on `init` (AgoraIO/cli#101 and later):

```bash
agora init my-agent --template nextjs --engine-version 3 --ref v3 --project <project> --json
agora init legacy-agent --template nextjs --engine-version 2 --ref v2 --project <project> --json
```

Without it, select the branch with `quickstart create`. Older `init` commands do not accept `--ref`.

```bash
agora quickstart create my-agent --template nextjs --ref v3 --project <project> --json
agora quickstart create legacy-agent --template nextjs --ref v2 --project <project> --json
```

Add `--json` and an explicit `--project` for automated, project-bound setup, then follow the returned setup guidance.
To scaffold without a project or credentials, use `quickstart create` with `--template-only` instead of `--project`.
Use `init` when the CLI should also select or create the project. Ask before creating one.

After cloning, compare the pinned SDK with the version you chose and the returned `engineVersion`. The CLI records the
version it selected, not what the branch contains.

How the CLI behaves:

- **Order** — `--engine-version`, then `AGORA_ENGINE_VERSION`, then a `--ref` of `v2`, `v3` or `main`, then the
  saved default, then v3. A flag and a ref that disagree return `ENGINE_VERSION_CONFLICT`.
- **Unsupported regions stop.** In a CN Console context, Conversational AI quickstart setup and `agora convoai` fail
  with `ENGINE_VERSION_UNSUPPORTED` for both versions. Selecting v2 does not fix regional routing. See
  [CN projects](../conversational-ai/api-versions.md#global-and-cn-projects).
- **First-use prompt and saved default** — Only an `init` for a global `voice-agent` or `platform` quickstart with no
  `--engine-version`, no `AGORA_ENGINE_VERSION`, no `--ref` and no saved default is eligible. An interactive
  `voice-agent` run asks for v3 (Enter accepts) or v2. `--json`, CI and other non-interactive runs, and `platform`,
  never prompt and use v3. After the first eligible `init` succeeds, the CLI saves the version it used as the default.
  The explicit commands in this file always pass `--ref`, so they never prompt and never change the saved default.
  Read it with `agora config get --json`.
- **Scenario** — `--scenario` is separate from the version. v3 supports `voice-agent` and `platform`. Platform needs v3.
- **Limits** — Version selection does not apply to recipes or the `video-call` scenario. Direct `agora convoai`
  management commands, where available, are v3 only. v2 keeps its login, project, env and quickstart commands.

Change the default for future quickstarts only if the user asks. Use one of these:

```bash
agora config update --engine-version 2
agora config update --engine-version 3
agora config update --engine-version auto
```

**Existing apps keep their version.** The CLI records it in the app's `.agora/engine.json`, not in the
Agora project, and reuses it for env writes. Updating the CLI, flags and defaults never migrates code, and neither does editing that file.
If the file is missing, `quickstart env write` still updates credentials, returns an empty `engineVersion`
and does not create the file. To find the app's version, read the start call instead of guessing from the SDK dependency alone.

| Code | What to do |
|---|---|
| `ENGINE_VERSION_INVALID` | Use `2` or `3`. `auto` is valid only for the saved default. If `.agora/engine.json` is damaged, restore its recorded values |
| `ENGINE_VERSION_CONFLICT` | The flag disagrees with the ref, scenario or recorded version. Keep the app's version, or create a separate app |
| `ENGINE_VERSION_UNSUPPORTED` | The version is unavailable for this region, scenario, recipe or command. Explain which. For a region, stop as described in [CN projects](../conversational-ai/api-versions.md#global-and-cn-projects) |

Never retry one of these errors with another version or region, or with a manual clone.

### Manual clone

Clone with `git` only when the CLI is unavailable, the workflow is unsupported, or the user asks. Always name the branch:

```bash
git clone --branch v3 https://github.com/AgoraIO-Conversational-AI/agent-quickstart-nextjs.git my-agent
git clone --branch v2 https://github.com/AgoraIO-Conversational-AI/agent-quickstart-nextjs.git legacy-agent
```

Never clone manually to get past a CLI error, including a regional one.

### Clone a specific branch or tag

Without `--ref`, the CLI clones the template's default branch, which does not tell you the version, so never omit it. For another branch or a pinned tag, check that `agora quickstart create --help` lists `--ref` (newer builds also accept it on `agora init`), then:

```bash
agora quickstart create my-demo --template python --ref <branch-or-tag> --project <project>
```

Find the right ref with [Find a matching sample](../conversational-ai/api-versions.md#find-a-matching-sample). Confirm the checked-out commit afterwards and follow the README at that ref.

> ⚠️ Removed in v0.2.0: `agora quickstart list --verbose`. Use `agora quickstart list --details` instead.

## Project Binding

The CLI writes repo-local non-secret project metadata to:

```text
.agora/project.json
```

Resolution order:

1. explicit `--project` or positional project argument
2. repo-local `.agora/project.json` resolved from the target repo path
3. global context set by `agora project use`

`.agora/project.json` can include durable metadata such as project ID, project name, region, template, env path, and detected `projectType`. Do not put secrets in this file.

## Env Writing

`quickstart env write` is template-aware. It writes the variable names and env file path the selected official quickstart expects:

| Template | Target | Variables |
|---|---|---|
| Generic project env | selected dotenv file | `AGORA_APP_ID`, `AGORA_APP_CERTIFICATE` |
| Next.js quickstart | `.env.local` | `NEXT_PUBLIC_AGORA_APP_ID`, `NEXT_AGORA_APP_CERTIFICATE` |
| Python quickstart | `server/.env` | `AGORA_APP_ID`, `AGORA_APP_CERTIFICATE` |
| Go quickstart | `server/.env` | `AGORA_APP_ID`, `AGORA_APP_CERTIFICATE` |
| Android quickstart server | `server/.env.local` | `AGORA_APP_ID`, `AGORA_APP_CERTIFICATE` |

**Agent rule:** for official quickstarts, always use **`agora quickstart env write`**, not `agora project env write`. The template-aware writer selects the expected path and keys, preserves example values, and normalizes unsupported legacy `APP_ID` / `APP_CERTIFICATE` aliases for Python and Go.

Existing `.env` and `.env.local` files are preserved. The CLI updates existing credential keys, appends missing credentials, and comments duplicate or stale Agora credential aliases for the selected runtime.

Use [env.md](env.md) for generic `agora project env` and `agora project env write` behavior.

## Agent Guidance

- Complete [CLI readiness](README.md#cli-readiness-agents) before `init` or env writes.
- Prefer `agora init <name> --template <template> --json` for one-shot onboarding.
- Pass exactly one of `--template` or `--recipe` in agent, CI, and `--json` init runs.
- For Conversational AI templates, select the [engine version](#engine-version-v2-or-v3) explicitly and report it. Check the branch contents and installed flags first.
- Follow the returned `engineSelection` and `nextSteps`.
- Prefer `agora quickstart env write ... --json` when seeding or re-syncing official quickstart repos.
- Do not substitute manual `git clone` while the CLI works. Follow [Manual clone](#manual-clone). `quickstart create --template-only` is the supported unauthenticated clone path.
- Use `agora project doctor --json` after binding to check control-plane readiness, but do not treat it as proof that the sample can run end to end.
- Use `agora doctor --json` when the failure looks local to the CLI install rather than to the project.
- Use `agora` in user-facing commands for an installed CLI. Use `./agora` only when running a local binary built from the CLI repository.
