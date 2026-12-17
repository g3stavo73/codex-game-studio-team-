# Codex Game Studio Team

This local plugin packages repeatable workflows for building games, Roblox experiences, websites, interactive prototypes, and Blender assets. Personal custom agents are installed under `~/.codex/agents/` so they can be used across projects; matching project-scoped profiles live in this workspace's `.codex/agents/`. The primary Codex session remains the coordinator and supplies the model and permissions inherited by its sub-agents.

## Included roles

- `game_designer`: designs gameplay and acceptance criteria without editing files.
- `builder`: creates player-facing maps, layouts, UI, pages, and prototypes.
- `programmer`: implements runtime and application logic.
- `blender_asset_maker`: creates procedural Blender assets and exports.
- `roblox_reviewer`: read-only review of Roblox correctness, security, and performance.
- `qa_analyst`: performs checks only when explicitly asked.

## Local use

The workspace contains a repo marketplace at `.agents/plugins/marketplace.json` and enables this plugin in `.codex/config.toml`. Restart or refresh the Codex desktop app, open the **Plugins** directory, select the **Time de criação no Codex** local marketplace, and install **Codex Game Studio Team**. Then start a new chat in this workspace and ask Codex to use the team for a build or review.

The custom agent profiles are available globally and in this workspace. The plugin's skills provide reusable task workflows; they do not create an independent model or bypass the parent session's permissions.
