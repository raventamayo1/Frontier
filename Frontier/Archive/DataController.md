---
type: script
script type: ModuleScript
location: StarterPlayer.StarterPlayerScripts.Client.Controllers.DataController
tags: [script, phase-1]
---
# DataController

> 🗄️ **ARCHIVED.** Removed from the game on 2026-12-11 (Loading Screen Stage A, R-D2). The [[Loading Screen]] ([[LoadingScreen]]) now watches `DataStatus`. Kept for history.

Back to: [[Archive Index|Archive]] · [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript (a Controller, started by [[Loader]])
- **Location in Studio:** `StarterPlayerScripts.Client.Controllers.DataController`
- **System:** [[Player Data]]

## What it does
Shows a full-screen **"Loading your save..."** text until the server says the player's save is ready.
- [[DataService]] sets the player's `DataStatus` **attribute** to `"Loading"`, then `"Ready"`. Roblox copies attributes to the player's own game automatically, so no RemoteEvent is needed.
- If loading fails, the server removes the player and Roblox's kick box shows the agreed message.
- **Cheat-safe:** a client changing its own attribute only hides the text on its own screen. The server never reads the attribute back (test U4).

## Notes
- `shortcut:` it's a plain placeholder with fixed colours and no StyleSheet. The Phase 2 main menu replaces it.

## Depends on / used by
- **Uses:** the player's `DataStatus` attribute (set by [[DataService]])
- **Used by:** Started by [[Client Main]] through [[Loader]]

## Tested
U1–U5 ([[Tests - Phase 1 Component 4]]).

## Limitations
- Plain placeholder look ([[Bugs]] L3).
- The kick message on phones isn't checked ([[Bugs]] L4).

## Code
The real code lives in Studio. The header comment matches this note.

## Bugs
*Log them in [[Bugs]].*
