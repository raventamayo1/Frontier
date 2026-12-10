---
type: script
script type: LocalScript
location: StarterPlayer.StarterPlayerScripts.Client.Main
tags: [script, phase-0]
---
# Client Main

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** LocalScript
- **Location in Studio:** `StarterPlayer.StarterPlayerScripts.Client.Main`
- **System:** [[Project Structure]]

## What it does
The **only** client LocalScript. It runs [[Loader]] on the `Controllers` folder.

## How to add a Controller
Put a ModuleScript in `StarterPlayerScripts.Client.Controllers` with optional `Init` and `Start` functions.

## Notes / gotchas
- Controllers handle what's on the player's screen (UI, camera, effects). Game rules belong on the server.

## Depends on / used by
- **Uses:** [[Loader]]
- **Used by:** Roblox (runs automatically)

## Tested
Phase 0 ([[Tests - Phase 0 Project Setup]]).

## Limitations
- None known.

## Code
The real code lives in Studio (✅ decided: code lives inside Studio). Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
