# 🧪 Test Records

Back to: [[00 Start Here]] · Related: [[Bugs]] · [[Roadmap]] · [[Development Rules]] (§5 Testing)

One record per component: what was tested, when, on which place version, with which data store, and **what was not tested**. New records use [[Test Record Template]].

**Rule:** every Studio test uses `PlayerData_Studio`. Production `PlayerData` is never used for testing ([[Decisions]] TD9).

| Record | Phase · Component | Date | Place version after | Result |
|---|---|---|---|---|
| [[Tests - Phase 0 Project Setup]] | 0 | 2026-12-10 | 4 | ✅ Passed |
| [[Tests - Phase 1 Component 1]] | 1 · Settings, template, migrations | 2026-12-10 | 5 | ✅ 14/14 (+C15 later) |
| [[Tests - Phase 1 Component 2]] | 1 · SaveStore + Bug #2 fix | 2026-12-10 | 7 | ✅ 19/19 + 18/18 |
| [[Tests - Phase 1 Component 3]] | 1 · DataService + SpawnService | 2026-12-10 | 8 (9 after cleanup) | ✅ 33/33 reported |
| [[Tests - Phase 1 Component 4]] | 1 · DataStatus + DataController | 2026-12-10 | 10 | ✅ U1–U5, R0–R8 |
| [[Tests - TD11 Locked Message]] | 1 · Locked-save message (TD11) | 2026-12-10 | 11 | ✅ 3 scenarios + regression |
| [[Tests - L1 L2 Review Fixes]] | 1 · Review fixes L1–L2 (TD15) | 2026-12-10 | 12 | ✅ L1a–d, L2a–b + regression |
| [[Tests - Phase 1 Component 5]] | 1 · Debug tools + saved test suite + two-server L5 (TD16) | 2026-12-11 | 16 → 17 (review fixes) | ✅ Suite 52/52 · manual checklist 9/9 · L5c passed · F1 fix: SNAP 7/7 + DataService 21/21 with save protection |
| [[Tests - Loading Screen Stage A]] | Loading Screen · Stage A | 2026-12-11 | Studio | ✅ Accepted |
| [[Tests - Loading Screen Stage B and Validation]] | Loading Screen · Stage B + final validation | 2026-12-12 | 33, then published (private test) | ✅ Passed, phase closed |

**Saved suite:** [[Test Suite]] (how to run it, safety rules).

## Still to test (Phase 1)
- How Roblox's kick box shows the long messages on a phone screen ([[Bugs]] L4). Not checked.
- U2 visual check (automated evidence only), a real save-version migration (none exist yet), and the second half of T11. See [[Tests - Phase 1 Component 5]] → Not tested.
- ~~Component 5: a saved test suite~~ ✅ 2026-12-11. ~~Session locking across two real servers~~ ✅ 2026-12-11 (L5c).

## About these records
Written on 2026-12-10 from the recorded test outputs in that day's sessions. Where a detail wasn't recorded, the record says **unrecorded** instead of guessing.
