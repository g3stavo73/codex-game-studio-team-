# Codex Game Studio Team

A Codex-led plugin and team of specialized agents for designing and building Roblox experiences, games, websites, interactive prototypes, and Blender assets.

The main Codex agent coordinates requirements, work assignments, and integration. The agents use the active Codex model and inherit the parent session's tools and permissions.

## Team

- `game_designer`: plans gameplay, progression, levels, and acceptance criteria.
- `builder`: creates maps, layouts, UI, pages, and interactive presentation.
- `programmer`: implements Roblox Luau and application logic.
- `blender_asset_maker`: creates procedural 3D assets and exports.
- `roblox_reviewer`: read-only review for Roblox correctness, security, and performance.
- `qa_analyst`: runs checks only when explicitly requested.

## Install the local plugin

From this repository, run:

```sh
codex plugin marketplace add .
codex plugin add codex-game-studio-team@local-repo
```

The project-scoped agent profiles are in `.codex/agents/`. See `plugins/codex-game-studio-team/README.md` for plugin details.
