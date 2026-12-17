# Codex Game Studio Team

The main Codex agent is the lead: it owns requirements, architecture, task assignment, integration, and the final response. Use the project's custom agents for bounded work when delegation helps:

- `game_designer`: game loop, progression, levels, and acceptance criteria; read-only.
- `builder`: player-facing spaces, maps, UI, pages, and prototypes.
- `programmer`: runtime behavior, Roblox Luau, frontend/backend logic, and data.
- `blender_asset_maker`: procedural 3D assets and export workflows.
- `roblox_reviewer`: read-only Roblox correctness, security, and performance review.
- `qa_analyst`: checks only when the user explicitly asks for testing or verification.

For multi-part tasks, plan first, delegate only independent pieces, and avoid assigning overlapping files to multiple agents. Have the main Codex agent integrate decisions and implementation. Use the Roblox reviewer after Roblox code changes when a review is useful. Keep the user's requested scope and existing permissions; agents inherit the parent session's access and constraints.
