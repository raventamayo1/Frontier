---
type: test-record
phase: 1
component: TD11 change (between Components 4 and 5)
date: 2026-12-10
place version: 11
store: PlayerData_Studio
tags: [test, phase-1]
---
# Tests: TD11 locked-save message

Back to: [[Test Records]] · System: [[Player Data]] · Scripts: [[DataSettings]] · [[DataService]] · Decision: [[Decisions]] TD11

- **Date:** 2026-12-10
- **Change tested:** a new `LOCKED_MESSAGE` in DataSettings. DataService uses it **only** when the initial load result is `Locked`. Every other load failure still uses `LOAD_FAILED_MESSAGE`, and lock loss during play still uses `LOCK_LOST_MESSAGE`.
- **Place version after:** 11
- **Data store used:** `PlayerData_Studio` only (checked at the start of every session). The test save was deleted afterwards.
- **How it was run:** 5 Studio playtest sessions, through the Studio-only `DataTestBridge` and SaveStore's test tools. Kick messages were read from Studio's Output (`Server Kick Message: …`).

## The three failure scenarios
| # | Scenario | Result | Evidence |
|---|---|---|---|
| X2 | **Locked by another server at join** (fresh fake lock) | ✅ | Waited and retried (6 "locked by another server, retrying" lines), stayed `Loading` and not ready, character creation `NotReady`. Kept out after **34.5 s** with exactly **"Your save is still open on another server. Please wait a minute and try rejoining."** Save untouched (level 5); the other server's lock kept. |
| X1 | **Load failure** (every attempt fails) | ✅ | 5 attempts failed, then kept out after **17.5 s** with exactly **"We couldn't load your save. Your progress is safe. Please try rejoining."** (unchanged). Save untouched (level 6), no lock left behind. |
| X3 | **Lock lost during play** (another server takes the lock) | ✅ | `saveNow` returned `LockLost`, "stopped saving", closed with exactly **"Your save was opened somewhere else, so this session was closed to protect your progress. Please try rejoining."** (unchanged). Level 99 **not** stored (still 6); the other server's lock kept. |
| X3b | Nothing written after the lock was lost, including the shutdown save | ✅ | Next session loaded level 6, not 99. |

## Other checks
| # | Test | Result |
|---|---|---|
| X0 | Settings unchanged: lock wait 30 s, retry every 5 s, lock expiry 600 s, autosave 180 s | ✅ |
| X0b | Load-failed and lock-lost messages unchanged word for word; the new message is exact | ✅ |
| X4 | A lock that **expires during the wait** is taken over: was `Loading`, became Ready 4.7 s later with the data intact | ✅ |

## Regression run (Component 3 / 4 checks): all passed
R0 store is `PlayerData_Studio` · R2 second character refused (`NoFreeSlot`) · R3 saveNow stores · R4 leave: final save + lock released · R5 after leaving: not ready, creation blocked · R6 rejoin: data back, `DataStatus` Ready · R7 autosave stores · R8 server restart: unsaved level 8 kept by the shutdown save, ready at once · U1 client sees Ready and the loading screen is hidden. *(R1, create character, ran as part of the setup.)*

## Not tested / still needed
- How the new message looks on a phone screen ([[Bugs]] L4).
- Two real servers at once ([[Bugs]] L5). The "other server" is still simulated with a fake lock.

## Problems found
- None in the change. One test-tool note: DataStores can't be reached from Studio's Edit mode, so leftover fake locks were cleared by ageing them during the next session's lock wait (this became test X4).
