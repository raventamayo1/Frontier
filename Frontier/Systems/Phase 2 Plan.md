---
type: system
status: planning
tags: [system, phase-2, plan]
---
# 🧭 Phase 2 Plan: Main Menu, Character Creation & Race Rolls

Back to: [[Systems Index|Systems]] · [[00 Start Here]] · Related: [[Roadmap]] · [[Races & Character Creation]] · [[Player Data]] · [[Architecture]] · [[Decisions]]

> **Status: 💡 DRAFT, waiting for the user's approval (written 2026-12-11).** Nothing here is built. No code is written until the user approves Component 1.
> Built on the approved architecture: [[Decisions]] TD19 (I3), TD20 (I4), D12–D14, TD21. Questions 1 and 2 answered 2026-12-11; only the approval itself is left.

---

## Component order 💡
Each component gets its own approval, tests and completion review ([[Development Rules]]). Only Component 1 is planned in detail here.

| # | Component | What it adds | Reachable by players? |
|---|---|---|---|
| **1** | **Race data, roll engine and safe save changes** | The 13 races as data, the weighted roll with pity, `DataService.updateCharacter`, stricter character checks | **No.** Server-only code, no remotes, no UI |
| 2 | Character creation and rolling, server side | `RaceService.roll` / reroll for a player, display attributes, `saveNow` after Rare+, the first RemoteEvent with rate limiting, SpawnService waits until the character has a race | Yes, through one checked remote |
| 3 | Main menu and race reveal (client) | Menu, create button, roll and reroll buttons, reveal with rarity colours (D12) and tier names, odds table, pity progress | Yes |
| 4 | Hero announcement and placeholder looks | "A Hero has been born!" on that server (D14), basic per-race looks | Yes |

---

## Component 1: Race data, roll engine and safe save changes

### 1. Purpose
Build the parts every later component relies on, and prove they're correct, **before** anything is reachable by players:
- the 13 races and their odds as data (D8, D9) and the rarity colours (D12);
- a roll that matches the approved odds exactly, with the pity rules (D13);
- the one safe way to change a character's save (TD19).

### 2. Dependencies and affected systems
| | |
|---|---|
| **Uses** | `TableUtil.deepCopy` (exists), `SaveTemplate`, `DataService`, `Loader` (Init and Start are optional, checked 2026-12-11) |
| **Changes (Phase 1 code)** | `SaveTemplate` (character checks) and `DataService` (new `updateCharacter` + two Studio-only test commands). Saving, locking, retries and the three failure messages are **not** touched. |
| **New** | `ReplicatedStorage.Shared.Data.Races` · `ServerScriptService.Server.Services.RaceService` |
| **Not in this component** | Remotes, UI, attributes, SpawnService changes, rolling for a real player, the Hero announcement, looks |

### 3. Proposed implementation

**a) `Shared/Data/Races` (new ModuleScript, shared so the menu can show odds and colours later)**
- The 6 tiers in order, each with its **weight out of 1,000,000** and colour (D12):
  Common 882,134 · Uncommon 100,000 · Rare 13,333 · Epic 3,333 · Legendary 1,000 · Mythical 200 (total exactly 1,000,000 = D9).
- The 13 races (D8), each with its tier.
- A lookup "is this a known race name?" and "which tier is this race?".
- **Why tiers carry the weights, not races:** D9 splits a tier's chance equally between its races, and Common's 882,134 doesn't divide by 3. Rolling the tier first, then picking a race in it evenly, matches D9 exactly with no rounding.

**b) `RaceService` (new Service, owner of race, rerolls and pity, TD19)**
In this component it holds only the pure roll function. The player-facing roll comes in Component 2.
- `RaceService.rollRace(pity, rng) -> race, newPity`
  1. Pick a tier by weight, then a race in that tier evenly.
  2. Add 1 to both pity counters.
  3. If the tier is below Rare and `rollsSinceRare + 1 >= N` (125): the result becomes a random **Rare** race.
     If the tier is below Epic and `rollsSinceEpic + 1 >= M` (500): the result becomes a random **Epic** race (Dragonkin or Wraith, 50% each). The Epic guarantee wins if both apply.
  4. Rare or better resets `rollsSinceRare`; Epic or better resets both (D13).
  - `rng` is a Roblox `Random` object passed in, so tests can use a fixed seed and give the same results every run.
  - It never touches a save. It only returns the result.

**c) `SaveTemplate.validateCharacter(character)` (new), used by `isValid` for every character**
Only adds checks for the fields Phase 2 writes:
- `race` is empty or a known race name (TD19 E);
- `rerolls` is a whole number, 0 or more;
- `pity.rollsSinceRare` and `pity.rollsSinceEpic` are whole numbers, 0 or more.
The existing checks (`id` is text, `level` is a number) stay.

**d) `DataService.updateCharacter(player, change) -> ok, reason` (new, TD19 B and C)**
1. Not `Ready`, or no active character: return `false, "NotReady"` / `"NoCharacter"`.
2. Deep-copy the active character.
3. Run `change(copy)` inside a coroutine. If it throws an error, or **yields** (it's still unfinished after running), throw the copy away and return `false, "ChangeFailed"` / `"ChangeYielded"`. That's about three lines and makes the "never yield" rule enforced, not just written down.
4. `validateCharacter(copy)`. If it fails, throw the copy away and return `false, reason`.
5. Put the copy in place of the old character in the save, and return `true`.
- It doesn't save straight away: the autosave and leave-save handle it. Callers that need an immediate save (Rare+ rolls, Component 2) call `saveNow` afterwards.

**e) Studio-only test command (DataTestBridge)**
The test runner can't see the live DataService (a Phase 1 known limitation), and functions can't be passed through the bridge reliably. So one command, `testUpdateCharacter(player, scenario)`, runs fixed scenarios: `ok`, `invalid`, `error` and `yield`. It's guarded the same three ways as the Phase 1 test switches. ❓ *The exact form will be confirmed while building.*

### 4. Tests (added to the saved [[Test Suite]])
| # | Test | Passes when |
|---|---|---|
| RD1 | Race data | 13 races, names and tiers exactly as D8 (Epic: Dragonkin and Wraith); weights total 1,000,000; every tier has a colour (D12) |
| RR1 | **100,000-roll odds** (pity never reached: fresh counters each roll, fixed seed) | Every tier lands within statistical limits of D9 (about 4 standard deviations, so a correct roll can't fail by bad luck) and races within a tier come out even |
| RR2 | Rare guarantee | With `rollsSinceRare = 124` and a forced Common roll, the result is Dark Elf or Vampire, and `rollsSinceRare` resets |
| RR3 | Epic guarantee | With `rollsSinceEpic = 499`, the result is Dragonkin or Wraith (both appear over repeated guarantees, roughly evenly) and both counters reset |
| RR4 | Never Legendary or Mythical from pity | Over many guaranteed rolls, no guarantee produces Legendary or Mythical |
| RR5 | Resets and counting | Natural Rare resets only the Rare counter; natural Epic, Legendary or Mythical resets both; Common and Uncommon reset neither; a first roll from 0/0 that lands Common leaves the counters at 1/1 (the first roll counts, D13) |
| VC1 | Character checks | Accepts a new character and every race; refuses an unknown race, negative or fractional rerolls, and bad pity counts |
| UC1–UC5 | `updateCharacter` (via the bridge) | A valid change is kept; an invalid one leaves the save exactly as it was; an error or a yield leaves it untouched; refused when not Ready or with no character |
| REG | Regression | The full existing suite (52 tests) still passes |

### 5. Risks
| Risk | How it's handled |
|---|---|
| Stricter checks run when a save **loads**, so a save that fails them would keep that player out | The new checks only cover per-character fields. No live save has a character yet: nothing in the live game creates one until Component 2. So the 2 production keys (checked 2026-12-11 as counts only, contents not opened) can't fail them. Tested against old-style test saves (VC1, REG). |
| A wrong roll ships unnoticed | RR1–RR5 with a fixed seed, plus D9 maths in the test itself |
| Changing Phase 1 scripts | Only additions to `DataService` and `SaveTemplate`; full regression (REG) |
| Leaving a never-finished coroutine after a yield | It's simply abandoned and its copy discarded; nothing references the save |
| Unfinished code reaching players | ✅ FRONTIER was set to **private** on 2026-12-11 ([[Decisions]] TD21), so only the owner can play. Still: Studio edits only go live when the place is **published**, so don't publish Phase 2 work until it's complete and reviewed |

### 6. Questions for the user before building
1. ~~Does the very first roll of a new character count toward pity?~~ ✅ **Yes** (2026-12-11, added to [[Decisions]] D13). `rollRace` adds 1 to both counters on every roll, the first included; RR5 also checks a first roll from 0/0.
2. ~~Should FRONTIER be private while it's being built?~~ ✅ **Yes**, done 2026-12-11 ([[Decisions]] TD21): Game access is Private.
3. ⏳ **Approve Component 1 as written (or with changes)?** Still waiting.

### 7. After building
Script notes for `Races` and `RaceService`, updated `DataService` and `SaveTemplate` notes, [[Architecture]], a test record in `Testing/`, [[Bugs]] known limitations, [[Changelog]] and [[00 Start Here]]. Then the completion review.
