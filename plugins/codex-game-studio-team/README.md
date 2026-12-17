# Codex Game Studio Team

Use this plugin to coordinate repeatable workflows for games, Roblox experiences, websites, interactive prototypes, and Blender assets. Codex stays responsible for requirements, task assignment, and integration; specialized agents handle bounded pieces of the work.

## What's included

- Five reusable skills for team orchestration, game building, game programming, Roblox review, and Blender asset creation.
- Six custom agent profile templates in `agents/`.
- A safe installer for copying profiles into a project or user-level Codex configuration.

| Profile | Focus | File access |
| --- | --- | --- |
| `game_designer` | Game loop, progression, levels, acceptance criteria | Read-only |
| `builder` | Maps, UI, pages, prototypes, player-facing content | Assigned files |
| `programmer` | Runtime behavior, Roblox Luau, application logic | Assigned files |
| `blender_asset_maker` | Procedural Blender assets and exports | Assigned files |
| `roblox_reviewer` | Roblox correctness, security, performance | Read-only |
| `qa_analyst` | Checks against user-approved criteria | Checks only when requested |

## Install the plugin from this repository

Run these commands from the repository root:

```sh
codex plugin marketplace add .
codex plugin add codex-game-studio-team@local-repo
```

Refresh Codex if the plugin does not appear immediately. The repository marketplace is declared in `.agents/plugins/marketplace.json` and enabled for this workspace in `.codex/config.toml`.

## Install the agent profiles

Plugin skills and custom agent profiles are separate Codex features. Install the profiles with the included script:

```sh
python3 plugins/codex-game-studio-team/scripts/install_agents.py --target project
```

For all projects under your user account:

```sh
python3 plugins/codex-game-studio-team/scripts/install_agents.py --target user
```

The installer copies profiles to `.codex/agents/` or `$CODEX_HOME/agents/` (falling back to `~/.codex/agents/`). Existing files are kept by default. To intentionally replace matching profiles, add `--overwrite`:

```sh
python3 plugins/codex-game-studio-team/scripts/install_agents.py --target project --overwrite
```

You can preview the destination and planned files with `--dry-run`. Use `--destination PATH` to choose a custom output directory.

## Use the team

Start a new Codex conversation in the project and describe the outcome you want. For example:

> Plan a small Roblox exploration game, build the first playable version, and review the server-side code for concrete exploit risks.

Codex should delegate only independent tasks, keep ownership of integration, and summarize the changes and any handoffs. Agents inherit the active session's model, tools, and permissions; they do not have independent credentials or permission to publish changes unless the parent session is authorized to do so.

## Repository layout

```text
agents/       Distributable custom agent profiles
scripts/      Profile installation utility
skills/       Reusable workflows invoked by Codex
plugin.json   Plugin metadata and onboarding entry point
```
