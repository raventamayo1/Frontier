---
type: script
script type: ModuleScript (x2)
location: Server.Services.ReadyCheckService + Client.Controllers.ReadyCheckController
tags: [script, phase-0]
---
# ReadyCheck (🗑️ deleted 2026-12-10, replaced by DataService logs and DataController)

Back to: [[Archive Index|Archive]] · [[00 Start Here]]

> 🗄️ **Archived 2026-12-10.** These scripts were deleted from Studio in Phase 1 Component 4. Kept here as history. Test result: [[Tests - Phase 0 Project Setup]].

- **Type:** ModuleScript (x2)
- **Location in Studio:** `Server.Services.ReadyCheckService + Client.Controllers.ReadyCheckController`
- **System:** [[Project Structure]]

## What it does
The Phase 0 **test**. The service and the controller each print a "ready" message, and the controller sends `ClientReady` through [[Net]] so the server can print who connected.

## Expected Output when pressing Play
```
[ReadyCheck] Server ready: Frontier v0.0.1
[Server] Started 1 module(s)
[ReadyCheck] Client ready: <your name>     ← printed by the server
[ReadyCheck] Client ready: Frontier v0.0.1 ← printed by the client
[Client] Started 1 module(s)
```
✅ Seen exactly like this on 2026-12-10.

## Notes / gotchas
- Safe to delete once real services exist. (💡 Keep it until Phase 1 works.)

## Code
The real code lives in Studio (✅ decided: code lives inside Studio). Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
