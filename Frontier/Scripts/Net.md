---
type: script
script type: ModuleScript
location: ReplicatedStorage.Shared.Net
tags: [script, phase-0]
---
# Net

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript
- **Location in Studio:** `ReplicatedStorage.Shared.Net`
- **System:** [[Project Structure]]

## What it does
Creates every **RemoteEvent** (a message line between the server and players) from one list, `EVENTS`. The server builds a `Remotes` folder in ReplicatedStorage when the game starts, and clients wait for it.

## How to use it
1. Add the name to `EVENTS` in Net, e.g. `"RequestEquip"`.
2. Get it anywhere with `Net.event("RequestEquip")`.
If you ask for a name that isn't in the list, it errors with a clear message.

## Current events
| Event | Direction | Purpose |
|---|---|---|
| *(none)* | | ✏️ `ClientReady` (Phase 0 test) was removed 2026-12-10 in Phase 1 Component 4. Phase 2 adds the first real events. |

## Notes / gotchas
- **Never trust the client.** Whatever a client sends, the server must check it.
- The first value the server receives is always the sending `player`. Roblox adds it, so it can't be faked.

## Depends on / used by
- **Uses:** nothing
- **Used by:** No script right now (its only event was removed in Component 4). Phase 2 will add the first events.

## Tested
Phase 0 ([[Tests - Phase 0 Project Setup]]).

## Limitations
- None known.

## Code
The real code lives in Studio (✅ decided: code lives inside Studio). Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
