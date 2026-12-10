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

## Still to test (Phase 1)
- Component 5: a saved Studio-only test suite covering the plan's T1–T12 ([[Player Data]]). Not started.
- How Roblox's kick box shows the long messages on a phone screen. Not checked.
- Session locking across **two real servers** (the Roadmap's "done when"). So far it has been simulated with a fake lock in one Studio session.

## About these records
Written on 2026-12-10 from the recorded test outputs in that day's sessions. Where a detail wasn't recorded, the record says **unrecorded** instead of guessing.
