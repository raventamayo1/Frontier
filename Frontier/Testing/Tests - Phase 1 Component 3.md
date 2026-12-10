---
type: test-record
phase: 1
component: 3
date: 2026-12-10
place version: 8
store: PlayerData_Studio
tags: [test, phase-1]
---
# Tests: Phase 1 Component 3 (DataService + SpawnService)

Back to: [[Test Records]] · System: [[Player Data]] · Scripts: [[DataService]] · [[SpawnService]]

- **Date:** 2026-12-10
- **Place version after:** 8. Version 9 was saved after the test data was cleared from `PlayerData_Studio`.
- **Data store used:** `PlayerData_Studio` only
- **How it was run:** 5 Studio playtest sessions. Test scripts reached the live DataService through the Studio-only `DataTestBridge`.
- **Reported total at the time:** 33/33 checks passed. The lines below were recovered from the recorded outputs. Some checks have sub-parts, so the number of lines doesn't match 33 exactly.

## Results
| # | Test | Result |
|---|---|---|
| D1 | Real join: ready after 0.2 s · lock held · automatic spawning off · avatar only after data ready · save shape 1 slot, 0 characters | ✅ |
| D2 | While loading and after leaving: not ready, no save given out; character creation and saveNow blocked (`NotReady`) | ✅ |
| D3 | Left while loading: lock released, save unchanged | ✅ |
| D4 | First character: 1 free reroll, level 1, no race, active, saved straight away · second refused (`NoFreeSlot`) | ✅ |
| D5 | Change level + saveNow: `Ok`, stored | ✅ |
| D6 | Leave: final save written and lock released | ✅ |
| D7 | Rejoin: ready in 0.4 s, same character back · after a server restart the save still holds the data | ✅ |
| D8 | First autosave delay random within the interval (2.76 s, 2.48 s, 3.15 s) · autosave stores · renews the lock | ✅ |
| D9 | Three saves at once all `Ok`, in order · autosave skipped while a save was running (seen in Output) | ✅ |
| D10 | Storage failing: saveNow `Failed` (~18 s), last good save kept, player keeps playing · next save catches up when storage recovers | ❌ first run (test design: a 4 s autosave stored the value first) → ✅ rerun with a 180 s interval |
| D11 | Lock lost: save refused (`LockLost`) · player removed with the lock-lost message · other server's lock kept, value 99 never written | ✅ |
| D12 | Only DataService requires SaveStore · SaveStore is in ServerScriptService | ✅ |
| D13 | Shutdown save stored the unsaved change (level 12) and released the lock (rejoin ready in 0.0 s) | ✅ |
| D14 | Load fails every retry: removed after 18.9 s with the load-failed message · never Ready, no save, no avatar · existing save untouched, no lock left | ✅ |
| D15 | Ready player respawns after dying (3.5 s, RespawnTime 3 s) | ✅ |
| — | **Save locked by another server at join:** kept out after about 28–30 s with the load-failed message (Output: `could not load save (Locked); keeping them out`). *Exact timing unrecorded.* | ✅ |

## Regression run
- Component 1: 14/14.

## Notes
- One playtest stopped by itself right after starting, probably a delayed stop from the earlier kicked session. Its Output confirmed the shutdown save worked.

## Not tested / still needed
- Two real servers at once.
- Review findings 1–2 (see [[Bugs]] → Known limitations) have no test yet.
