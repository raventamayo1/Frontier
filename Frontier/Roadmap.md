# 🗺️ Roadmap

Back to: [[00 Start Here]] · Related: [[Systems Index|Systems]] · [[Design Questions]] · [[Races & Character Creation]]

> **✅ Approved 2026-12-10.** Foundation first, one phase at a time. Each phase builds on the ones before it.
> **Workflow ✅:** we build inside **Roblox Studio** through Claude Code's Studio connection. No VS Code or Rojo. Studio's version history is the backup, and Obsidian holds the plans, decisions and notes.
> **UI** is built alongside each system, not as a separate phase.

| Phase | Name | Status |
|---|---|---|
| 0 | Project setup | ✅ Done |
| 1 | Player Data & Saving | ✅ Done (closed 2026-12-11, place version 17, [[Decisions]] TD18) |
| 2 | Main Menu, Character Creation & Race Rolls | |
| 3 | Stats & Levelling | |
| 4 | Items, Inventory & Equipment | |
| 5 | Combat, Abilities & Racial Kits | |
| 6 | Monsters & Loot → 🎯 first playable test zone | |
| 7 | Expanding the world | |
| 8 | Monetisation & Launch Prep | |

---

## Phase 0: Project setup ✅
- **Purpose:** give every script a home and a set of rules, so the project stays tidy as it grows.
- **Systems:** folder layout, one Main script per side, [[Loader]], [[Net]], [[Config]], Server Authority on.
- **Depends on:** nothing.
- **Done when:** ✅ Play prints "Server ready" and "Client ready" with no errors from our code.
- **Obsidian:** [[Project Structure]], the script notes.

## Phase 1: Player Data & Saving ✅
- **Purpose:** everything about a player survives when they leave and come back.
- **Systems:** DataService (load on join, save on leave, auto-save), the save template, session locking, save versions, `User_<UserId>` keys.
- **Depends on:** Phase 0 ✅ · character save structure ✅ ([[Decisions]] D11).
- **Plan:** [[Player Data]] (✅ approved 2026-12-10, Components 1–5 done 2026-12-11; Completion Review done ([[Decisions]] TD17), place version 17; ✅ **Phase 1 closed by the user 2026-12-11**, [[Decisions]] TD18). Tests: [[Test Records]] · [[Test Suite]].
- **Done when:** a value survives leaving and rejoining · a simulated failed save wipes nothing · session locking holds across two servers.
  - ✅ A value survives leaving and rejoining: T2/D7 and R8 ([[Tests - Phase 1 Component 5]]).
  - ✅ A simulated failed save wipes nothing: T6/D10, L1a–c, E1.
  - ✅ Session locking holds across two servers: L5c, two live servers overlapping for 166 s (2026-12-11).
  - ✅ ~~**You need to:** turn on *Game Settings → Security → Enable Studio Access to API Services*.~~ Done 2026-12-10.
- **Obsidian:** [[Player Data]], script notes, test records in `Testing/`, [[Architecture]], [[Changelog]], [[Bugs]].

## Phase 2: Main Menu, Character Creation & Race Rolls
- **Purpose:** the first thing every player sees: create a character, roll a race, reroll, and have it saved. *(Current priority.)*
- **Systems:** main menu · the 13 races as data · a server-side roll using weights + pity, where the new race replaces the old · the free reroll and reroll counter · an odds table for every race · the race reveal with rarity colours · the Hero server announcement · basic placeholder racial looks.
  - *Not in this phase:* paid rerolls (Phase 8), and rerolls earned from levels or quests (Phases 3 and 7).
- **Depends on:** Phase 1 · rarity colours ✅ ([[Decisions]] D12) · Q22 (only the 1-slot start is needed) · pity placeholders ✅ N = 125, M = 500 (D13) · Hero announcement scope ✅ (D14).
- **Done when:** roll, reroll, leave and rejoin, and everything persists · a 100,000-roll test matches the odds · pity triggers at N and M · a client can't fake a roll.
- **Architecture review ✅ (2026-12-11):** **I3** decided as [[Decisions]] TD19 (`RaceService` owns race, rerolls and pity; changes go through `DataService.updateCharacter`) and **I4** as TD20 (CCL preferred if it passes a separate test, Humanoid fallback, no custom movement in Phase 2).
- **Plan:** [[Phase 2 Plan]] (💡 Component 1 drafted 2026-12-11, waiting for the user's approval).
- **Obsidian:** [[Races & Character Creation]] (build notes), [[Phase 2 Plan]], new `Systems/Main Menu`, script notes.

### Before Phase 3
- **CCL test ([[Decisions]] TD20):** in a separate throwaway place with Server Authority on: does CCL run in a published game, do health, death and respawning still work, plus a speed change and a simple dash. Needs its own short plan and approval. If it fails, use the standard Humanoid.

## Phase 3: Stats & Levelling
- **Purpose:** characters grow, with XP, levels and fixed stat growth.
- **Systems:** XP curve, levels, base stats · race stat tilts · non-combat race passives (e.g. Quick Learner) · rerolls earned at level milestones.
- **Depends on:** Phases 1 and 2.
- **Done when:** a test command gives XP, levels rise, stats with race bonuses are correct, and everything saves.
- **Obsidian:** new `Systems/Stats & Levelling`, Races note.

## Phase 4: Items, Inventory & Equipment
- **Purpose:** gear, the heart of progression.
- **Systems:** Item Database (as data) · Inventory (you can own items above your level) · 6 equipment slots with level checks · Pack Mule (Orc) and Ironclad (Dwarf) hooks.
- **Depends on:** Phases 1 and 3 · [[Design Questions]] Q10–Q14.
- **Done when:** you can't equip an item above your level, you can once you've levelled, stats change correctly, and everything saves.
- **Obsidian:** Items, Inventory and Equipment notes.

## Phase 5: Combat, Abilities & Racial Kits
- **Purpose:** fighting, and the races come fully alive.
- **Systems:** combat core under Server Authority · weapon abilities (building blocks, unlock offsets, padlocks, Signatures) · evasion · all racial skills, passives, drawbacks and milestones.
- **Depends on:** Phases 3 and 4 · #6–9 · R12 (racial skill key).
- **Done when:** on a training dummy, every ability and racial skill works with correct cooldowns, and a cheating client can't fake damage.
- **Obsidian:** Combat, Abilities and Evasion notes, Races (build notes).

## Phase 6: Monsters & Loot → 🎯 first playable test zone
- **Purpose:** the full loop: fight → drop → equip → level → saved.
- **Systems:** Monster AI · loot tables (personal loot, rule R14) · one small test zone.
- **Depends on:** Phases 4 and 5.
- **Done when:** the test zone is playable end to end · a mass test matches drop rates · the race 🧪 playtest checks are run.
- **Obsidian:** Monsters and Loot notes, Races (playtest results), [[Bugs]].

## Phase 7: Expanding the world
- **Purpose:** grow from a test zone into FRONTIER.
- **Systems:** bosses + contribution · parties · dungeon instances · quests (earned rerolls, Heroic Quests, Mesmerise) · NPCs, shops and crafting (Silver Tongue, Shadow Broker, Home Cook, Forager, Prospector) · world zones · day/night ([[Design Questions]] Q20) · HUD and compass ([[Design Questions]] Q19).
- **Depends on:** Phase 6.
- **Done when:** each system's own checklist passes (written when we plan it).
- **Obsidian:** one note per system.

## Phase 8: Monetisation & Launch Prep
- **Purpose:** get ready for real players.
- **Systems:** paid rerolls (singles and bundles, country check, odds and pity shown before buying, hidden in restricted countries) · login and weekly reroll rewards · final prices · data-deletion registration · maturity questionnaire.
- **Depends on:** Phase 2, plus a game worth paying for.
- **Done when:** Studio test purchases work, and the Player Emulator confirms the country rules.
- **Before launch (deferred from Phase 1, [[Decisions]] TD18):** turn off `Config.DEBUG` or make it Studio-only (M1) · decide on [[Bugs]] L7 / I5 (permanent storage errors retried) · check L11 on a live server before broader release.
- **Obsidian:** a Monetisation note.

---

## Where the race system lands
| Race piece | Phase |
|---|---|
| Race, rerolls and pity counter **saved** | 1 |
| Rolling, rerolling, odds, pity, reveal, basic looks | 2 |
| Stat tilts, Quick Learner, rerolls earned from levels | 3 |
| Pack Mule, Ironclad | 4 |
| Racial skills, passives, drawbacks, milestones | 5 |
| Gathering, merchant, quest and night perks | 7 |
| Paid rerolls | 8 |
