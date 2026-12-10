---
type: script
script type: ModuleScript
location: ReplicatedStorage.Shared.Util.Loader
tags: [script, phase-0]
---
# Loader

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript
- **Location in Studio:** `ReplicatedStorage.Shared.Util.Loader`
- **System:** [[Project Structure]]

## What it does
Starts every ModuleScript in a folder in two steps:
1. **Init**: every module sets itself up. Nothing should wait here.
2. **Start**: every module begins its work, each in its own thread.

Because *all* modules finish Init before *any* Start runs, modules can use each other safely in Start, in any load order. A broken module shows a warning but doesn't stop the others.

## How to use it
Both [[Server Main]] and [[Client Main]] call `Loader.run(folder, label)`.

## Notes / gotchas
- Modules load in alphabetical order.
- It lives in Shared so the server and client use the *same* code (our no-copy-paste rule).

## Depends on / used by
- **Uses:** nothing
- **Used by:** [[Server Main]], [[Client Main]]

## Tested
Phase 0 ([[Tests - Phase 0 Project Setup]]); used by every later test.

## Limitations
- None known.

## Code
The real code lives in Studio (✅ decided: code lives inside Studio). Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
