---
type: script
script type: ModuleScript
location: ServerScriptService.Server.Data.SaveMigrations
tags: [script, phase-1]
---
# SaveMigrations

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript
- **Location in Studio:** `ServerScriptService.Server.Data.SaveMigrations`
- **System:** [[Player Data]]

## What it does
`upgrade(save)` brings a loaded save up to date:
1. Refuses saves that are corrupt, or made by a **newer** version (`NewerVersion`).
2. Runs each upgrade step it hasn't had yet, in order. `STEPS[1]` turns version 1 into 2, and so on. There are none yet.
3. Checks the character list really holds tables, then fills in any missing fields from [[SaveTemplate]]. Existing values are never overwritten, and broken saves are never "repaired" by guessing.
4. Runs the safety check.

Returns `true, save` or `false, reason`.

## Depends on / used by
- **Uses:** [[SaveTemplate]], [[TableUtil]]
- **Used by:** [[DataService]]

## Tested
C6–C12 ([[Tests - Phase 1 Component 1]]).

## Limitations
- No real upgrade steps exist yet, so a real migration hasn't been tested.
- A crash inside `upgrade` is caught by DataService (`pcall`) and handled like an unusable save ([[Bugs]] L2, resolved 2026-12-10, place version 12).

## Code
The real code lives in Studio. Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
