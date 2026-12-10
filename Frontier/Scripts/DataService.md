---
type: script
script type: ModuleScript
location: ServerScriptService.Server.Services.DataService
tags: [script, phase-1]
---
# DataService

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript (a Service, started by [[Loader]])
- **Location in Studio:** `ServerScriptService.Server.Services.DataService`
- **System:** [[Player Data]]

## What it does
Manages every player's save while they're in the game. It is the **only** script in the game that uses [[SaveStore]]. Every other system gets player data from here. *(D12 exception, [[Decisions]] TD16: Studio-only test and debug tools in ServerStorage may also use SaveStore, for checks.)*

- **Join:** load via SaveStore, upgrade via [[SaveMigrations]], then mark the player **Ready**.
  - Load failed, still locked, corrupt, or made by a newer version: the player is **kept out** with the agreed message, and nothing is ever saved for them. A save still locked at join uses its own message instead (`LOCKED_MESSAGE`, [[Decisions]] TD11, since place version 11).
- **Playing:** the save stays in memory. **Autosave every 180 s**, with the first save at a random point in the interval so saves are staggered. Each autosave also renews the lock, and it's skipped if a save is already running.
- **Leave:** final save that also releases the lock. If they leave *while loading*, the lock is released with nothing changed. If the final save fails or is refused (anything but `Ok` or `LockLost`), the lock is still released, so they can rejoin straight away with their last good save ([[Bugs]] L1 fix, since place version 12).
- **Upgrade crash:** `SaveMigrations.upgrade` runs inside `pcall`. A crash is handled like any unusable save: lock released, load-failed message, save untouched ([[Bugs]] L2 fix, since place version 12).
- **Shutdown (`BindToClose`):** saves everyone, then waits up to 25 s for every load and save to finish.
- **Lock lost mid-game:** stops saving at once and closes the session with `LOCK_LOST_MESSAGE`.
- **Save failed:** keeps the last good save and the player keeps playing. The next save catches up.

**Player status:** `Loading` → `Ready` → `Leaving` → gone. `Closed` means this server never saves that player again.

## How other systems use it
| Function | Returns |
|---|---|
| `isReady(player)` | true once loaded |
| `waitForData(player)` | waits; true when ready, false if it never will be |
| `onDataReady(callback)` | runs `callback(player)` when ready |
| `getSave(player)` | the whole save (nil if not ready). Changes are autosaved. |
| `getActiveCharacter(player)` | the character being played (nil if none or not ready) |
| `createCharacter(player)` | new character + saves now, or nil + `"NotReady"` / `"NoFreeSlot"` |
| `saveNow(player)` | save immediately (for rare rolls, purchases) |

## Studio-only test bridge
Test scripts run in their own sandbox and can't see the live DataService. So **in Studio only**, `Init` creates a `DataTestBridge` BindableFunction in ServerStorage. It's never created in the real game. Commands: `join` · `leave` · `setAutosaveInterval` · `simulateFailures` · `getStatus` · `getFirstAutosaveDelay` · `isReady` · `getSave` · `getActiveCharacter` · `createCharacter` · `saveNow` · `setLevel` · `activeJobs` · `simulateUpgradeCrash` (since place version 12; makes the next upgrade crash on purpose. Guarded three ways: only reachable through the Studio-only bridge, the command asserts Studio, and the crash line checks Studio again).
- **Since place version 16 (Component 5, [[Decisions]] TD16):** `captureKicks(on)` / `getCapturedKicks()` record kick messages instead of kicking, so one playtest can run every failure test · `setLockWaitTime(seconds)` gives a shorter wait for a locked save at join (nil = normal 30 s) · `getTestSwitches()`. The two switches are guarded the same three ways and start off (test X5). Used by the saved [[Test Suite]].


## Depends on / used by
- **Uses:** [[SaveStore]], [[SaveMigrations]], [[SaveTemplate]], [[DataSettings]], [[Config]]
- **Used by:** [[SpawnService]]; later every system that needs player data. Started by [[Server Main]] through [[Loader]].

## Tested
33/33 checks D1–D15 over 5 playtest sessions, 2026-12-10 ([[Tests - Phase 1 Component 3]]) and U1–U5, R0–R8 ([[Tests - Phase 1 Component 4]]), and the three failure scenarios ([[Tests - TD11 Locked Message]]). L1/L2 fixes: L1a–L1d, L2a–L2b plus a full regression ([[Tests - L1 L2 Review Fixes]]). Component 5: 21 saved integration tests, the manual checklist and the two-server L5c test ([[Tests - Phase 1 Component 5]]).

## Limitations
- ~~[[Bugs]] L8 (unused `activeJobs` command)~~: now used by the test suite (2026-12-11). *(L1 and L2 resolved 2026-12-10, place version 12.)*
- If storage is down during a failed final save, the lock release fails too and the lock expires after 10 minutes as before.

## Code
The real code lives in Studio. Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
