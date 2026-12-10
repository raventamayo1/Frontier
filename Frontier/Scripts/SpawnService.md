---
type: script
script type: ModuleScript
location: ServerScriptService.Server.Services.SpawnService
tags: [script, phase-1]
---
# SpawnService

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript (a Service)
- **Location in Studio:** `ServerScriptService.Server.Services.SpawnService`
- **System:** [[Player Data]]

## What it does
The **gate**: a player's avatar only appears once [[DataService]] says their save is ready, so nobody can play before their data has loaded.
- `Players.CharacterAutoLoads = false` turns off Roblox's instant spawning. It's set in Studio's Players properties **and** in `Init`.
- When data is ready, it spawns the avatar. After a death it respawns them (after `Players.RespawnTime`), but only if their data is still ready.

## Notes
- **Phase 2:** the main menu and character creation will replace "spawn straight away".

## Depends on / used by
- **Uses:** [[DataService]]
- **Used by:** Started by [[Server Main]] through [[Loader]]

## Tested
D1c, D1d, D14d, D15 ([[Tests - Phase 1 Component 3]]).

## Limitations
- Spawns straight away for now; the Phase 2 main menu replaces this.

## Code
The real code lives in Studio. The header comment matches this note.

## Bugs
*Log them in [[Bugs]].*
