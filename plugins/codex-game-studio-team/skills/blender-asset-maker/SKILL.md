---
name: blender-asset-maker
description: Use when creating procedural Blender scenes, models, materials, or exports for a game, website, or interactive project using the Blender CLI.
---

# Blender Asset Maker

Translate the requested asset into a repeatable Blender workflow. Establish target dimensions, style, polygon/material limits, and export format before generating it.

- Prefer a saved Blender Python script for procedural assets so the result can be reproduced.
- Use background mode (`blender -b`) for CLI generation when no GUI interaction is needed.
- Keep scripts and outputs in the paths assigned by the parent agent.
- For Roblox imports, consider scale, supported geometry/material constraints, and practical mesh complexity.
- Report the generated files and the command needed to reproduce them. Do not run extra tests or validations unless the user asks.
