---
type: test-record
phase: 0
date: 2026-12-10
place version: 4
tags: [test, phase-0]
---
# Tests: Phase 0 Project Setup

Back to: [[Test Records]] · System: [[Project Structure]]

- **Date:** 2026-12-10
- **Place version after:** 4
- **Data store used:** none (no saving in Phase 0)
- **How it was run:** Play in Studio and read the Output window.

## Results
| # | Test | Result | Notes |
|---|---|---|---|
| P1 | Play shows "Server ready" and "Client ready" with no errors from our code | ✅ | Output matched the expected lines exactly (see [[ReadyCheck]]) |
| P2 | Server Authority settings | ✅ | AuthorityMode = Server, StreamingEnabled = true. Scripts can't read the other 4 related settings; Roblox turns them on with AuthorityMode. |

## Not tested / still needed
- Nothing else was planned for Phase 0.

## Problems found
- One Output warning that isn't from our code ([[Bugs]] #1).
