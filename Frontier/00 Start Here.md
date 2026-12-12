# 🚀 00 Start Here — Frontier

> **Claude: read this whole note before doing anything else in every chat.**

**Quick links:** [[Roadmap]] · [[Game Design Document]] · [[Decisions]] · [[Design Questions]] · [[Architecture]] · [[Test Records]] · [[Bugs]] · [[Changelog]] · [[Development Rules]] · [[Tools & Setup]]
**Folders:** [[Systems Index|Systems]] · [[Scripts Index|Scripts]] · [[Test Records|Testing]] · [[References Index|References]] · [[Assets Index|Assets]] · [[Archive Index|Archive]] · [[Inbox]]

---

## What the game is
*Short summary of Frontier. Full details in [[Game Design Document]].*

- **Name:** Frontier
- **Platform:** Roblox
- **Genre:** Traditional fantasy MMORPG (SAO-inspired atmosphere, original world)
- **One-line pitch:** Explore a huge living fantasy world, hunt specific monsters for their unique drops, level up into stronger gear, and team up for bosses.
- **Core loop:** Explore → Hunt → Gear up → Level up → Push into harder zones/dungeons/bosses
- **Studio place:** Frontier (placeId 118778212853006). Claude can edit it through the Roblox Studio MCP.

## What's done
*Finished features and systems. Link each to its note in [[Systems Index|Systems]].*

- [x] Obsidian vault set up (2026-12-10)
- [x] Roblox Studio connected to Claude (2026-12-10)
- [x] Vision written into [[Game Design Document]] (2026-12-10)
- [x] Build order confirmed and Phase 0 plan approved (2026-12-10): Server Authority ON, code lives in Studio
- [x] Foundation decisions D1–D5 made ([[Decisions]]) (2026-12-10): streamed overworld plus instanced dungeons, no classes, per-item abilities unlocked by level, fixed stat growth, personal loot, boss contribution by % of max HP (support actions can count later)
- [x] **Phase 0 built and tested** (2026-12-10): [[Project Structure]]. Folders, Loader, Net, Config, both Main scripts and the ReadyCheck test. Saved as place version 4.
- [x] **All 12 races designed** (2026-12-10). Races & rarity decided: 6 rarity tiers shared with gear, 12-race lineup, random race with rerolls, race benefit framework ([[Races & Character Creation]])
- [x] **Wraith designed and added as the 13th race**, the second Epic (2026-12-11, [[Decisions]] D8). Pity placeholders changed to N = 125, M = 500 (D13).
- [x] Phase 1 plan approved (2026-12-10) and Studio Access to API Services turned on (2026-12-10)
- [x] **Phase 1 Components 1–4 built and tested** (2026-12-10): save system, loading screen. Place version 10. See [[Player Data]] and [[Test Records]].
- [x] Vault reorganised (2026-12-10): [[Decisions]], [[Architecture]], [[Test Records]], Known limitations in [[Bugs]], [[Archive Index|Archive]].
- [x] Separate locked-save message built and tested (2026-12-10, [[Decisions]] TD11). Place version 11.
- [x] Review fixes L1–L2 built and tested (2026-12-10, [[Decisions]] TD15): lock released after a failed final save; save-upgrade crash caught. Place version 12. [[Tests - L1 L2 Review Fixes]].
- [x] Architecture review checklist added to [[Development Rules]] (2026-12-10).
- [x] Project backups set up (2026-12-11): Git + private GitHub repo `raventamayo1/Frontier`, committed and pushed at the end of every session. See [[Tools & Setup#Backups]].
- [x] Blender MCP connected, and first test model made and saved (2026-12-10): [[Iron Sword]] in `Assets/Weapons/IronSword.blend`, listed in [[Assets Index]].
- [x] **Phase 1 Component 5 built and tested** (2026-12-11, [[Decisions]] TD16): saved Studio-only [[Test Suite]] (52/52), manual checklist passed, and **two-server session locking proven** on live servers (L5c). Place version 16. [[Tests - Phase 1 Component 5]].
- [x] **Phase 1 (Player Data & Saving) complete** (closed by the user 2026-12-11, [[Decisions]] TD18): Completion Review passed with its fixes applied (TD17), place version 17, closure committed and pushed (`fbde51a`; the Component 5 docs were in `e32f08b`).
- [x] **Player experience brief recorded** (2026-12-11): [[Player Experience]] (journeys, character slots, creation, automatic race assignment, showcase, in-game menu), plus the [[UI Reference Library]] and 7 Main Menu and Loading Screen reference notes.
- [x] **Main Menu core design decided** (2026-12-11): MM-D1 to MM-D9 in [[Main Menu]]. Open questions remain; it's paused while the Loading Screen comes first.
- [x] **Loading Screen fully designed and reviewed** (2026-12-11): LS-D1 to LS-D34, the approved architecture review (R-D1 to R-D4), and the approved implementation plan with P-Q1 = B, no server changes ([[Loading Screen]], [[Loading Screen Plan]]).
- [x] **Loading Screen Stage A built, tested and formally accepted on 11 December 2026:** `ReplicatedFirst.LoadingScreen` with drawn stand-ins; DataController's placeholder removed; **no server script changed**. Regression 72/72. Live slow, failed and locked loads tested with the existing test tools. The user's manual checks passed: the TD10 kick box, Reduced Motion and the visual inspection. [[Tests - Loading Screen Stage A]]. Studio only; not published.

- [x] **Loading Screen Stage B design and candidate test** (2026-12-12):
  - LS-D35 to LS-D49 and [[UI Style]] UI-D1 to UI-D5 recorded.
  - Production plan P-B1 to P-B7 in [[Loading Screen Plan]].
  - Gemini draft and 2× candidate, with 3 new reference notes.
  - **P-B7 technical test completed and recorded as P-B8.** Gates 3 and 4 are not passed.

## What's next
*The next few things to work on, most important first.*

- [x] Phase 1: Component 5 **Completion Review** done (2026-12-11): PASS WITH CONDITIONS; fixes F1 and F3–F6 applied and tested ([[Decisions]] TD17)
- [x] Place version 17 (test code + comment fixes; approved, already saved by Team Create, checked 2026-12-11)
- [x] The user's approval to close Phase 1 (2026-12-11, [[Decisions]] TD18)
- [x] Access to the test experience "Frontier L5 Test" cleaned up (2026-12-11): Playtesters off, alt account removed, no collaborators left. The L5 test scripts and data are kept as evidence (removing them would need the user's approval).
- [x] Phase 2 **architecture review** done and approved (2026-12-11): I3 → [[Decisions]] TD19, I4 → TD20, plus rarity colours D12, pity rules and placeholders D13, Hero announcement scope D14.
- [ ] **Loading Screen Stage B (artwork): in progress (2026-12-12).**
  - Design decisions LS-D35 to LS-D49 are recorded, along with the shared [[UI Style]].
  - A Gemini scenery draft was made and its 2× upscale chosen as the **candidate** (P-B5, P-B6). The user uploaded it as a Restricted test image, granted only to FRONTIER.
  - The **P-B7 technical test is done (P-B8):** ✅ **Roblox stores the image at 1024 × 576**, so desktop screens show it noticeably softer than the source. The 21:9 spire and 4:3 castle-margin issues are confirmed.
  - **2×2 tile prototype done (P-B9, 2026-12-12):** each tile is stored at 1024 × 576 (2048 × 1152 together), **clearly sharper on desktop, seamless**, same framing.
  - ✅ **2×2 tiles adopted for the background plate** (the user, 2026-12-12). The sharpness question is settled.
  - ✅ **Master approved (gate 3)** and **the real tiled background is built into the loading screen** (P-B10): tested at 16:9, 21:9 and 4:3, regression 72/72. Tree and painted clouds stay in the background; locally made cloud wisps and mist give the motion.
  - ✅ **Cloud wisps and mist uploaded and added** (P-B11): drifting and blending, 171 fps, regression 72/72.
  - ✅ **Rune drawn locally, uploaded and built in** (P-B12): "Celestial Radiant", tested at four sizes, regression 72/72.
  - ✅ **Logo drawn locally, uploaded and built in** (P-B13): "Crest A3 Fine detail", tested at four sizes, regression 72/72. **All Stage B artwork is in.**

  The steps (from [[Loading Screen Plan]] §7):
  1. a master image, which the user approves;
  2. a test image for sharpness, uploaded only with permission;
  3. the 7 layers;
  4. the logo and the rune;
  5. the final upload, with permission.

  Then **LS Stage C** (tests with the real art) and **LS Stage D** (closure docs: TD22, the LoadingScreen script note, DataController archived, Architecture, Player Data, Player Experience journeys, Systems Index).
- [ ] **Open Loading Screen follow-ups** (listed in [[Loading Screen Plan]]):
  - **Stage B items:**
    - LT2 slow connection;
    - the logo readable at desktop and phone sizes;
    - image sharpness;
    - halos around cut-outs;
    - cloud and mist loops;
    - keeping art in the middle three-quarters of the width;
    - tuning the rune and timings;
  - **real-device:** LT10 performance;
  - **[[Bugs]] L4:** the kick box on a phone-sized screen, and the longer TD11 and lock-lost messages;
  - **L12:** the temporary development hand-off, to replace with LS-D23 when the Main Menu is built;
  - **L13:** stand-in visuals, replaced in Stage B;
  - **L14:** the stale DataService comment, to fix when a server change is allowed.
- [ ] **Then the [[Main Menu]]**: MM-Q1 to MM-Q12 (some already answered by the Loading Screen), then its architecture review and plan.
- [ ] **Phase 2 Component 1** (race data for 13 races, roll engine, safe save changes): ⚠️ **built and tested in Studio** (72/72 in the regression), but **not accepted, not documented and not committed**. Still a **separate pending decision** for the user. Also pending:
  - the proposed doc corrections for **automatic race assignment** (players never choose a race; not applied yet);
  - the possible Phase 2 restructure ([[Player Experience]] §10);
  - the ⚠️ free-reroll / delete-and-recreate exploit ([[Player Experience]] §8), which must be decided before planning the Creation screen's server side.
- [ ] Before Phase 3: the CCL test in a separate throwaway place (TD20). Not started; needs its own plan and approval.
- Deferred (TD18): F7 (Studio test tools) · M1 `Config.DEBUG` (before launch) · M3 duplicate Inbox (left as is) · I5/[[Bugs]] L7 · L11 live-server check (before broader release).

## Current focus
*What are we working on right now?*

- **Two kinds of "stage"** (set by the user 2026-12-12): the **project stages** are Stage C visual asset production · Stage D Main Menu and player experience design · Stage E implementation and integration · Stage F testing, polish and acceptance. The **Loading Screen's own build steps** are always written **"LS Stage A–D"** ([[Loading Screen Plan]] §7 naming note).

- **Phase 1 is complete** (closed 2026-12-11, [[Decisions]] TD18): all 5 components ([[Player Data]]) built and tested, all three Roadmap "done when" checks met, Completion Review fixes tested. The place is at version 17.
- **Phase 2:**
  - the architecture review is approved (TD19, TD20);
  - Component 1's code **exists in Studio but is not accepted** (see What's next);
  - the screens are being designed one at a time ([[Player Experience]] §9).
- **Current focus: the [[Loading Screen]].** Stage A was accepted on 11 December 2026. **Stage B (artwork) is in progress:** the candidate background was tested in Studio (P-B8: stored at 1024 × 576), and a 2×2 tiled version proved clearly sharper and seamless (P-B9). **2×2 tiles adopted** and the master approved (the user, 2026-12-12); **the real background is now in the loading screen** (P-B10). Cloud wisps and mist are in too (P-B11). The "zoom before gameplay" was traced to Studio's play window widening about 2.7 s after Play ([[Bugs]] L16; no code change, to recheck in a real-client playtest). ✅ **The rune is in**: "Celestial Radiant", drawn locally, uploaded and tested at 16:9, 21:9, 4:3 and phone sizes with its pulse and Reduced Motion (LS-D50, P-B12). ✅ **The logo is in**: "Crest A3 Fine detail", drawn locally, chosen in three rounds, uploaded and tested at 16:9, 21:9, 4:3 and phone sizes (LS-D51, P-B13). **All Stage B artwork is in.** **Final validation (P-B14) in progress:** font licence ✅ (GPL with font exception; our use is permitted); slow connection ✅ after a minimal approved fix ([[Bugs]] #3: late artwork now fades in fully and stays 1 s; normal Studio joins now end at about 3.4 s), regression 72/72. **Ready to close except two unverified checks** (a real phone, L16 in the normal client) that need the place published (the user's decision, TD21). **The phase is not closed yet.** Until the Main Menu exists, the game uses the temporary development hand-off ([[Bugs]] L12): the scenery fades away to reveal the game.
- **FRONTIER is private while it's being built** (set 2026-12-11, [[Decisions]] TD21; it had been Public). Only the owner can play: no collaborators, Playtesters off. The dashboard showed 2 visits in total at that point. Production `PlayerData` held 2 keys (267 bytes; counts only, contents not opened). Studio work only goes live when the place is published, so still don't publish unfinished Phase 2 work.
- **Test experience:** "Frontier L5 Test" (place 129105025370920, universe 10783826229) is a separate private copy used only for the two-server test. Since 2026-12-11 it has no collaborators and Playtesters is off, so only the owner can play it. It still holds the L5 evidence (test scripts, the `L5TestLog` store, test saves). Never confuse it with FRONTIER (place 118778212853006).

---

## 📏 Rules (Claude follows these in every chat)

### 1. Always read this note first
Read **00 Start Here** before doing anything else, so you know the current state of Frontier.

### 2. References — whenever I send an image, video or link
1. **Save it** into `Frontier/References/` — image/video files go in `Frontier/References/Media/`.
2. **Create a note for it** in `Frontier/References/`, using [[Reference Note Template]], and add it to the list in [[References Index]].
3. In that note:
   - **Describe** what's in it.
   - **Study** it and **break down how it would work in Roblox**: mechanics, UI, layout, style and scripting ideas.
   - **Research** anything you don't recognise — the game it's from, how a feature is usually built — and add what you find **with sources** (links).
   - Add a short **"Takeaways for Frontier"** section.
   - **Link** the note to any related notes in [[Systems Index|Systems]] (and link back from those system notes).

### 3. After every session
Update:
- **00 Start Here** — What's done, What's next, Current focus.
- [[Changelog]] — a dated entry of what changed.
- [[Bugs]] — new bugs found, bugs fixed.

Then **back up to GitHub** ✅ *(set by the user 2026-12-11; see [[Tools & Setup#Backups]])*:
1. **Review before committing:** run `git status` and look at every changed or new file. Check for **sensitive information** (passwords, API keys, tokens, cookies, personal details), **unexpected files** (anything that should be in `.gitignore`), and **unnecessarily large assets** (big images, videos or models).
2. **If anything looks suspicious, stop and ask the user before committing.**
3. **Commit** everything with a short summary, e.g. "Session 15: L1–L2 fixes".
4. **Push** to the private repo `raventamayo1/Frontier`, then confirm GitHub has the same commit as the local copy.

### 4. Keeping the vault tidy
- New system → note in `Systems/` from [[System Note Template]], listed in [[Systems Index]].
- New script → note in `Scripts/` from [[Script Note Template]], listed in [[Scripts Index]].
- Quick ideas go in [[Inbox]] first; sort them when there's time.
- Use `[[links]]` between related notes.
- Approved decision → a row in [[Decisions]] (only once the user approves; suggestions stay 💡 where they are).
- Finished component → a test record in `Testing/` and a Known limitations check in [[Bugs]] ([[Development Rules]] step 8).
- Deleted scripts or systems → move their note to `Archive/` instead of deleting it.

### 5. Development rules
Read and follow **[[Development Rules]]** in every chat. Obsidian is the source of truth. Every new component goes: explain → dependencies → proposal → risks → **wait for approval** → build in steps → test → report and update the docs.
