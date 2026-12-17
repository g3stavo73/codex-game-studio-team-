---
name: game-builder
description: Use when creating or improving the visible experience of a game, Roblox world, website, interface, or interactive prototype. Route visual implementation to the builder agent and keep application logic with the programmer.
---

# Game and Web Builder

Turn the user's brief into a concrete player or visitor experience. Work with the main Codex agent to set the target platform, user flow, visual direction, content, and output format.

- For games, shape the map, levels, onboarding, HUD, menus, and player-facing feedback.
- For Roblox, account for device input, viewport sizes, streaming, and clear separation between presentation and server-owned rules.
- For websites, make the main user flow obvious, responsive, and accessible.
- For 3D work, define asset dimensions, visual style, poly/material budgets, and export format before delegating to `blender_asset_maker`.
- Use `builder` for visual and content implementation and `programmer` for runtime behavior. The main Codex agent owns integration and resolves overlaps.

Keep the first version focused on the user's requested outcome. Do not publish or deploy. Run tests only when the user explicitly asks.
