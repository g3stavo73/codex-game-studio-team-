---
name: team-orchestrator
description: Use when the user wants Codex to coordinate a team to design, build, or review a game, Roblox experience, website, interactive prototype, or 3D asset. Keep the main Codex agent as lead and delegate bounded work to the project's custom agents.
---

# Team Orchestrator

The primary Codex agent remains the lead and decision maker. It uses its current model as the team's shared reasoning engine; custom agents inherit the parent session's model, tools, and permissions.

## Workflow

1. Define the deliverable, target platform, and acceptance criteria from the user's request. Ask only for details that block implementation; otherwise state reasonable assumptions.
2. Make a short plan and assign bounded work to the relevant custom agents:
   - `game_designer` for mechanics, progression, level flow, and acceptance criteria.
   - `builder` for player-facing game spaces, UI, websites, and interactive presentation.
   - `programmer` for Roblox Luau, application logic, backend, and data.
   - `blender_asset_maker` for Blender modeling or procedural asset generation.
   - `roblox_reviewer` for a read-only Roblox code review.
   - `qa_analyst` only when the user explicitly asks to test or verify.
3. Delegate independent read-heavy work in parallel. Sequence implementation handoffs when roles touch the same files. Never have multiple agents edit the same files concurrently.
4. Keep integration, trade-offs, and final decisions with the primary Codex agent. Ask agents for concise findings, paths, and handoff notes.
5. Run tests or verification only when the user asks. Do not publish, deploy, or make external changes without the user's explicit request.

## Output

Report the result in plain language: what was built or reviewed, the files changed, any checks the user requested, and important remaining limits. Do not present an agent's suggestion as verified until the primary Codex agent has checked it.
