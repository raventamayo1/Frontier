---
type: script
script type: ModuleScript
location: ServerScriptService.Server.Data.SaveStore
tags: [script, phase-1]
---
# SaveStore

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript
- **Location in Studio:** `ServerScriptService.Server.Data.SaveStore`
- **System:** [[Player Data]]

## What it does
The **only** script that talks to Roblox's save storage (DataStores). Only [[Player Data|DataService]] should use it.

| Function | Job | Results |
|---|---|---|
| `load(userId, newSave, lockWaitTime?)` | Reads the save **and** places our session lock in one step. A new player gets `newSave`, written and locked. | `"Ok"` (+ save, lockId, isNew) · `"Locked"` · `"Failed"` |
| `save(userId, data, lockId, release?)` | Writes the save only if we still hold the lock. `release = true` also removes the lock (when a player leaves). | `"Ok"` · `"LockLost"` · `"NoLock"` · `"Invalid"` · `"TooLarge"` · `"Failed"` |
| `release(userId, lockId)` | Removes our lock **without** changing the save. | `"Ok"` · `"LockLost"` · `"Failed"` |

## How it protects saves
- **`UpdateAsync`** reads and writes in one step, so no other server can slip in between.
- **Session lock** in the save's metadata: `LockId`, `LockTime`, `LockServer`. Another server's lock is respected until it's 600 s old (an abandoned lock from a crashed server).
- **Lock wait:** a locked save is retried every 5 s for up to 30 s, so a player waits about 35 s at most.
- **One request at a time per player, in order** (a ticket queue).
- **Retries** with growing waits (1, 2, 4, 8 s plus some randomness), up to 5 attempts, about 16 s in total.
- **Never saves without a lock**, so a failed load can't overwrite a real save.
- **Storability check** (fixes [[Bugs]] #2): every value is checked *before* any request is sent, and bad data is refused instantly with no retries. Refused: Instances, Vector3s and other Roblox types, functions, NaN, ±infinity, text that isn't valid UTF-8, keys that aren't text or list positions, lists with gaps, lists mixed with text keys, circular references, tables with metatables, and nesting deeper than 50. The warning says exactly where the problem is, e.g. `save.characters[1].xp is NaN`.
- Also refuses saves that fail `SaveTemplate.isValid` or are over 4,000,000 characters, and warns above 1,000,000.
- **Studio safety:** in Studio it only uses `PlayerData_Studio`, and stops with an error if it would ever use `PlayerData`.

## Studio-only test tools
These refuse to run outside Studio: `simulateFailures(n)` · `peek(userId)` · `fakeOtherServerLock(userId, time)` · `deleteTestSave(userId)`.


## Depends on / used by
- **Uses:** [[DataSettings]], [[SaveTemplate]], Roblox DataStoreService
- **Used by:** [[DataService]] only

## Tested
19/19 SaveStore checks S1–S15 and 18/18 bad-data checks V0–V17, including "existing save untouched after 15 refusals" and "realistic good data still accepted", 2026-12-10 ([[Tests - Phase 1 Component 2]]).

## Limitations
- Permanent errors are retried like temporary ones ([[Bugs]] L7).
- Locking has only been tested with a simulated second server ([[Bugs]] L5).

## Code
The real code lives in Studio. Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
