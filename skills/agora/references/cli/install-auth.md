# Agora CLI Install and Auth

<!-- applies-from: v0.2.1 -->

Use this file when the user needs to install the Agora CLI, authenticate, or verify that the local install is healthy.

Last verified against Agora CLI `0.2.7`. Minimum CLI `0.2.1`.

> **Agents:** start with the read-only **CLI readiness** probe in [README.md](README.md). Installers are allowed only as readiness remediation after user approval. That section is the single source of truth for version gates, curl-first upgrade, PATH recovery, and config mismatch errors.

## Install

Ask for user approval before running installers, shell-profile updates, or package removal commands.

## Version Gate and Upgrade

Use [README.md](README.md#cli-readiness-agents) as the canonical agent readiness flow.

- Read-only probe first: `agora version` and `which -a agora` / `where.exe agora`.
- If `agora` is missing or below Minimum CLI `0.2.1`, stop normal CLI workflow and upgrade.
- Preferred remediation after approval: `curl -fsSL https://dl.agora.io/cli/install.sh | sh`.
- If `agora version` still reports an old version after install, check PATH shadowing with `which -a agora` / `where.exe agora` and follow `agora doctor`'s shell-specific PATH fix. Do not uninstall automatically; remove an old binary only after user approval, using `install.sh --uninstall` / `install.ps1 -Uninstall` for installer-managed installs.
- If the CLI errors with `Config version N is newer than this CLI supports`, an old binary is reading config written by a newer CLI. Upgrade through the readiness flow; edit config only as a last resort after backing it up.

Preferred macOS / Linux / POSIX shell installer:

```bash
curl -fsSL https://dl.agora.io/cli/install.sh | sh
```

Windows PowerShell installer (needs PowerShell 7 or newer):

```powershell
irm https://dl.agora.io/cli/install.ps1 | iex
```

### npm-managed installs

<!-- npm agoraio-cli is deliberately omitted as an install path. Latest published is
     0.1.6 (below Minimum CLI) and publishing is disabled upstream (commit aad8582).
     Upstream docs/install.md still lists npm as "Available" — do not restore it from
     there. Restore only if npm publishing resumes AND the published version clears
     the floor. -->

npm `agoraio-cli` is **not** a current install path. Never recommend it for install or upgrade.

Surface the migration below **only when detection shows an npm-managed install** — the readiness gate already runs `which -a agora`; if the resolved binary sits under `npm prefix -g`, it is npm-managed. If npm is not installed on the machine, the install cannot be npm-managed — skip this check. Otherwise this section does not apply and should not be mentioned.

macOS / Linux:

```bash
curl -fsSL https://dl.agora.io/cli/install.sh | sh -s -- --replace-npm
```

Windows PowerShell (there is no `-ReplaceNpm` flag):

```powershell
npm uninstall -g agoraio-cli
irm https://dl.agora.io/cli/install.ps1 | iex
```

Two traps to avoid:

- `install.ps1` refuses to overwrite an npm-managed install and exits `7`, printing `npm update -g agoraio-cli` as the remedy. Do **not** follow it — that resolves to `0.1.6`, below Minimum CLI.
- Do **not** pass `-Force` to bypass the exit-`7` refusal. It creates a side-by-side install and the PATH shadowing the readiness gate then has to untangle.

The shell installers add the binary directory to `PATH` and wire shell completion by default. Use `--no-path`, `--no-completion`, or `--skip-shell` only when the user explicitly wants to opt out.

The installed command is:

```bash
agora --help
agora version
agora doctor --json
```

If the user still has the deprecated preview package:

```bash
npm uninstall -g agora-cli-preview
curl -fsSL https://dl.agora.io/cli/install.sh | sh
```

For pinned versions, uninstall, custom install directories, Windows details, or source builds, use the upstream install docs in <https://github.com/AgoraIO/cli>.

> ⚠️ Removed in v0.2.0: the `--add-to-path` installer flag. Use `curl -fsSL https://dl.agora.io/cli/install.sh | sh` instead; PATH wiring is on by default.

## Login Flow

After [CLI readiness](README.md#cli-readiness-agents), run `agora login --help` **before starting OAuth**. Check the installed binary's flags, including after a PATH or binary change.

- If the flags include `--source`, add `--source skill` to logins initiated by this skill. Both skills.sh and Claude Code use this source.
- If the flag is absent, log in without it. Missing attribution support alone never requires an upgrade. Do not try the flag first or loop through upgrades.

Choose one command from the matching column. Use the same column for the alias and all retries.

| Login | `--source` listed | `--source` absent |
|---|---|---|
| Default | `agora login --source skill` | `agora login` |
| Auth alias | `agora auth login --source skill` | `agora auth login` |
| Manual browser | `agora login --source skill --no-browser` | `agora login --no-browser` |
| `cn` Console region, manual browser | `agora auth login --source skill --region cn --no-browser` | `agora auth login --region cn --no-browser` |

Explicit login starts browser OAuth and stores a local session. If the browser fails to open, append `--no-browser` to the selected command so the CLI prints a URL for the user. Keep any region flag.

Check the session with `agora whoami` or `agora auth status`. Sign out with `agora logout` or `agora auth logout`.

### Region — determine, do not ask

Resolve the region independently of source support. Login without `--region` defaults to `global` and discards the previous project context.

1. If the user says their project is in the China Console, use `--region cn`. The user's location or language is not enough.
2. If `.agora/project.json` records a non-empty `region`, append `--region <region>` to the selected command. Valid values are `global` and `cn`. Never pass `--region ""`.
3. Otherwise, preserve a prior session's `data.region` from `agora auth status --json` with the same flag.
4. If none of these provides a region, omit `--region`.

The project's Console region also limits [which ConvoAI version is available](../conversational-ai/api-versions.md#console-regions).

Never prompt the user to choose a region for login. On `PROJECT_REGION_MISMATCH`, retry the selected login command with the region from the CLI's suggested command. Preserve the source decision and any `--no-browser` flag.

For agents, use `agora auth status --json`. Unauthenticated status is still a recoverable auth state; the JSON error envelope uses exit code `3` with `AUTH_UNAUTHENTICATED`.

## Verification and Failure Modes

Run the install self-test before debugging higher-level project issues:

```bash
agora doctor
agora doctor --json
```

Observed exit codes:

- `0`: healthy install
- `1`: blocking install issues
- `2`: warnings
- `3`: auth or session issues

Common failures:

- If `agora doctor` reports PATH issues, follow the command it prints for the current shell.
- If `agora doctor` reports DNS or network failures, fix network or proxy settings before retrying the selected login command.
- In JSON, CI or non-TTY mode, `--yes` does not trigger an automatic OAuth prompt for a command that needs a session. On `AUTH_UNAUTHENTICATED`, follow the [login flow](#login-flow) explicitly. A user still needs to complete OAuth.

## OAuth Loopback Rule

The loopback login flow advertises a redirect URI shaped like:

```text
http://localhost:<port>/oauth/callback
```

Important rule:

- the `redirect_uri` sent to authorize and token exchange must match exactly
- treat `localhost` and `127.0.0.1` as different strings for OAuth validation

If the user reports a `redirect_uri mismatch` or a browser login that gets a `400` during token exchange, tell them to check for any local tooling or overrides that switch one step to `127.0.0.1` while the other still uses `localhost`.

## Config and Session Location

The CLI stores config, session, logs, and current-project context under the Agora CLI config directory.

- macOS default: `~/.agora-cli`
- Linux default: `$XDG_CONFIG_HOME/agora-cli` or `~/.config/agora-cli`
- local override for testing or isolation: `AGORA_HOME=/custom/path`

## What to Tell the User

- If they are not logged in, guide them through the [login flow](#login-flow) first.
- If they ask "am I logged in?", use `agora whoami`, `agora whoami --plain`, or `agora auth status --json`.
- If they ask which environment overrides exist, use `agora env-help --json`.
- If they want a noninteractive or isolated local setup, route to [automation.md](automation.md).

## Things Not to Overstate

- Do not promise headless service-account auth; the verified flow is browser-based OAuth.
- Do not document `--add-to-path`; it was removed in `0.2.0`.
- Do not claim the preview package is still the recommended install target.
- Use `agora` for an installed CLI. Use `./agora` only when running a local binary built from the CLI repository.
- Do not present npm `agoraio-cli` as an install or upgrade channel.
- Do not ask the user which login region they want; resolve it from state.
