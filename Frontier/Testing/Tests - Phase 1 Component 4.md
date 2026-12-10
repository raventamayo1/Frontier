---
type: test-record
phase: 1
component: 4
date: 2026-12-10
place version: 10
store: PlayerData_Studio
tags: [test, phase-1]
---
# Tests: Phase 1 Component 4 (DataStatus + DataController)

Back to: [[Test Records]] · System: [[Player Data]] · Scripts: [[DataService]] · [[DataController]]

- **Date:** 2026-12-10
- **Place version after:** 10
- **Data store used:** `PlayerData_Studio` only. The test save was deleted afterwards.
- **How it was run:** 3 Studio playtest sessions, checking from both the server and the client. Slow and failing loads were made with `simulateFailures`.

## Results
| # | Test | Result | Notes |
|---|---|---|---|
| U1 | Normal join: client sees `Ready`, loading screen exists and is hidden | ✅ | |
| U2 | Slow load: "Loading your save..." shown the whole time, hidden once Ready | ✅ | Shown for 4.6 s |
| U3 | Load fails: text shown throughout, then the kick box with the exact load-failed message | ✅ | Save untouched (level 8, no lock) |
| U4 | Client fakes `DataStatus = "Ready"` during a load: server still says Loading, character creation blocked (`NotReady`) | ✅ | The real load then finished normally |
| U5 | ReadyCheck removed: 2 server modules and 1 client module start, no errors from our code, no code mentions `ClientReady` or `ReadyCheck` | ✅ | |

## Regression run (Component 3): 9/9
| # | Test | Result |
|---|---|---|
| R0 | Store is `PlayerData_Studio` | ✅ |
| R1 | Create character: saved at once, 1 free reroll | ✅ |
| R2 | Second character refused (`NoFreeSlot`) | ✅ |
| R3 | saveNow stores level 5 | ✅ |
| R4 | Leave: final save (level 6) and lock released | ✅ |
| R5 | After leaving: not ready, creation blocked | ✅ |
| R6 | Rejoin: level 6 back, `DataStatus` is Ready | ✅ |
| R7 | Autosave stored level 7 | ✅ |
| R8 | Server restart: level 8 kept (shutdown save), ready at once (lock released) | ✅ |

## Not tested / still needed
- **U6, the kick message on a phone screen:** not done. That box belongs to Roblox, and the Device Simulator wasn't run.
