---
type: script
script type: ModuleScript
location: ServerScriptService.Server.Data.DataSettings
tags: [script, phase-1]
---
# DataSettings

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript
- **Location in Studio:** `ServerScriptService.Server.Data.DataSettings`
- **System:** [[Player Data]]

## What it does
Every adjustable save setting in one frozen table, server only:
- **Store names:** `PlayerData`, plus `PlayerData_Studio` for tests, so Studio never touches real saves.
- **Key prefix:** `User_`.
- **Timings:** autosave every 180 s, lock expiry 600 s, lock wait 30 s (checked every 5 s).
- **Retries:** up to 5 attempts, waiting 1 s, 2 s, 4 s… up to 16 s.
- **Size warning:** 1,000,000 characters.
- **The three kick messages:** `LOAD_FAILED_MESSAGE` (loading fails at join), `LOCKED_MESSAGE` (the save is still locked by another server at join, added 2026-12-10) and `LOCK_LOST_MESSAGE` (the lock is lost during play). Exact wording: [[Player Data]] → Failure scenarios.

## Depends on / used by
- **Uses:** nothing
- **Used by:** [[SaveStore]], [[DataService]]

## Tested
C13, C14, C15 ([[Tests - Phase 1 Component 1]]); messages and settings X0, X0b ([[Tests - TD11 Locked Message]]).

## Limitations
- None known.

## Code
The real code lives in Studio. Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
