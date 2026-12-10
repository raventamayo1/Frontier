---
type: test-record
phase: 1
component: Review fixes L1–L2 (between Components 4 and 5)
date: 2026-12-10
place version: 12
store: PlayerData_Studio
tags: [test, phase-1]
---
# Tests: review fixes L1–L2

Back to: [[Test Records]] · System: [[Player Data]] · Script: [[DataService]] · Bugs: [[Bugs]] L1, L2 · Decision: [[Decisions]] TD15

- **Date:** 2026-12-10
- **Change tested:**
  - **L1:** after a final (leave) save that comes back as anything other than `Ok` or `LockLost`, DataService calls `SaveStore.release` to give the lock back.
  - **L2:** `SaveMigrations.upgrade` now runs inside `pcall`. A crash goes down the existing "save can't be used here" path: lock released, `LOAD_FAILED_MESSAGE`, save untouched.
  - **Test switch:** a Studio-only test switch `simulateUpgradeCrash`.
- **Place version after:** 12
- **Data store used:** `PlayerData_Studio` only. Every test script asserted `SaveStore.getStoreName() == "PlayerData_Studio"` before doing anything. Production `PlayerData` was never touched. The test save (`User_241410071` in the Studio store) was deleted afterwards.
- **How it was run:** 9 Studio playtest sessions (2 of them closed by Studio before any test ran, see Problems found), through the Studio-only `DataTestBridge` and SaveStore's test tools. Kick messages were read from Output (`Server Kick Message: …`).

## L1: failed final save
| # | Setup | Result | Evidence |
|---|---|---|---|
| L1a | Level set to NaN (invalid), then leave | ✅ | Final save `Invalid`, then "lock release: Ok". Lock cleared, stored level still 5 (the last good save). Rejoin was Ready in **0.5 s** (no 30 s lock wait). |
| L1b | 5 forced storage failures, then leave (unsaved level 7) | ✅ | 5 attempts failed, final save `Failed`, then "lock release: Ok" (leave took 18.1 s). Lock cleared, stored level 5. Rejoin Ready in **0.4 s** with level 5. The unsaved level 7 was lost, as expected for a failed final save. |
| L1c | 10 forced failures (save and release both fail), then leave | ✅ | "final save Failed; lock release: Failed" after 33.8 s. The same lock stayed (expected: storage is "down"). No crash; the unfinished-job counter went back to 0. |
| L1d | Fake fresh "other server" lock, then leave (unsaved level 99) | ✅ | Final save `LockLost`. **No release attempted** (no release line). The other server's lock `FAKE-OTHER-SERVER` was kept, level 99 never written (stored 5), and the player wasn't kicked during the leave. |

## L2: crash during the save upgrade
| # | Setup | Result | Evidence |
|---|---|---|---|
| L2a | `simulateUpgradeCrash(true)`, then join | ✅ | Status became `Closed` in 0.4 s. Output: "save can't be used here (upgrade crashed: … Simulated upgrade crash (Studio test)); left untouched". Kicked with exactly **"We couldn't load your save. Your progress is safe. Please try rejoining."** Lock cleared, stored save **identical** (deep compare) to before, unfinished-job counter 0. |
| L2b | New session (switch off by default), join | ✅ | Ready, level 6 loaded normally. |

## Test switch can't run in a live server
Checked by reading the code (it can't be run on a live server from Studio):
1. **Only reachable through `DataTestBridge`.** That bridge is created only when `RunService:IsStudio()` is true, and a BindableFunction can't be called from a player's game.
2. **The command itself** asserts `RunService:IsStudio()`.
3. **The crash line** checks `upgradeCrashOn and RunService:IsStudio()`. The switch defaults to `false` and is never saved.
4. A Studio-wide search found the switch only in DataService (3 lines).

## Regression run: all passed
- **Component 1 (C1–C14):** all 14 passed in a fresh playtest server.
- **Settings (X0):** lock wait 30 s, retry 5 s, shutdown timeout 25 s, autosave 180 s, lock expiry 600 s.
- **Messages (X0b):** all three unchanged word for word.
- **Component 3/4 checks:**
  - R0: store is `PlayerData_Studio`.
  - R2: a second character is refused (`NoFreeSlot`).
  - R3: `saveNow` stores (level 7).
  - R4: leave does a final save `Ok` and releases the lock.
  - R5: after leaving, the player isn't ready and creating a character returns `NotReady`.
  - R6: rejoin brings the data back, and `DataStatus` is Ready.
  - R7: autosave stores (level 8, 2 s test interval).
  - R8: stopping the server keeps the unsaved level 9 through the shutdown save, and the player is ready at once next session.
  - U1: the client sees `DataStatus` Ready and `LoadingScreen` is disabled.
- **Failure scenarios:**
  - X1: load failure. Kicked after **17.7 s** with the load-failed message, save untouched (level 9), no lock left.
  - X2: locked at join. Stayed `Loading` and character creation returned `NotReady`. 6 "locked by another server" retries, then kicked after **34.2 s** with exactly **"Your save is still open on another server. Please wait a minute and try rejoining."** Save untouched, the other server's lock kept.
  - X3: lock lost mid-game. `saveNow` returned `LockLost`, "stopped saving", kicked with the exact lock-lost message. Level 99 not stored (still 9), the other server's lock kept.
  - X3b: the shutdown save wrote nothing, and the next session loaded level 9.
  - X4: a lock that expired during the 30 s wait was taken over. Ready after 23.4 s, data intact.
- **Newer-version save at join** (shares the branch L2 now uses): kicked in 2.3 s with the load-failed message ("NewerVersion; left untouched"). The stored version-2 save was untouched and the lock released. Afterwards the test save was set back to version 1.

## Completion review (2026-12-10, [[Development Rules]] steps 7–8)
| Check | Result |
|---|---|
| Follows the approved design | ✅ Only the TD15 changes, in DataService. No other script changed. |
| Integrates with existing systems | ✅ [[SpawnService]] only acts on `onDataReady` / `isReady`, so a player whose upgrade crashed is never spawned. `waitForData` returns false for `Closed`. Only DataService calls `SaveStore.release`. |
| Security | ✅ Server-only code; the test switch is guarded three ways (above). |
| Edge cases | ✅ Covered by L1a–d and L2a–b. Extra test E1 below. |
| Complexity / duplication | ✅ Reuses the existing release and "unusable save" paths; no new modules. |
| All required tests passed | ✅ |
| Future systems | ✅ L2 makes the first real migration step safe to add. Nothing else depends on the change. |

**Extra test E1: server shutdown while the final save is failing** (10 forced failures, then stop the playtest).
- **Result:** Studio ended the server after about 2 failed attempts. It doesn't give the full 25 s shutdown window that a live server gets, so the release was never reached.
- **Meaning:** as expected, the lock stays and expires on its own after 10 minutes, the same as before the fix. This path can't be tested fully in Studio ([[Bugs]] L11).
- **Cleanup:** ✅ done 2026-12-10. Studio's connection got stuck on "start play", so the user started the playtest by hand. The leftover lock was aged and taken over (the save loaded with level 4, confirming the earlier `saveNow`). The save was then released and deleted from `PlayerData_Studio`; a check confirmed no save and no lock remain.

## Not tested / still needed
- Running on a real live server (the Studio-only guard was confirmed by reading the code, as above).
- A real migration crash (none exist yet; it was simulated).
- Two real servers at once ([[Bugs]] L5).
- Corrupt-save handling at join was covered at module level (C10, C11), not by a join test this time.

## Problems found
- **None in the change.**
- **Test-tool note 1:** in Studio's **Edit** mode, `require()` from the command bar keeps an old cached copy of a module. C11 "crashed" there because it ran the pre-fix SaveMigrations. The same check in a fresh playtest server passed. Run module tests in a playtest, not in Edit mode.
- **Test-tool note 2:** kicking the only player ends the Studio playtest, so each kick test needs its own session. Twice, a new playtest closed by itself right after starting (it did a normal shutdown save, `Ok`). The test was simply re-run.
