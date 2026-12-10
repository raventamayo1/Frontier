---
type: script
script type: ModuleScript + Script
location: ServerStorage.UnitTest · ServerStorage.DevTools · ServerScriptService.UnitTestRunner
tags: [script, test, phase-1]
---
# 🧪 Test Suite (saved Studio tests + debug tools)

Back to: [[Test Records]] · [[Scripts Index|Scripts]] · System: [[Player Data]] · Built in Phase 1 Component 5 ([[Decisions]] TD16; Completion Review fixes TD17; tested: [[Tests - Phase 1 Component 5]])

The saved tests and Studio debug tools. **Studio only**: none of it runs by itself, and everything refuses to run unless it's in Studio, the game is running, and the save store is `PlayerData_Studio`.

## What's where
| Item | Type | Location | Job |
|---|---|---|---|
| `RunUnitTest` | ModuleScript | ServerStorage.UnitTest | The runner: prints `[PASS]` / `[FAIL]` per test and a summary listing every failure. Each test file's cleanup runs even if a test fails partway. |
| `Cases/` | 5 ModuleScripts | ServerStorage.UnitTest | **Unit tests** (24): one module at a time, no DataStores, seconds to run. |
| `Integration/` | 3 ModuleScripts | ServerStorage.UnitTest | **Integration tests**: `DataService_Integration` (21, the Studio test player, with save protection), `SaveSnapshot_Integration` (7, SNAP1–SNAP7, fake IDs −1008/−1098) and `SaveStore_Integration` (7, fake IDs −1002…−1007). A few minutes. |
| `Helpers/SaveSnapshot` | ModuleScript | ServerStorage.UnitTest | Backs up and restores the Studio save for the DataService tests (F1). Not a test file: the runner only scans `Cases/` and `Integration/`. |
| `UnitTestRunner` | Script, **disabled** | ServerScriptService | Manual switch: enable it, press Play, read Output, disable it again. |
| `PlayerDataDebug` | ModuleScript | ServerStorage.DevTools | Command-bar helpers for your Studio save: `show`, `setLevel`, `saveNow`, `simulateFailures`, `wipe`. *"Fake a lock" is deliberately not a command (F2): the tests use `SaveStore.fakeOtherServerLock` directly.* |

**Reserved fake IDs** (no real player can have a negative ID): −1001 validation tests · −1002…−1007 SaveStore tests · −1008/−1098 SNAP tests · −1099 the backup slot for your real Studio save.

## How to run
Press **Play**, then in the **server** command bar (or ask Claude):
```lua
require(game.ServerStorage.UnitTest.RunUnitTest)("unit")          -- quick tests only
require(game.ServerStorage.UnitTest.RunUnitTest)("all")           -- everything (a few minutes)
require(game.ServerStorage.UnitTest.RunUnitTest)("all", "L1")     -- only tests whose name contains "L1"
```
The run passes only if the last line is `[SUMMARY] ALL PASSED`.
- **A filter only picks tests, not files.** Every file still runs its own setup and cleanup. E.g. `SaveStore_Integration` always clears its fake IDs −1002…−1007. `DataService_Integration` is the exception: if no test of it matches, it does nothing at all.
- **When Claude runs it:** the whole run must happen in **one call that waits until it finishes**. A run started in the background was cut off by the Studio connection after a few seconds (2026-12-11; recovered safely, see the test record §4).
- **SNAP tests without a player:** use Studio **Run mode** (F8, server only), so DataService never opens your save. Edit mode can't write to DataStores.

## Your Studio save is protected (F1)
The DataService tests need your real Studio save slot. Since the Completion Review (approved 2026-12-11, [[Decisions]] TD17) they **back it up and put it back**:
1. **Recovery first:** if backup slot −1099 holds anything, an earlier run didn't finish. It's restored and checked, and **no tests run** that time; run again.
2. **Before any test:** your session leaves normally; the save must have **no lock** (else: refused, nothing changed); it's copied to −1099 and read back to check. **An existing backup is never overwritten.** Only then is the save cleared for the tests.
3. **Afterwards (even if tests fail):** the exact original is written back, read back and compared field by field, with no lock. **Only then is the backup deleted.** If anything fails, the backup is kept and the run reports `[CLEANUP FAILED] restore NOT verified`; the next run recovers it.
4. **Locks:** a lock this code didn't place is never released or forced. A lock younger than 10 minutes stops the restore ("run again in about N minutes"); after that it counts as expired (the approved rule) and is taken over.
- `lastPlayed` changes once per run: your normal session's leave (step 2) updates it just before the backup.
- ⚠️ After an interrupted run, don't use your Studio save until a run has recovered it: Play would load the test-changed save, and the recovery replaces anything changed since.

## Safety
1. SaveStore only ever opens `PlayerData_Studio` in Studio, and stops itself if that would ever fail.
2. The runner and PlayerDataDebug check: Studio, game running, and store name exactly `PlayerData_Studio`. Any failure stops them before anything runs. `PlayerDataDebug.wipe` checks again right before deleting.
3. SaveStore and SNAP tests use negative fake user IDs only.
4. The DataService tests use only the Studio test player's own save, protected as above.
5. Everything lives in ServerStorage (never sent to players, never runs by itself). The runner script is disabled.
6. **Edit mode is refused:** Edit-mode `require` can return stale module copies, and DataStores can't be written in Edit mode.

## DataService test hooks (Studio-only, since place version 16)
Used through the `DataTestBridge` (see [[DataService]]). Each is guarded three ways (only reachable through the Studio-only bridge, the command asserts Studio, the hook checks Studio again):
- `captureKicks(on)` / `getCapturedKicks()`: record kick messages instead of kicking, so one playtest can run every failure test (kicking the only player ends a Studio playtest).
- `setLockWaitTime(seconds)`: a shorter wait for a locked save at join (nil = the normal 30 s).
- `getTestSwitches()`: shows the test switches; all start off (test X5).

## Adding tests later
Each later phase adds `<Module>_Test` files to `Cases/` (or `Integration/` if it needs storage). The runner finds them automatically. Expected values come from the approved notes, not from what the code currently does. If the code disagrees, report it as a suspected bug rather than changing the test.

## Limitations
- Tests that need a server restart, the client, a respawn or a shutdown are a **manual checklist** ([[Tests - Phase 1 Component 5]] §2): R8, D13, D15, E1, U1–U4, C15/S15.
- Two-server locking can't be tested in Studio (one window per place per account). It was tested on live servers of a separate test experience (L5c).
- Studio-only tool gaps, deferred by the user (F7): `PlayerDataDebug.wipe` waits with no time limit and uses the first player; a test that times out keeps running in the background.
