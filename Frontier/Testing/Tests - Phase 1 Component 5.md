---
type: test-record
phase: 1
component: 5 · Debug tools + saved Player Data test suite
date: 2026-12-11
place version: 16
store: PlayerData_Studio
tags: [test, phase-1]
---
# Tests: Phase 1 Component 5 (debug tools, saved test suite, two-server L5)

Back to: [[Test Records]] · System: [[Player Data]] · How to run the suite: [[Test Suite]]

- **Date:** 2026-12-11
- **Place version after:** 16 (FRONTIER, place 118778212853006). ✏️ *Completion Review fixes (section 4) changed test code and three comments only; they are in place version 17 (the user approved saving; Team Create had already saved them, checked in Studio on 2026-12-11). No game behaviour changed.*
- **Data store used:** `PlayerData_Studio` only (never production `PlayerData`). The two-server tests ran in a separate private experience, **Frontier L5 Test** (place 129105025370920, universe 10783826229), whose storage is completely separate from FRONTIER's.
- **How it was run:** the saved suite in Play mode (server command bar via Claude); the manual checklist step by step with the user's approval for each step; L5b/L5c on live Roblox servers of the test experience.

## 1. Saved test suite ([[Test Suite]])
**Final run: 52 / 52 passed** (24 unit + 7 SaveStore integration + 21 DataService integration), about 3.5 minutes. Afterwards: no test saves and no locks left (checked).

| Group | Tests | Result |
|---|---|---|
| Unit: TableUtil | TU1–TU3 | ✅ 3/3 |
| Unit: SaveTemplate | C1, C2, C2b, C3, C4, C5 | ✅ 6/6 |
| Unit: SaveMigrations | C6, C7+C8, C9, C10, C11, C12, C16 (odd inputs never crash) | ✅ 7/7 |
| Unit: DataSettings | C13+X0, C14, X0b (exact messages) | ✅ 3/3 |
| Unit: SaveStore checks before any request | S1, S11, S12a, S12b, S12c | ✅ 5/5 |
| Integration: SaveStore (fake IDs −1002…−1007) | S2–S4, S5, S6, S7, S8+S9, S10, S13+S14 | ✅ 7/7 |
| Integration: DataService (Studio test player) | X5, T1/D1/R6, T11/D4/R2, D5/R3, D6/R4, D2/R5, T2/D7, T3/D8/R7, T6/D10, L1b, L1a, L1c, L1d, T8/X3/D11, T7/X2, X4, T5/X1/D14, L2a, T10/NV, D3, L2b | ✅ 21/21 |

- **First full run: 48/52.** All 4 failures had one cause **in the test code, not the game**: the L2a test checked for the kick message as soon as the status said "Closed", but DataService releases the lock *before* sending the message. The test then stopped early and the next 3 tests failed because of it. Fixed the test's `join()` helper to also wait until nothing is still running (`activeJobs == 0`). Rerun: 52/52.
- **Safety checks:** the runner refused to run in Edit mode ("press Play first") ✅. PlayerDataDebug refused in Edit mode ✅. In Play: `setLevel` 7, `saveNow` Ok, `show`, then `wipe` removed the Studio save and lock ✅.
- **Not a `PlayerDataDebug` command, by decision (F2):** "fake a lock" was in the proposal but wasn't built. Tests use `SaveStore.fakeOtherServerLock` directly, which is enough ([[Decisions]] TD17).
- ✏️ *This 52/52 run was before the F1 protection existed: it deleted the Studio save at the start and end. Since F1 the DataService tests back the save up and restore it (section 4).*
- **X5:** every Studio test switch starts off ✅.

## 2. Manual checklist (2026-12-11, FRONTIER, `PlayerData_Studio`, main account / UserId 241410071)
Each step was explained and approved by the user before it ran. No code changes, wipes or resets.

| # | Test | Result | Evidence and notes |
|---|---|---|---|
| C15 / S15 | Only DataSettings names the real store; nothing else can reach production | ✅ | `"PlayerData"` is written only in DataSettings line 15. Only SaveStore chooses the store (Studio → `PlayerData_Studio`, with a safety stop on line 33) and only SaveStore calls `GetDataStore` (line 38). No `MemoryStore` or web requests anywhere. **D12 exception recorded** ([[Decisions]] TD16). |
| R8 | Progress survives stopping and restarting a playtest | ✅ | No Studio save existed, so the join created a fresh one. One character created (`637ab547-4c26-45e8-aef5-fca7ef43689a`), level 5, `saveNow` Ok. After stop: 1 character, level 5, no lock. Playtest 2: "existing save", same character, level 5, no lock wait, new lock taken. |
| D13 | Shutdown save stores an unsaved change | ✅ (on repeat) | **First run inconclusive:** an autosave stored level 6 before the stop. **Repeat:** stored 6 confirmed, in-memory set to 7 with no manual save, stored still 6, stopped at once → stored **7**, same character, no lock. |
| D15 | Ready player respawns after dying | ✅ | **3.43 s** from death to the new character (RespawnTime 3, CharacterAutoLoads off). Pass rule agreed with the user: *the respawn begins after the configured 3-second wait, and the new character appears within 4 seconds.* Consistent with Component 3 (3.5 s). SpawnService unchanged. |
| E1 | Shutdown while storage fails ([[Bugs]] L11) | ✅ | 10 failures on, level 8 in memory only, stop → Output shows 1 failed attempt, then Studio closed the server. Stored **7** (8 never written), lock left. Waited the full 10 minutes with no playtest; lock age 625 s. Playtest 5 took the expired lock over normally and loaded level 7. Confirms L11 is safe: the unsaved change is lost, the last good save is intact, lockout at most 10 minutes. |
| U1 | Loading screen hidden once Ready | ✅ | Client sees `DataStatus = Ready`, LoadingScreen exists and is disabled. **User confirmed visually.** |
| U2 | Slow load shows the loading screen the whole time | ✅ *(automated only)* | Old session closed first (no profile, `activeJobs` 0, no lock, level 7). 2 failures → load 4.3 s (server) / 4.4 s (client). Loading screen shown in **40/40** "Loading" samples, hidden in **11/11** "Ready" samples. **Visual confirmation was not observed.** |
| U3 | Load fails → loading screen, then the exact message | ✅ | Old session closed first. 5/5 load attempts failed; client showed "Loading" with the screen shown ~8 s in. Output: "Server Kick Message: We couldn't load your save. Your progress is safe. Please try rejoining." After: 1 character, level 7, no lock, last write was the pre-test leave save. **User confirmed visually** (loading screen, then the disconnect box). |
| U4 | Client fakes "Ready" during a load | ✅ | Fake stayed client-only (the client's own loading screen hid, as expected). Server: status Loading, its own attribute Loading, `isReady` false, no save handed out, `createCharacter` → `NotReady`, `saveNow` → `NotReady`. Real load then Ready: same character, level 7, exactly 1 character, fresh lock. |

**End state:** after stopping playtest 6 the Studio save is 1 character (`637ab547…`) at **level 7**, with **no lock**.

## 3. Two-server session locking ([[Bugs]] L5)
Studio allows only one window per place per account, so L5a (two Studio windows) wasn't possible.

### L5b: one account, two devices (2026-12-11) → ❌ not a simultaneous test
3 servers, each started **after** the previous one closed (Roblox removes an account from the old server before the new server exists). Handoffs were correct: 1→17, 17→26, 26→84, every final save Ok, no lock waits, no regression. But no two servers ever ran at the same time, so the lock was never contested. **Not counted as L5.**

### L5c: two accounts, two servers, real overlap (2026-12-11) → ✅ passed
Max players 1. Main account on server A `fb3c555e` with `L5TestDriver` (+1 level and `saveNow` every 3 s through DataService). Alt account on server B `f68a4933`, where `L5Contender` asked **SaveStore** to load the main account's save (`load(241410071, nil, 30)`), never calling `save`, and calling `release` only with its own successful load's lock ID. Results from `L5TestLog` (times from A's start):

| Time | Server A | Server B |
|---|---|---|
| 2.0 s | Ready, loaded level 84 | |
| 38.7 s | | Server B starts (different server) |
| 42.8–199.5 s | Saving every 3 s, all `Ok` | Attempts 1–5: **`Locked`**, no data, no lock ID (≈31.3 s each) |
| 204.7 s | Leaves with level **143** | |
| 205.0 s | "Final save for *(main account)*: **Ok**" | |
| 210.3 s | | Attempt 6: **`Ok`**, loaded level **143** |
| 210.7 s | | Released its own lock: **`Ok`** |

- **Overlap:** 166 s. A: 59 saves, levels 85→143 in +1 steps, all `Ok`, no `LockLost`.
- **Stored after:** level 143, same character, version 1, **no lock**.
- **No level went backwards** in any L5 run: 1 → 17 → 26 → 84 → 143.
- **Meets the user's condition:** a genuine two-server test showed simultaneous sessions can't overwrite each other's data.

**Kept as evidence (not deleted):** in Frontier L5 Test: `L5TestDriver`, `L5Contender`, the `L5TestLog` store, the main account's level-143 save and the alt's own save. **Access cleanup (2026-12-11, requested by the user):** Playtesters switched off and the alt account removed. The dashboard shows no collaborators. The evidence above is still kept.

## 4. Completion Review fix F1: Studio save protection (2026-12-11)
**Why:** the Completion Review found the DataService tests deleted the user's Studio save (no snapshot), unlike the approved proposal. The user chose to fix it ([[Decisions]] TD17). Design and safety: [[Test Suite#Your Studio save is protected (F1)]].

**What changed (test code only):** new `Helpers.SaveSnapshot`, new `Integration.SaveSnapshot_Integration` (SNAP1–SNAP7), and `DataService_Integration` (setup just before the first test that runs; cleanup restores instead of deleting). DataService, SaveStore, the runner and live game code unchanged.

### SNAP1–SNAP7: 7/7 passed
Run in Studio **Run mode** (server only, 0 players, so DataService never opened the real save). Only `SaveSnapshot_Integration` was loaded, each test run on its own with the runner's pass/fail, time limit and cleanup rules. Fake IDs −1008 (player) and −1098 (backup) only. *(First tried in Edit mode: Roblox refuses DataStore writes there, "Access forbidden", so nothing ran or was written.)*

| # | Test | Result |
|---|---|---|
| SNAP1 | Existing save backed up, replaced, restored exactly; no lock; backup removed | ✅ 8.7 s |
| SNAP2 | No save before the tests → none after | ✅ 6.7 s |
| SNAP3 | Interrupted run (expired leftover lock) found and recovered | ✅ 9.7 s |
| SNAP4 | Storage fails during restore: reported, backup and save unchanged, no lock left; second try restores | ✅ 27.7 s |
| SNAP5 | A locked save is refused at snapshot; no backup written, lock kept | ✅ 3.8 s |
| SNAP6 | A fresh lock blocks the restore; backup, save and lock unchanged (not renewed); works once the lock expires | ✅ 10.7 s |
| SNAP7 | An existing backup makes a new snapshot refuse; backup stays exactly the same | ✅ 6.1 s |

Before and after: the real save's DataStore version, last-updated time, content and lock were identical (never written). −1008, −1098 and −1099 empty afterwards.

### First full-suite attempt: interrupted, then recovered
- In Play, the setup backed the save up to −1099, checked it, and only then deleted the save (as designed). **X5 passed**, then the run stopped: Claude had started it as background work, which the Studio connection ended a few seconds later. No other test and no cleanup ran. *(A mistake in how it was run, not a fault in the game or the protection.)*
- State afterwards: the save slot empty, the backup in −1099 intact with no lock. Play was stopped (DataService had no session, so nothing was saved).
- **Recovery** (user-approved, Run mode, 0 players): checked the backup and an empty, unlocked save slot, called `SaveSnapshot.restore` once → "save restored and verified; backup removed". Independent check: exact match with the backup, character `637ab547…`, level 7, `createdAt` unchanged, 1 character, no lock, −1099 empty.
- **Lesson:** long test runs must be run in one call that waits until they finish. Recorded in [[Test Suite]].

### Full DataService suite with F1: 21/21 passed
One call that waited for completion, only `DataService_Integration` loaded, 141.9 s.
- **Before:** baseline level 7, `637ab547…`, no lock; −1099 empty. In Play: 1 player (241410071), Ready, all switches off.
- **Backup checked before any change:** right after the first test, −1099 held a valid backup (account 241410071, `existed` true, `637ab547…`, level 7).
- **Tests:** X5, T1/D1/R6, T11/D4/R2, D5/R3, D6/R4, D2/R5, T2/D7, T3/D8/R7, T6/D10, L1b, L1a, L1c, L1d, T8/X3/D11, T7/X2, X4, T5/X1/D14, L2a, T10/NV, D3, L2b: **all ✅**.
- **Cleanup:** OK, "save restored and verified; backup removed".
- **After (Edit mode, read-only):** `637ab547…`, level 7, 1 character, `createdAt` unchanged, no lock, user ID attached, −1099 empty. Only `lastPlayed` differs from the pre-Play baseline: the normal Play session's leave updated it just before the snapshot (step A2), as designed.
- **Not re-run after F1:** the unit tests and `SaveStore_Integration` (their files didn't change, apart from one comment line).

## Not tested / still needed
- **U2 visual check** wasn't observed (automated evidence only).
- **T9 (migration of a real old version):** `SaveMigrations` has no upgrade steps yet, so only filling missing fields (C7/C8) and refusing a missing step (C12) are tested. A real step gets its own test when the first one is written.
- **T11 second half** ("a 2nd character added for testing saves and loads too") isn't in the suite; only the refusal of a 2nd character is.
- **L4:** kick messages on a phone screen (Device Simulator). Still not checked.
- **L11** on a live server's full 25 s shutdown window. Studio confirms only the safe outcome.
- **D9, DataService half** (F6): "an autosave is skipped while a save is already running" isn't in the suite. Only the SaveStore half (saves for one player finish in order, S13) is.
- **Out-of-Studio guards** (F6): that the test switches, the bridge and SaveStore's test tools can't run in the live game was confirmed by **reading the code only** (each checks `RunService:IsStudio()`). It can't be tested from inside Studio.
- **F1 paths not reachable by the SNAP tests** (section 4): a failure of the restore's write step after its lock was placed (B7), a failed delete of the backup (B9), and the second backup safety net in A5. Checked by reading the code only.

## Problems found
- None in the game. One test-code timing bug, fixed (section 1).
- D13's first run was inconclusive because of an autosave (test design, not a bug).
