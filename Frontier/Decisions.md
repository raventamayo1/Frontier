# ✅ Decisions

Back to: [[00 Start Here]] · Related: [[Design Questions]] (still open) · [[Game Design Document]] · [[Roadmap]] · [[Development Rules]]

**Only decisions the user approved go here.** Suggestions (💡) and open questions (❓) stay in their own notes, clearly labelled.
- Each decision is written in full **once, here or in the linked note**. Other notes link to it instead of repeating it.
- To change a decision: discuss it first, then edit it here with the new date and note what it replaced. Never edit one silently.
- **Numbering:** `D` = game design decision · `TD` = technical or process decision · `R` = race decision (kept in [[Races & Character Creation]]) · `Q` = open question ([[Design Questions]]).

---

## Game design decisions (D)
*Moved word for word from the "Decided" table in [[Design Questions]] on 2026-12-10. Only the numbers gained a `D`.*

| #   | Decision | Date |
| --- | -------- | ---- |
| D1  | **World:** the overworld (towns, wilds) is **one seamless streamed place**, built in self-contained regions that can be split out later. **Dungeons and boss arenas are separate instanced places.** | 2026-12-10 |
| D2  | **No classes. Your weapon is your playstyle.** Weapon abilities **unlock as the player levels up**. | 2026-12-10 |
| D2b | **Abilities belong to the individual item.** A rare sword can have different or stronger skills than a basic sword of the same type. | 2026-12-10 |
| D2c | **Ability unlocks are offset from the item's level requirement.** Ability 1 unlocks at the equip level, and abilities 2 and 3 a set number of levels later (e.g. a level 20 sword: 20 / 25 / 30). Each item can override the default offsets. *(The default offsets +0 / +5 / +10 are still only a 💡 suggestion, see [[Design Questions]].)* | 2026-12-10 |
| D2d | **Locked abilities are shown, not hidden:** a greyed-out icon with a padlock and "Unlocks at Lv X". | 2026-12-10 |
| D2e | **Some weapons get a 4th "Signature" ability.** All boss-exclusive weapons have one, including low-level bosses, and the top rarity tier(s) can too. Every other weapon has 3. The Signature is a big, flashy move unique to that weapon, with a long cooldown (around 45–90s). It makes the weapon special without making it much stronger in normal fights. **It unlocks at the item's level +15** by default (a level 20 boss sword: 20 / 25 / 30 / 35), and items can override this. | 2026-12-10 |
| D3  | **Fixed stat growth per level.** Gear makes the real difference. (Stat points could come later.) | 2026-12-10 |
| D4  | **Personal loot.** Every qualifying player gets their own private roll. | 2026-12-10 |
| D5  | **Boss contribution = a minimum % of the boss's max HP dealt as damage**, tuned per boss. **Support actions (healing etc.) should be able to count in the future**, so the system must allow that. | 2026-12-10 |
| D6  | **One rarity system for races and equipment:** Common, Uncommon, Rare, Epic, Legendary, Mythical. | 2026-12-10 |
| D7  | **Random race at character creation.** You can reroll your starting race, earn more rerolls by playing, and buy rerolls with Robux. Odds, counts, pricing and balance are parked for later. Details: [[Races & Character Creation]]. *(Odds since decided in D9, economy structure in D10.)* | 2026-12-10 |
| D8  | **Initial race lineup (13):** Common: Human, Elf, Orc · Uncommon: Beastkin, Halfling, Dwarf · Rare: Dark Elf, Vampire · Epic: **Dragonkin, Wraith** · Legendary: Celestial, Demonkin · Mythical: Hero. No additions or removals without discussion. *History: the 2026-12-10 lineup had 12 races (Epic: Dragonkin only). **Wraith** was added as the second Epic race on 2026-12-11 after a full design discussion ([[Races & Character Creation#Wraith]]). Dryad was considered and kept as a reserved candidate for later, not added.* | 2026-12-10 (Wraith added 2026-12-11) |
| D9  | **Race roll odds:** Common 88.2134% · Uncommon 10% · Rare 1.3333% · Epic 0.3333% · Legendary 0.1% · Mythical 0.02%. Each race within a tier is equally likely. Details: [[Races & Character Creation]]. | 2026-12-10 |
| D10 | **Reroll economy:** 1 free reroll at creation · **the new race always replaces the old** (no keep-or-swap) · reroll anytime and keep progress · tiered pity capped at **Epic** (Legendary and Mythical never guaranteed) · earn rerolls from level milestones, quests and achievements, and login/weekly rewards · account-bound (no trading) · sold as singles + bundles · paid rerolls hidden in restricted countries. Numbers later. Details: [[Races & Character Creation]]. | 2026-12-10 |
| D11 | **Character save structure:** one save per Roblox account, split into **account-wide** info and a **list of characters**. Each character has its own race, rerolls, pity counter, level, XP, inventory and equipment. Rerolls and pity are **per character**, not shared. Every new character gets its own free reroll. Players start with **1 character slot**, and more slots can come in a future phase. Details: [[Player Data]]. | 2026-12-10 |

| D12 | **Rarity colours** (approved 2026-12-11, answers [[Design Questions]] Q10 / R10): Common grey `#B0B0B0` · Uncommon green `#4CAF50` · Rare blue `#3B82F6` · Epic purple `#A855F7` · Legendary gold `#F59E0B` · Mythical red `#EF4444`. Shared by races and gear. **The tier name is always shown in text as well**, never colour alone. | 2026-12-11 |
| D13 | **Pity rules and placeholder numbers** (approved 2026-12-11, details for D10): **N = 125** (Rare guarantee) and **M = 500** (Epic guarantee) are **temporary development placeholders, not launch values**. Roll normally first; only if the result is below the guaranteed tier and the counter has reached its limit, the result becomes **exactly that tier** (never Legendary or Mythical). Within that tier each race is equally likely (D9): a guaranteed Rare is Dark Elf or Vampire at 50% each, a guaranteed Epic is Dragonkin or Wraith at 50% each. A Rare-or-better result resets `rollsSinceRare`; an Epic-or-better result resets both counters. *History: first approved 2026-12-11 with N = 75 and M = 300 (a guaranteed Epic was always Dragonkin). Changed the same day to 125 / 500, so pity steps in for about 1 player in 10 instead of 1 in 4, and Wraith joined the Epic tier (D8).* | 2026-12-11 (numbers changed 2026-12-11) |
| D14 | **Hero announcement scope** (approved 2026-12-11): "A Hero has been born!" is shown **on the roller's server only** at first. Every-server announcements may come later (Phase 7 or 8) if wanted. | 2026-12-11 |

## Race decisions (R)
The race framework and every race's identity are recorded in full in **[[Races & Character Creation]]**, so they aren't repeated here:
- **§1 Confirmed decisions:** reroll economy table, roll odds table, rarity structure, and the race benefit framework **R1–R4, R2b, R2c, R4b-tier to R4g-tier, R4f, R13, R14**.
- **§5 Race-by-race identity:** all 13 races ✅ designed (the original 12 on 2026-12-10, Wraith on 2026-12-11). Items marked 💡 or 🟡 there are still suggestions or maybes.

---

## Technical and process decisions (T)
*Before 2026-12-10 these were spread across [[Project Structure]], [[Roadmap]], [[Player Data]], the [[Changelog]] and chat. The wording is kept as close as possible to the original; the source of each is linked.*

### Workflow and structure
| # | Decision | Date | Source |
|---|---|---|---|
| TD1 | **Server Authority ON from day one** (Workspace → AuthorityMode → Server). | 2026-12-10 | [[Project Structure]] §1A |
| TD2 | **Code lives inside Roblox Studio only.** No VS Code or Rojo. Studio's version history is the backup, and Obsidian holds the plans, decisions and notes. | 2026-12-10 | [[Project Structure]] §1B · [[Roadmap]] |
| TD3 | **Folder layout, code organisation (Services and Controllers, one Main script per side), naming rules and code style** as written in [[Project Structure]] §2–5. | 2026-12-10 | [[Project Structure]] |
| TD4 | **Build order: Phases 0–8** as in the [[Roadmap]]. UI is built alongside each system, not as a separate phase. | 2026-12-10 | [[Roadmap]] |
| TD5 | **One component at a time.** Explain it, wait for approval, build, test, report. Don't move into Phase 2 until Phase 1 has passed its tests **and** the user explicitly approves. | 2026-12-10 | User instruction (chat) · [[Development Rules]] |
| TD6 | **[[Development Rules]] adopted** as the standing rules for every chat. | 2026-12-10 | [[Development Rules]] |
| TD7 | **Don't install the community roblox-dev plugin.** Keep the current setup and architecture. From Phase 2 on (remotes, race rolls, combat, multiplayer), its security checklist may be *read* as a reference, without installing it. It must not change the save architecture, workflow or approved decisions. | 2026-12-10 | User instruction (chat) · [[Changelog]] |

### Player data and saving
| # | Decision | Date | Source |
|---|---|---|---|
| TD8 | **Phase 1 plan approved** as written in [[Player Data]] (scripts, saving and loading, protection, save versions, testing). The 💡 numbers in it (autosave 180 s, lock expiry ~10 min, lock wait ~30 s) were approved with the plan. | 2026-12-10 | [[Player Data]] |
| TD9 | **Studio tests use the separate `PlayerData_Studio` store only. Studio tests must never access or modify production player data (`PlayerData`).** Leftover test data may be cleared from `PlayerData_Studio` only. | 2026-12-10 | User instruction (chat) |
| TD10 | **Initial save loading failure:** prevent the player from entering the game and show **"We couldn't load your save. Your progress is safe. Please try rejoining."** Do not create temporary playable data, allow character creation, or risk overwriting existing player data. | 2026-12-10 | User instruction (chat) · [[Player Data]] |
| TD11 | **Save locked by another server during initial loading:** keep checking for the lock wait time (30 s, every 5 s). If it's still locked, the player is kept out with **its own message: "Your save is still open on another server. Please wait a minute and try rejoining."** Nothing is saved, and the other server's lock and the save are left untouched. ✅ **Implemented 2026-12-10** (place version 11, `LOCKED_MESSAGE`, tested: [[Tests - TD11 Locked Message]]). *History: until this decision, the approved plan (TD8) used the TD10 message here, as Claude had proposed "since that's the same risk". Changed by the user on 2026-12-10.* | 2026-12-10 (message changed 2026-12-10) | User instruction (chat) · [[Player Data]] |
| TD12 | **Session lock lost during gameplay:** this server stops saving that player immediately (it never writes again) and closes the session with **"Your save was opened somewhere else, so this session was closed to protect your progress. Please try rejoining."** The behaviour was in the approved plan (TD8); the wording was approved separately. | 2026-12-10 | [[Player Data]] · [[DataSettings]] |
| TD13 | **Unstorable data is refused immediately, without retries:** unsupported data types, Roblox Instances, invalid numbers (NaN and infinity), unsupported table keys and circular references. (Bug #2 fix.) | 2026-12-10 | User instruction (chat) · [[Bugs]] #2 |
| TD14 | **Loading status is a player attribute (`DataStatus`), not a RemoteEvent.** Approved with the Component 4 proposal. | 2026-12-10 | [[Player Data]] · [[DataController]] |
| TD15 | **Review fixes L1–L2:** after a failed final save (not `Ok` or `LockLost`) the server releases its own lock; a crash in the save upgrade is caught and handled like an unusable save (lock released, load-failed message, save untouched). Plus a Studio-only `simulateUpgradeCrash` test switch. | 2026-12-10 | User instruction (chat) · [[Bugs]] L1, L2 · [[Tests - L1 L2 Review Fixes]] |
| TD16 | **Component 5 architecture** (approved 2026-12-11): **(A)** the planned `DataDebugService` in `Services` (TD8) is **replaced** by Studio-only test hooks in DataService plus a `PlayerDataDebug` helper in `ServerStorage.DevTools`, so no debug service runs on live servers. **(B)** Two DataService test hooks: kick capture and a shorter test lock wait (Studio-only, guarded three ways). **(C)** Two-server L5: try two Studio windows, else a private test copy (done as L5c, a separate experience with two accounts). Extra conditions from the user: PlayerDataDebug's wipe works only on `PlayerData_Studio`; the runner reports failures clearly and cleans up even after a failure; L5 isn't complete without a genuine two-server test. **D12 exception (approved 2026-12-11):** only DataService uses SaveStore *in the game*; Studio-only test and debug tools in `ServerStorage` may also use it, for checks. (Earlier test D12 said "only DataService requires SaveStore".) | 2026-12-11 | User instruction (chat) · [[Test Suite]] · [[Tests - Phase 1 Component 5]] |
| TD17 | **Component 5 Completion Review decisions** (2026-12-11): **F1 fix:** the DataService tests back up the real `PlayerData_Studio` save to reserved slot −1099 before changing it and restore it exactly afterwards, even after failures. An existing backup is never overwritten, recovery of an interrupted run comes first, a lock this code didn't place is never released or forced (only an expired one is taken over), and the backup is deleted only after the restore is verified (design: [[Test Suite#Your Studio save is protected (F1)]]). **F2 accepted:** "fake a lock" isn't a `PlayerDataDebug` command; tests use `SaveStore.fakeOtherServerLock`. **F3–F6 fixed:** Architecture, three code comments, Test Suite note, test record gaps. **F7 deferred:** no expansion of the Studio-only tools for now. **F8 accepted:** [[Test Suite]] stays in `Testing/`. | 2026-12-11 | User instruction (chat) · [[Tests - Phase 1 Component 5]] §4 |
| TD18 | **Phase 1 closed** (2026-12-11): Phase 1, Player Data & Saving, is **complete** (place version 17). Decisions at closure: **L11 accepted** as a known limitation, with a live-server check still planned before broader release · **F7 deferred** · **M1** (`Config.DEBUG` on in the live game) deferred until before launch · **M3** (duplicate Inbox notes) left unchanged for now · **I3** (how systems may change a player's save) and **I4** (movement system) **must be decided in Phase 2's architecture review, before implementation** · **I5 / L7** (permanent storage errors retried) deferred. | 2026-12-11 | User instruction (chat) · [[Roadmap]] · [[Bugs]] |

### Phase 2 architecture (I3, I4)
| # | Decision | Date | Source |
|---|---|---|---|
| TD19 | **I3, how systems change a save** (approved 2026-12-11): **(A)** In Phase 2 one **`RaceService`** owns `race`, `rerolls` and `pity`. Stats and Inventory get their own owners in their phases. **(B)** Owners change a character only through **`DataService.updateCharacter(player, change)`**: copy the active character, run the change on the copy, check it with SaveTemplate's character rules, keep it only if it passes (otherwise the save is untouched and the reason is returned). **(C)** The change function **must never yield or pause**. **(D)** **Only the owning service writes its fields**; other systems ask the owner. The code-search test for this is **deferred until a second save-writing system exists**. **(E)** **Unknown races are rejected** under the existing strict loading rule (TD10: kept out, save never repaired by guessing); a valid race is empty or a race listed in D8. **(F)** Client-facing race and pity values are **player attributes** set by the owner after a successful change; the server never reads them back (as TD14). *Why:* today `getSave` hands out the live save, and one bad value would make every later save of that session "Invalid", silently losing the session's progress. | 2026-12-11 | User instruction (chat) · Phase 2 architecture review |
| TD20 | **I4, movement system** (approved 2026-12-11): **Roblox's Character Controller Library (CCL) is preferred, on condition that it passes a separate test**; the **standard Humanoid is the fallback**. **No custom movement in Phase 2** (the default character walks). The CCL test runs **before Phase 3**, in a **separate throwaway place with Server Authority on**, never in FRONTIER, and needs its own short plan and approval. *Checked 2026-12-11 (read-only):* FRONTIER's `StarterPlayer.LuaCharacterController` is `Default` (Roblox picks the controller; today that's the legacy Humanoid). | 2026-12-11 | User instruction (chat) · Phase 2 architecture review |

---

## How to add a decision
1. It must be **approved by the user** in chat. A suggestion stays 💡 in its own note until then.
2. Add a row with the next number, the date, and the source.
3. If it answers an open question, strike that question through in [[Design Questions]] and link here.
4. Mention it in the [[Changelog]].
