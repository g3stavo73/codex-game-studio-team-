# Codex Game Studio Team

A coordinated toolkit for designing and building games, Roblox experiences, websites, interactive prototypes, and Blender assets. Codex remains the lead: it clarifies requirements, assigns bounded work, and integrates the results from specialized agents.

## Team

| Agent | Responsibility |
| --- | --- |
| `game_designer` | Gameplay loops, progression, levels, and acceptance criteria |
| `builder` | Maps, player-facing spaces, interfaces, pages, and prototypes |
| `programmer` | Roblox Luau, application behavior, backend logic, and data |
| `blender_asset_maker` | Procedural 3D assets and export workflows |
| `roblox_reviewer` | Read-only Roblox correctness, security, and performance review |
| `qa_analyst` | Requested checks against stated acceptance criteria |

Agents work under the active Codex session and inherit its model, tools, and permissions. They do not provide separate credentials or bypass the session's access controls.

## Quick start

### Install the local plugin

From the repository root, run:

```sh
codex plugin marketplace add .
codex plugin add codex-game-studio-team@local-repo
```

Refresh Codex if needed, then start a new conversation in the project.

### Install the agent profiles

The profiles are available at `.codex/agents/` for this project and in `plugins/codex-game-studio-team/agents/` as distributable templates. To install them into another project or your user profile, see [the plugin guide](plugins/codex-game-studio-team/README.md).

## Example requests

- “Planeje um protótipo Roblox de exploração com progressão simples.”
- “Construa esta experiência usando o time e integre as mudanças no projeto.”
- “Revise este código Roblox em busca de problemas concretos de segurança e desempenho.”
- “Crie um asset Blender procedural pronto para importar no Roblox.”

## Repository layout

```text
.agents/plugins/marketplace.json   Local plugin marketplace
.codex/agents/                    Project-scoped Codex agent profiles
plugins/codex-game-studio-team/   Plugin manifest, skills, and profile templates
```

## Contributing

Keep agent responsibilities bounded, document meaningful changes, and preserve the distinction between read-only review and implementation. See [CHANGELOG.md](CHANGELOG.md) for release notes.
