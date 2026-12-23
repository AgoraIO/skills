# Agora CLI Projects

<!-- applies-from: v0.2.1 -->

Use this file when the user needs to create, select, inspect, or feature-enable Agora projects from the CLI.

Last verified against Agora CLI `0.2.1`. Minimum CLI `0.2.1`.

> Reviewed at `0.2.7` for install-path and minimum-version changes only. The command behavior below was last checked at `0.2.1`; use `agora introspect --json` for the live command tree.
>
> **Agents:** complete [CLI readiness](README.md#cli-readiness-agents) in [README.md](README.md) before any command here.

## Core Workflow

Use `agora init` for the fastest end-to-end demo setup. For a manual setup, complete the [login flow](install-auth.md#login-flow) if needed, then run the project commands.

```bash
agora project create my-agent-demo --feature rtc --feature rtm --feature convoai
agora project use my-agent-demo
agora project env
agora project feature list
agora project list --refresh-cache
```

## Project Commands

### Create

```bash
agora project create <name> [--template voice-agent] [--feature rtc|rtm|convoai]
agora project create <name> --dry-run
agora project create <name> --idempotency-key <key>
agora project create <name> --rtm-data-center EU
```

Project creation uses the active login region. Resolve it from [repository or session state](install-auth.md#login-flow) before creating the project. If a region switch is needed, append `--region <region>` to the login command selected from `agora login --help`.

CLI `0.2.1` accepted `--region` directly on `project create`, but later releases
removed that flag. Do not pass `--region` to `project create`.

For agent guidance, prefer explicit `--feature` flags because they match the later `project feature` workflow. Omitted `--feature` defaults to `rtc`, `rtm`, and `convoai`, and `convoai` implies `rtm`.

### List

```bash
agora project list [--page N] [--page-size N] [--keyword <text>]
agora project list --refresh-cache
```

Use this when the user needs to discover a project ID or exact project name.

`--refresh-cache` updates the unfiltered first-page cache the CLI uses for shell completion. That matters when the user's completion results lag behind recent project changes.

### Select Current Project

```bash
agora project use <project>
```

`<project>` can be a project ID or exact project name.

After `project use`, commands like `project show`, `project feature list`, and `project doctor` can run without repeating the project argument.

### Show One Project

```bash
agora project show [project]
agora project show --json
```

This is the quickest way to inspect the App ID, region, and other project metadata for the current project. JSON field names can change between releases, so check the installed version's output before scripting against them. The JSON response may include the App Certificate, so treat it as sensitive and keep it out of chat, logs, and committed files.

Use `project show` for human-readable inspection. Use `project show --json` for structured project metadata when needed, never as the credential setup path. Use the project env or quickstart env commands for credential setup.

If the user wants exported env vars or a dotenv workflow, route to [env.md](env.md) and use:

```bash
agora project env
agora project env --json
agora project env write
```

## Feature Commands

Valid verified feature names:

- `rtc`
- `rtm`
- `convoai`

Commands:

```bash
agora project feature list [project]
agora project feature status <feature> [project]
agora project feature enable <feature> [project]
```

Most ConvoAI onboarding preparation starts with:

```bash
agora project feature enable convoai
```

## Current-Project Context

If the user omits `[project]`, the CLI uses the locally selected project context.

In a bound quickstart repo, project resolution prefers repo-local `.agora/project.json` before global `agora project use` context. See [quickstarts.md](quickstarts.md) for the full precedence.

If no project is selected, the verified recovery is:

```bash
agora project use <project>
```

or rerun the command with a project argument.

## Things Not to Hallucinate

- Do not invent `agora project delete`.
- Do not invent `agora project feature disable`.
- Do not invent ConvoAI-specific nested groups under `agora project`.
- Do not invent `agora project doctor all`; use `agora project doctor --feature convoai`, `--feature rtc`, or `--feature rtm`.
