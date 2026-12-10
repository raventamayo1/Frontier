---
type: script
script type: ModuleScript
location: ReplicatedStorage.Shared.Util.TableUtil
tags: [script, phase-1]
---
# TableUtil

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]]

- **Type:** ModuleScript
- **Location in Studio:** `ReplicatedStorage.Shared.Util.TableUtil`
- **System:** [[Project Structure]] · [[Player Data]]

## What it does
Small shared helpers for tables:
- `deepCopy(t)` makes a fully independent copy. In Luau, `b = a` does **not** copy a table: both names point at the same one.
- `isList(t)` tells a list (`{"a","b"}`) from a record.

## Depends on / used by
- **Uses:** nothing
- **Used by:** [[SaveMigrations]]

## Tested
Indirectly, through the Component 1 checks ([[Tests - Phase 1 Component 1]]).

## Limitations
- None known.

## Code
The real code lives in Studio. Open it there to read it. The header comment at the top matches this note.

## Bugs
*Log them in [[Bugs]].*
