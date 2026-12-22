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
For Conversational AI templates, always name the branch. If `agora init --help` does not list `--ref`, use
`agora quickstart create ... --ref main` instead. See [engine version](#engine-version-v2-or-v3).

Use:

```bash
agora recipes list --type all|ai|rtc
agora recipes show <slug>
agora init <name> --recipe <slug>
```

to discover official recipes and initialize one whose API detail includes a supported `cli.env` contract. Discovery is read-only; only `init --recipe` clones or writes files.

Use:

```bash
agora quickstart create <name> --template <template> --ref main|v2 --project <project>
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
agora quickstart create my-nextjs-demo --template nextjs --ref main --project my-existing-project
agora quickstart create my-python-demo --template python --ref main --project my-existing-project
agora quickstart create my-go-demo --template go --ref main --project my-existing-project
agora init my-demo --template python --engine-version 3 --ref main --project my-existing-project
agora init my-demo --template python --engine-version 3 --ref main --new-project
agora init my-rtm-demo --template nextjs --engine-version 3 --ref main --new-project --feature rtc --feature rtm --rtm-data-center AP
agora init my-app --template nextjs --engine-version 3 --ref main --add-agent-rules cursor
agora init my-tool-agent --recipe tool-calling --project my-existing-project
```

The `init` forms with `--engine-version` and `--ref` need a CLI whose `agora init --help` lists `--engine-version` under Global Flags and `--ref` under its own flags.

Agent-safe non-interactive example:

```bash
agora quickstart create my-python-demo --template python --ref main --project <project> --json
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
agora quickstart create my-python-demo --template python --ref main --project my-project
agora quickstart env write my-python-demo --project my-project
agora quickstart env write /abs/path/to/my-python-demo --json
```

For CI or source-only work without an Agora login session, request clone-only behavior explicitly:

```bash
agora quickstart create my-nextjs-demo --template nextjs --ref main --template-only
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

The official Next.js, Python, Go and Android quickstarts keep v3 on `main` and maintained v2 on the `v2` branch.
**Do not infer the version from GitHub's default branch.** It can point at either branch and can change. Choose the version with
[the version rules](../conversational-ai/api-versions.md#which-version-to-use) and always name the branch.

**Check the branch contents for consistency.** Before scaffolding a new app, read the chosen branch's pinned SDK and
README. `v2` should pin a 2.x SDK. `main` must pin the
[published V3 release](../conversational-ai/api-versions.md#verify-before-generating-code): Python `3.0.0b1` (beta), Go
`v3.0.0`, TypeScript `^3.0.0`. Android's backend is a Python server, so its `main` pins the Python beta `3.0.0b1` too. A
commit pin on `main` is an exception that needs confirmation from the repo owner. If a branch pins the other major,
or a commit, report it instead of switching branches. This check never decides which branch to use,
and never infers or changes the version of an existing app.

**Check the installed CLI.** Run `agora init --help` and `agora quickstart create --help`, then use the first form
that is listed. `--engine-version` is a global flag, so look under **Global Flags**; `--ref` is under the command's own
flags. Always pass `--ref`, also with `--engine-version`.

With `--engine-version` on `init`:

```bash
agora init my-agent --template nextjs --engine-version 3 --ref main --project <project> --json
agora init legacy-agent --template nextjs --engine-version 2 --ref v2 --project <project> --json
```

Without it, select the branch with `quickstart create`. Older `init` commands do not accept `--ref`.

```bash
agora quickstart create my-agent --template nextjs --ref main --project <project> --json
agora quickstart create legacy-agent --template nextjs --ref v2 --project <project> --json
```

Add `--json` and an explicit `--project` for automated, project-bound setup, then follow the returned setup guidance.
To scaffold without a project or credentials, use `quickstart create` with `--template-only` instead of `--project`.
Use `init` when the CLI should also select or create the project, and only if its `init` accepts `--ref`. Ask before creating one.

After cloning, compare the pinned SDK with the version you chose and the returned `engineVersion`, if present. The CLI records the
version it selected, not what the branch contains.

**Regions without V3.** If your project's Console region doesn't offer V3, use v2. On CLIs with
`--engine-version`, new quickstarts for that region default to v2, and a recipe with a declared v2 variant is
allowed. v3, Platform templates and `agora convoai` fail with `ENGINE_VERSION_UNSUPPORTED`: switch to v2, and don't
bypass it. **The answer tells the user to follow the returned `nextSteps` and setup status, and to supply anything
an incomplete-setup warning lists before expecting the app to work.** Older CLIs don't apply the region's settings, so ask the user to update the CLI
before setting up a quickstart for that region. Do not log in to another region, use or create a global project,
clone manually, or edit a sample's area, endpoints or providers. See
[Console regions](../conversational-ai/api-versions.md#console-regions).

#### CLIs with `--engine-version`

The rest of this section applies only to CLIs whose `agora init --help` lists `--engine-version` under Global Flags. Older CLIs have
no saved default, `.agora/engine.json` or `ENGINE_VERSION_*` errors; on those, `--ref` alone selects the version.

How the CLI behaves:

- **Order** — `--engine-version`, then `AGORA_ENGINE_VERSION`, then a `--ref` of `v2` or `main` (the CLI also accepts `v3` as an alias for `main`; always write `main`), then v2 for a
  project whose Console region doesn't offer V3, then the saved default (ignored by `platform`), then v3. A flag or
  `AGORA_ENGINE_VERSION` that disagrees with the ref returns `ENGINE_VERSION_CONFLICT`.
- **First-use prompt and saved default** — Only an `init` for a global `voice-agent` or `platform` quickstart with no
  `--engine-version`, no `AGORA_ENGINE_VERSION`, no `--ref` and no saved default is eligible. An interactive
  `voice-agent` run asks for v3 (Enter accepts) or v2. `--json`, CI and other non-interactive runs, and `platform`,
  never prompt and use v3. New quickstarts for a project whose Console region doesn't offer V3 default to v2 instead.
  After the first eligible `init` succeeds, the CLI saves the version it used as the default.
  The explicit commands in this file always pass `--ref`, so they never prompt and never change the saved default.
  Read it with `agora config get --json`.
- **Scenario** — `--scenario` is separate from the version. v3 supports `voice-agent` and `platform`. Platform needs v3.
- **Limits** — Version selection applies to a recipe only when its catalog entry declares engine versions, and never
  to the `video-call` scenario. Direct `agora convoai`
  management commands, where available, are v3 only. v2 keeps its login, project, env and quickstart commands.

Change the default for future quickstarts only if the user asks. Use one of these:

```bash
agora config update --engine-version 2
agora config update --engine-version 3
agora config update --engine-version auto
```

`auto` clears the saved default. The next eligible `init` prompts again, or uses v3, and saves its result.

**Existing apps keep their version.** The CLI records it in the app's `.agora/engine.json`, not in the
Agora project, and reuses it for env writes. Updating the CLI, flags and defaults never migrates code, and neither does editing that file.
If the file is missing, `quickstart env write` still updates credentials, returns an empty `engineVersion`
and does not create the file. To find the app's version, read the start call instead of guessing from the SDK dependency alone.

| Code | What to do |
|---|---|
| `ENGINE_VERSION_INVALID` | Use `2` or `3`. `auto` is valid only for the saved default. If `.agora/engine.json` is damaged, restore its recorded values |
| `ENGINE_VERSION_CONFLICT` | The flag disagrees with the ref, scenario or recorded version. Keep the app's version, or create a separate app |
| `ENGINE_VERSION_UNSUPPORTED` | The version is unavailable for this region, scenario, recipe or command. Explain which. For a region, use v2 as described in [Console regions](../conversational-ai/api-versions.md#console-regions) |

Never retry one of these errors with another region or a manual clone. Change the version only as its row says.

### Manual clone

Clone with `git` only when the CLI is unavailable, the workflow is unsupported, or the user asks. Always name the branch:

```bash
git clone --branch main https://github.com/AgoraIO-Conversational-AI/agent-quickstart-nextjs.git my-agent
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
- For Conversational AI templates, prefer `agora init <name> --template <template> --engine-version 3 --ref main --json` when `agora init --help` lists both flags (`--engine-version` under Global Flags). Otherwise use `agora quickstart create <name> --template <template> --ref main --project <project> --json`.
- Pass exactly one of `--template` or `--recipe` in agent, CI, and `--json` init runs.
- For Conversational AI templates, select the [engine version](#engine-version-v2-or-v3) explicitly and report it. Check the branch contents and installed flags first.
- Follow the returned `engineSelection` and `nextSteps`.
- Prefer `agora quickstart env write ... --json` when seeding or re-syncing official quickstart repos.
- Do not substitute manual `git clone` while the CLI works. Follow [Manual clone](#manual-clone). `quickstart create --template-only` is the supported unauthenticated clone path.
- Use `agora project doctor --json` after binding to check control-plane readiness, but do not treat it as proof that the sample can run end to end.
- Use `agora doctor --json` when the failure looks local to the CLI install rather than to the project.
- Use `agora` in user-facing commands for an installed CLI. Use `./agora` only when running a local binary built from the CLI repository.
