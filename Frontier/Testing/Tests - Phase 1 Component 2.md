---
type: test-record
phase: 1
component: 2
date: 2026-12-10
place version: 7
store: PlayerData_Studio
tags: [test, phase-1]
---
# Tests: Phase 1 Component 2 (SaveStore + Bug #2 fix)

Back to: [[Test Records]] · System: [[Player Data]] · Script: [[SaveStore]]

- **Date:** 2026-12-10
- **Place version after:** 7. *(What version 6 contained is unrecorded.)*
- **Data store used:** `PlayerData_Studio` only (confirmed by S1 and S15)
- **How it was run:** test scripts in a Studio playtest, using SaveStore's Studio-only test tools.

## SaveStore checks: 19/19
| # | Test | Result |
|---|---|---|
| S1 | Store in Studio is `PlayerData_Studio` (never `PlayerData`) | ✅ |
| S2 | New player: Ok, created, lock placed | ✅ |
| S3 | Save: Ok, stored level 5, lock still ours | ✅ |
| S4a | Leave: saved and lock released | ✅ |
| S4b | Rejoin: same save comes back (level 5, not new) | ✅ |
| S5a | Fresh lock from another server: `Locked` after ~11 s, no data handed out *(shorter test wait time)* | ✅ |
| S5b | The other server's lock and the save are untouched | ✅ |
| S6 | Expired lock: taken over, save loaded | ✅ |
| S7a | Lock taken by another server: save refused (`LockLost`) | ✅ |
| S7b | We can't remove the other server's lock (`LockLost`) | ✅ |
| S8 | 2 failures then retry succeeds (`Ok` after ~4 s) | ✅ |
| S9 | Every attempt fails: `Failed` after ~16 s, stored save unchanged | ✅ |
| S10 | Load fails after retries: `Failed`, no data, no lock, save untouched | ✅ |
| S11 | Save without a lock refused (`NoLock`) | ✅ |
| S12a | Broken save refused (`Invalid`), stored save still valid | ✅ |
| S12b | Save containing a Part refused (`Invalid`) instantly, no retries | ❌ first run → **Bug #2** → ✅ after fix |
| S13 | Two saves at once finish in order | ✅ |
| S14 | Release: lock removed, save unchanged | ✅ |
| S15 | Production store name is never used in Studio | ✅ |

## Bad-data checks (Bug #2 fix): 18/18
| # | Data | Result |
|---|---|---|
| V0 | Setup: good save stored | ✅ |
| V1–V3 | Part (Instance), Vector3, function | ✅ refused instantly |
| V4–V6 | NaN, infinity, negative infinity | ✅ refused instantly |
| V7 | Text that isn't valid UTF-8 | ✅ refused instantly |
| V8–V10 | Table, Instance or boolean used as a key | ✅ refused instantly |
| V11–V13 | List mixed with text keys, list with a gap, decimal list position | ✅ refused instantly |
| V14–V15 | Circular reference, table with a metatable | ✅ refused instantly |
| V16 | After all 15 refusals the stored save is untouched | ✅ |
| V17 | Realistic good save (nested items, unicode, decimals, same table twice) accepted | ✅ |

## Regression run
- Component 1: 15/15 (C1–C15).

## Not tested / still needed
- Two real servers at once (simulated with `fakeOtherServerLock` instead).
