---
type: script
script type: ModuleScript
location: ReplicatedStorage.Shared.Config
tags: [script, phase-0]
---
# Config

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript
- **Location in Studio:** `ReplicatedStorage.Shared.Config`
- **System:** [[Project Structure]]

## What it does
Holds game-wide settings in one place: `GAME_NAME`, `VERSION` and `DEBUG`. It's frozen, so no script can change the values while the game runs.

## How to use it
```lua
local Config = require(ReplicatedStorage.Shared.Config)
print(Config.VERSION)
```

## Notes / gotchas
- Later phases will add numbers here, like max level and the XP curve.
- Big content lists (items, monsters) do **not** go here. They go in `Shared.Data`.

## Depends on / used by
- **Uses:** nothing
- **Used by:** [[DataService]]

## Tested
Phase 0 ([[Tests - Phase 0 Project Setup]]).

## Limitations
- None known.

## Code
The real code lives in Studio (✅ decided: code lives inside Studio). Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
