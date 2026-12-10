---
type: test-record
phase: 1
component: 1
date: 2026-12-10
place version: 5
store: none
tags: [test, phase-1]
---
# Tests: Phase 1 Component 1 (settings, template, migrations)

Back to: [[Test Records]] · System: [[Player Data]] · Scripts: [[TableUtil]] · [[DataSettings]] · [[SaveTemplate]] · [[SaveMigrations]]

- **Date:** 2026-12-10
- **Place version after:** 5
- **Data store used:** none (these modules don't touch storage)
- **How it was run:** a test script in Studio, run through the Studio connection.

## Results
| # | Test | Result |
|---|---|---|
| C1 | New save: version 1, 1 slot, no characters | ✅ |
| C2 | New save passes the safety check | ✅ |
| C3 | New character: no race, 1 free reroll, level 1, pity 0 | ✅ |
| C4 | Each character gets a different id | ✅ |
| C5 | Characters don't share data (pity is separate) | ✅ |
| C6 | Current-version save upgrades fine and keeps level 5 | ✅ |
| C7 | Missing fields filled (xp, rerolls, pity.rollsSinceEpic, lastPlayed) | ✅ |
| C8 | Existing values kept (id abc, level 9, rollsSinceRare 3) | ✅ |
| C9 | Newer-version save refused (`NewerVersion`) | ✅ |
| C10 | Non-table refused (`Corrupt`) | ✅ |
| C11 | Broken character refused (`Corrupt`) | ✅ after fix (see below) |
| C12 | Old version with no upgrade step refused | ✅ |
| C13 | Settings: autosave 180 s, lock expiry 600 s, Studio store separate | ✅ |
| C14 | Settings can't be changed by accident | ✅ |
| C15 | Only DataSettings mentions the real store name *(added during Component 2)* | ✅ |

## Regression runs
- Re-run 15/15 during Component 2 and 14/14 during Component 3.

## Problems found
- A save with a non-table character crashed `fillMissing`. Fixed by checking the character list first ([[Changelog]] session 7, Fixed).

## Not tested / still needed
- Real migration steps: there are none yet (`STEPS` is empty).
