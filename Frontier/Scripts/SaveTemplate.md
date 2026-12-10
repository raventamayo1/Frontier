---
type: script
script type: ModuleScript
location: ServerScriptService.Server.Data.SaveTemplate
tags: [script, phase-1]
---
# SaveTemplate

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript
- **Location in Studio:** `ServerScriptService.Server.Data.SaveTemplate`
- **System:** [[Player Data]]

## What it does
The one description of the save shape:
- `newSave()`: account part, 1 slot, empty character list.
- `newCharacter()`: unique id, no race, **1 free reroll**, pity 0/0, level 1, empty inventory and equipment.
- `isValid(save)`: the safety check run before writing.
- `CURRENT_VERSION` (= 1) and `EQUIPMENT_SLOTS`.

**Changing the shape:** a new field only needs adding here. A rename or move needs `CURRENT_VERSION` raised plus a step in [[SaveMigrations]].

## Depends on / used by
- **Uses:** nothing
- **Used by:** [[SaveMigrations]], [[SaveStore]], [[DataService]]

## Tested
C1–C5 ([[Tests - Phase 1 Component 1]]).

## Limitations
- `EQUIPMENT_SLOTS` isn't used yet; it's there for Phase 4 ([[Bugs]] L8).

## Code
The real code lives in Studio. Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
