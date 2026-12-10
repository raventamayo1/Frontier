---
type: script
script type: Script
location: ServerScriptService.Server.Main
tags: [script, phase-0]
---
# Server Main

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** Script
- **Location in Studio:** `ServerScriptService.Server.Main`
- **System:** [[Project Structure]]

## What it does
The **only** server Script. It runs [[Loader]] on the `Services` folder.

## How to add a Service
Put a ModuleScript in `ServerScriptService.Server.Services` with optional `Init` and `Start` functions. Main picks it up automatically.

## Notes / gotchas
- Don't add other server Scripts. Everything goes in a Service.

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
