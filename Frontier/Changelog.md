# 📜 Changelog

Back to: [[00 Start Here]] · Related: [[Bugs]]

Newest entries at the top. One entry per work session.

---

## 2026-12-12 (session 30: Golden morning atmosphere built in)
### Added
- [[Loading Screen]] **LS-D52 "Golden morning" built** into `ReplicatedFirst.LoadingScreen` (the user approved): richer sky wisps and haze, four valley mist bands, a warm sun glow, and drifting light specks. Only existing images; the layout, logo, rune, loading logic and hand-off are unchanged. All values in one `ATMOSPHERE` settings table. Studio saved as **place version 34** (not published).
### Tested
- 16:9, very wide, tablet and phone; Reduced Motion; missing and late images; regression 72/72. See [[Tests - Loading Screen Stage B and Validation]].
### Not done
- Real-phone frame rate, which needs a publish (the user decides). Main Menu still on hold by the user.
### Accepted and paused
- The user watched Golden morning in Studio and **accepted it**.
- **FRONTIER paused by the user** at this point; see the pause note at the top of [[00 Start Here]].

## 2026-12-12 (session 29: Loading Screen final validation and closure)
### Fixed
- [[Bugs]] #3 (approved minimal fix): `ReplicatedFirst.LoadingScreen` waits until late artwork has faded in and stayed fully visible for 1 s (`ARTWORK_HOLD_SECONDS`); the 2.5 s minimum is unchanged. Normal Studio joins now end at about 3.4–3.5 s. Retested late, missing and normal loads, Reduced Motion, four aspect ratios; regression **72/72**.
- [[Bugs]] L16 resolved: no zoom in the normal Roblox client (the user), so it was Studio's play window.
### Tested
- **Font licence ✅:** Accanthis ADF Std is GPL v2+ with font exception; our logo use is permitted, commercial included, no attribution required.
- **Slow connection ✅** (after the fix) and **missing images ✅**.
- **Real phone ✅ and normal Roblox client ✅**, reported by the user after a private test publish.
### Published
- Saved Studio as **place version 33** (restore point), then **the user published a private test build**. FRONTIER stays private (TD21). The build includes Phase 2 Component 1's code, still not accepted.
### Closed
- **The Loading Screen phase is closed** (P-B14). LS Stage D docs: [[Decisions]] TD22, new [[LoadingScreen]] script note, [[DataController]] moved to the Archive, [[Architecture]], [[Player Data]], [[Player Experience]] journeys, [[Systems Index]], [[Scripts Index]], [[Test Records]] and [[Tests - Loading Screen Stage B and Validation]].
### Planned (not built)
- Scenery motion for a long stay on the menu assessed: fine as it is; two tweaks (mist breathing at two speeds, slightly stronger cloud wisps) **deferred to Main Menu development**, to be compared as visual variations ([[Main Menu]] To do). Loading Screen code unchanged.
### Not started
- The Main Menu and the Component 1 decision wait for the user.

## 2026-12-12 (session 28: the logo designed, built in and tested)
### Added
- [[Loading Screen]] **LS-D51**: the logo is drawn locally (changes P-B1's AI method), design "Crest A3 Fine detail", chosen by the user in three rounds: 5 concepts → Crest; 5 Crest variations → Classic; 3 refinements → Fine detail. Each round shown on a live Studio capture (Radiant visible) at actual size, 2× close-up and phone size.
- `Assets/LoadingScreen/Logo/`: `logo_concepts.py` (font lettering plus geometry; all details are settings), the upload file `FRONTIER LS Logo.png` (1024 × 342), comparison sheets in `Concepts/` (the per-design full-screen previews were left out; the script recreates them).
- The user uploaded the logo (Decal `125460870867349` → Image `125428080534356`, checked on screen).
- **`ReplicatedFirst.LoadingScreen` (Studio):** `ASSETS.Logo` and a `LOGO` settings table; the logo keeps its shape inside a 16:9-sized box, top edge fixed.
### Tested
- Live at 16:9, 21:9, 4:3 and phone: 46.7% of the width on 16:9 and 4:3, the same pixel size on 21:9, 38% on phone; top 5.8%; centred; matches the chosen preview. Regression **72/72**. Screenshots 16–19.
### Changed
- [[Loading Screen Plan]] P-B13, [[Assets Index]], [[00 Start Here]].
- [[Bugs]] L13 resolved: all stand-in visuals replaced.
### Not changed
- No server script. Nothing published. The font's licence text is still to be read before publishing (P-B13, ⚠️ UNVERIFIED).

## 2026-12-12 (session 27: the rune designed, built in and tested)
### Added
- [[Loading Screen]] **LS-D50**: the rune is drawn locally (changes LS-D34's AI method), design "Celestial Radiant", chosen by the user from 4 styles and then 3 refinements, each shown on a live Studio capture at the planned size and position.
- `Assets/LoadingScreen/Rune/`: `rune_variations.py` (all shapes are settings), the two upload files, comparison sheets.
- **`ReplicatedFirst.LoadingScreen` (Studio):** a `RUNE` settings table (size, position, glow colour, pulse values from LS-D46 to LS-D49), `ASSETS.Rune` and `ASSETS.RuneGlow`, and a separate rune pulse that starts after the fade-in.
- The user uploaded both rune images (Decal IDs, labels correct): Lines `73190711464370`, Glow `136011529938217`; both in `ASSETS`.
### Tested
- Live at 16:9, 21:9, 4:3 and phone: diamond 11% of the height, bottom at 90%, matches the chosen preview. Pulse: glow 40–100%, lines 88–100%, 1.5 s each way. Reduced Motion (forced in a Play-only copy): glow 70–100%, lines steady, 2.5 s. Regression **72/72**. Screenshots 10–15.
- Noted: on a phone the main lines are 1.5 points thick, slightly under LS-D48's "about 2"; left as is (design unchanged), to revisit with the logo.
### Changed
- [[Loading Screen Plan]] P-B12, [[Assets Index]], [[00 Start Here]].
- [[Bugs]] L13: only the logo is still a stand-in.
### Not changed
- No server script. Nothing published.

## 2026-12-12 (session 26: loading-screen zoom investigated)
### Investigated
- The zoom the user saw just before gameplay. A temporary per-frame probe (LocalScript in ReplicatedFirst, removed afterwards) showed Studio's game window widening from 1222 to 1506 px about 2.7 s after Play. The screen re-covers the wider window, so the picture grows by 23%.
- A test with loading held to 5 s (reverted at once) still showed the widening at 2.7 s, so it comes from Studio, not the hand-off.
- Ruled out: camera, FOV, `GuiInset`, UIScale, the fade and the removal. Recorded as [[Bugs]] L16.
- Decision (the user): no easing workaround; recheck L16 in a normal Roblox client during final validation.
### Not changed
- `ReplicatedFirst.LoadingScreen` is exactly as it was. No other system touched. Nothing published.

## 2026-12-12 (session 25: cloud wisps and mist added)
### Added
- [[Loading Screen Plan]] **P-B11**: the user uploaded both motion layers. The IDs sent were Decal IDs with the labels swapped; the Image IDs are Cloud wisps `88528086897544` and Mist `111902112227557`.
- **`ReplicatedFirst.LoadingScreen` (Studio):** both Image IDs in `ASSETS`; no other code change.
### Tested
- Isolated Play-only test first, then the live screen at 16:9, 21:9 and 4:3: blending, drift directions, mist breathing, 171 fps, all images loaded; regression **72/72**. Screenshots 4–9 in `Assets/LoadingScreen/Stage B screenshots/`.
### Changed
- [[Loading Screen]], [[Assets Index]], [[00 Start Here]].
### Not changed
- No server script. Nothing published.

## 2026-12-12 (session 24: master approved, real background built into the loading screen)
### Added
- ✅ **Gate 3 passed:** the 2× candidate is the approved master (the user), compromises accepted.
- [[Loading Screen Plan]] **P-B10**: tree and painted clouds stay in the background; drifting **cloud wisps** and **mist** made locally (`Assets/LoadingScreen/Motion layers/`, waiting for upload).
- **`ReplicatedFirst.LoadingScreen` (Studio):** the four background tiles replace the drawn scenery stand-ins; LS-D39 ultrawide trim (20% from the top); cloud and mist layers wired in, left out until their images exist. Loading and safety logic unchanged.
### Tested
- Play at 16:9 (HD 1080), 21:9 (2560 × 1080) and 4:3 (iPad 9th gen); regression **72/72**. Screenshots in `Assets/LoadingScreen/Stage B screenshots/`.
### Changed
- [[Loading Screen]] build status and to-do; [[Bugs]] L13 partly fixed; [[Assets Index]]; [[00 Start Here]].
### Not changed
- No server script. Nothing published.

## 2026-12-12 (session 23: 2×2 tiled background prototype)
### Added
- [[Loading Screen Plan]] **P-B9**: the 2×2 tile test. Four 1344 × 756 tiles (uploaded by the user, Restricted, FRONTIER granted) are each stored at **1024 × 576**, so the tiled background holds 2048 × 1152. It's **clearly sharper on desktop, seamless, and frames the same** as the single image at 16:9, 21:9 and 4:3.
- Tiles and test screenshots in `Assets/LoadingScreen/Tiles 2x2/`.
- ✅ **Decision (the user): P-B9 accepted; the background plate uses 2×2 tiles.** Settles P-B3 for the background.
- [[Assets Index]]: the four tiles, with their Image IDs.
### Changed
- [[Bugs]] L15: worked around by the 2×2 tiles.
- [[Loading Screen Plan]]: dated notes on P-B3, the gates and the risks pointing to P-B9.
### Not changed
- Play mode only; nothing saved into the place, production loading screen and scripts untouched. Nothing published.

## 2026-12-12 (session 22: Loading Screen Stage B design, scenery candidate and P-B7 technical test)
### Added
- [[Loading Screen]]:
  - **LS-D35 to LS-D49:** composition across screen shapes, calm areas, a generic castle, the guiding visual direction, ultrawide trimming, the logo's typography, emblem, colour and placement, the recurring star motif, and the rune's shape, gold, glow, size and pulse;
  - LS-D21 confirmed;
  - notes added to LS-D19 and LS-D34.
- [[UI Style]], a new system note with **UI-D1 to UI-D5**, listed in [[Systems Index]]. [[Main Menu]] now points to the shared visual direction.
- [[Loading Screen Plan]] §7:
  - the Stage B production plan, with P-B1 to P-B3 and approval gates 1–7;
  - **P-B4**, four scenery pieces;
  - **P-B5**, Gemini for the first scenery test;
  - **P-B6**, the 2× Digital Art upscale as the selected **candidate**, with the licence findings;
  - **P-B7**, the approved exception: a limited technical test before gate 3;
  - **P-B8**, the test results.
- 3 reference notes in `References/Main Menu & Character Slots/`, listed in [[References Index]]:
  - [[Ref - FRONTIER Gemini Background Draft 1]];
  - [[Ref - FRONTIER Background 2x Upscale Candidate]];
  - [[Ref - FRONTIER Background 3x Upscale Comparison]].
  - The user's three image files in `References/Media/` were left untouched.
- **Roblox asset**, uploaded by the user via Creator Dashboard: Image `76660760485218` (from Decal `97451288279689`), Restricted, with permission granted only to FRONTIER (confirmed by the user). An earlier upload (Decal `121273670011353`, Image `75232453006257`) exists but isn't used.
- **P-B7 test (Play mode only, nothing saved):**
  - ✅ the Restricted image loads in the unpublished place;
  - ✅ **Roblox stores it at 1024 × 576**, not 2688 × 1512;
  - ✅ `ImageRect` uses the stored pixels;
  - ✅ the 1:1 captures match a local 1024 resize;
  - desktop screens show it softer than the source; phones show no visible loss;
  - the 21:9 spire touches the top when centred, and the 4:3 castle margin is tight with the arches cut;
  - ⚠️ the texture-memory reading was inconclusive.
### Changed
- [[Loading Screen Plan]]: the ~230 MB layer estimate is marked as superseded by the P-B8 measurement. The gate notes point to P-B7 and P-B8. **Gates 3 and 4 are not passed.**
- [[Bugs]]: new known limitation **L15** (the 1024 px stored size).
- Pre-commit corrections: the outdated LS Stage B to-do in [[Loading Screen]]; P-B8 results added to [[Ref - FRONTIER Background 2x Upscale Candidate]]; dated notes after the old "UNVERIFIED 1024 px" and "gate-4 not started" lines in [[Loading Screen Plan]] (originals kept); links from [[Loading Screen]] and [[Main Menu]] to the new reference notes; project stages vs "LS Stage" naming explained in [[00 Start Here]]; the Phase 1 closure commit corrected to `fbde51a`.
### Not changed
- No script, saved Studio object, server script or place setting. Nothing published. The Device Simulator settings were restored to their starting state.

## 2026-12-11 (session 21: player experience, Main Menu and Loading Screen design, Loading Screen Stage A accepted)
### Added
- [[Player Experience]]: the user's brief, with each point labelled ✅ DECIDED, 🧭 DIRECTION or ❓ OPEN. It records the ⚠️ free-reroll / delete-and-recreate exploit as a high-priority open issue.
- [[UI Reference Library]] with 6 category folders. 7 reference notes in `References/Main Menu & Character Slots/` (6 menu screenshots and the FRONTIER loading screen concept), listed in [[References Index]]. The user's image files were left untouched.
- [[Main Menu]] spec: MM-D1 to MM-D9 decided, MM-Q1 to MM-Q12 open (MM-Q3, MM-Q4, MM-Q7, MM-Q8 and MM-Q9 answered or linked by Loading Screen decisions).
- [[Loading Screen]] spec:
  - LS-D1 to LS-D34, covering:
    - the bright layered remake of the concept, and the logo and rune based on it;
    - what "loading complete" means (images, game, save Ready, minimum time);
    - Roblox's kick box for failures;
    - the same scenery carrying on into the Main Menu;
    - silent for now;
    - replacing Roblox's default screen;
    - hiding Roblox's UI;
    - the same look on every device, and respecting Reduced Motion;
    - joining only;
    - AI-made art with a placeholder fallback, and the 7-layer plan.
  - The approved **architecture review**, with R-D1 to R-D4: a ReplicatedFirst exception, removing the DataController placeholder UI, a test image before upload (with permission), and the temporary development hand-off.
- [[Loading Screen Plan]]: approved with **P-Q1 = B, no server changes at all**, including how the screen reads `DataStatus`.
- **Loading Screen Stage A built in Studio** (not published):
  - **new** `ReplicatedFirst.LoadingScreen` (drawn stand-ins, motion, Reduced Motion, the four completion conditions, the `LoadingComplete` hand-over attribute, the temporary hand-off);
  - **removed** `Client.Controllers.DataController`;
  - **comment only** in `Client.Main`;
  - **no server script changed.**
- [[Tests - Loading Screen Stage A]]:
  - regression **72/72**;
  - live slow save, failed load (TD10) and locked save (TD11), using only the existing test bridge;
  - missing image, phone, tablet and wide desktop, respawn;
  - the user's manual checks: the TD10 kick box shows the exact message, Reduced Motion, and the visual inspection.
  - The Studio save was backed up and restored and verified; all test switches and temporary changes were reverted.
- **Stage A formally accepted by the user on 11 December 2026.** Stage B (artwork) is awaiting the user's authorisation.
### Changed
- The design order: the Loading Screen comes before the Main Menu (the user).
- [[Bugs]]:
  - L3 resolved (placeholder replaced, Stage A accepted);
  - L4 partly checked (desktop OK; phone size and the longer messages still open);
  - new L12 (temporary development hand-off, open until the Main Menu);
  - new L13 (stand-in visuals, Stage B);
  - new L14 (stale DataService comment, open until a server change is allowed).
- [[00 Start Here]].
### Not changed / still pending
- **Phase 2 Component 1** is built and tested in Studio, but **not accepted, documented or committed**: a separate decision. The proposed automatic-race doc corrections are not applied.
- No artwork generated, no Roblox uploads, nothing published. Not committed yet: waiting for the user.

---

## 2026-12-11 (session 20: Component 1 questions answered, FRONTIER made private)
### Changed
- **FRONTIER set to private** ([[Decisions]] TD21, the user's answer to [[Phase 2 Plan]] question 2). Before: game access **Public**, no limit. Claude switched Manage access to **Playtest** (Early testers only, Playtesters off) on the Creator Dashboard. Checked after a reload: **Game access: Private**, Audience reach: Private, **no collaborators**. The visit counter read 2 (it was 1 earlier the same day; who made the visit can't be seen and wasn't looked into).
- [[Decisions]] **D13**: every roll counts toward pity, including a new character's first roll (the user's answer to question 1).
- [[Phase 2 Plan]] (questions 1–2 marked answered, RR5 also checks the first roll, the public-access risk updated) · [[Races & Character Creation]] (pity line) · [[00 Start Here]]. Component 1 is still waiting for approval. No scripts or Studio changes; [[Bugs]] unchanged.

---

## 2026-12-11 (session 19: Wraith designed, pity placeholders raised)
### Added
- **Wraith**, the 13th race and second Epic, designed step by step with the user (10 decisions) and approved: living and spirit-touched (not undead) · **Unbound** stat tilt · **Soulbind** *(working name)* signature: one mark at a time, soul charges from damage (+1 on kill), spent by the transformation · **Grave Chill** 2nd trait · **Wraith Form** transformation (immune to slows, roots and stuns; part of damage ignores defence) · **Unanchored** drawback · milestones Deeper Well, **Grave Tide** *(working name)*, Last Breath · **Speaker for the Dead** · a pale, teal-glowing look with soul motes. All numbers subject to playtesting. Full entry in [[Races & Character Creation#Wraith]].
- **Dryad** considered and kept as a reserved candidate for later (not added).
### Changed
- [[Decisions]] **D8**: lineup 12 → 13 (Epic: Dragonkin, Wraith), with a history note · **D13**: development placeholders N = 75 → **125**, M = 300 → **500**; a guaranteed Epic is Dragonkin or Wraith, 50% each, with a history note · TD19 now says "a race listed in D8" instead of "one of the 12".
- D9 unchanged: each Epic race is now 0.1667% (1 in 600).
- [[Races & Character Creation]] (pity line, odds table, lineup, tracker, Wraith entry, Dryad note, to-do) · [[Game Design Document]] · [[Roadmap]] · [[Phase 2 Plan]] (13 races, pity tests at 124 / 499, Epic guarantee gives either race) · [[00 Start Here]]. [[Bugs]] unchanged. No scripts or Studio changes. Not committed yet: waiting for the user's review.

---

## 2026-12-11 (session 18: Phase 2 architecture review, decisions, Component 1 plan)
### Added
- **Decisions approved by the user:** TD19 (I3: `RaceService` owns race, rerolls and pity; changes only through `DataService.updateCharacter` with copy, check and keep; the change never yields; only owners write; code-search test deferred; unknown races rejected under the strict load rule; display values as player attributes) · TD20 (I4: CCL preferred if it passes a separate test before Phase 3, Humanoid fallback, no custom movement in Phase 2) · D12 (rarity colours, tier names always shown) · D13 (pity placeholders N = 75, M = 300; guarantees give exactly Rare or Epic, each race in the tier equally likely; reset rules) · D14 (Hero announcement on that server only at first).
- [[Phase 2 Plan]] with a 💡 draft of Component 1, waiting for approval.
### Checked (read-only, nothing changed)
- FRONTIER Studio settings: `StarterPlayer.LuaCharacterController = Default` (Roblox chooses; today the legacy Humanoid) · `Players.CharacterAutoLoads = false` · `Workspace.AuthorityMode = Server` · walk speed 16 · `StarterCharacterScripts` empty.
- FRONTIER dashboard: game access **Public**, 1 visit in total. Data Stores Manager: `PlayerData` **2 keys, 267 B**; `PlayerData_Studio` 1 key. Only counts were read: no entry opened, no key name listed.
### Changed
- [[Decisions]], [[Roadmap]] (Phase 2 dependencies met, CCL test before Phase 3), [[Architecture]] (approved-not-built section), [[Design Questions]] (Q10 colours), [[Races & Character Creation]] (pity rules, R10, Hero scope), [[Systems Index]], [[00 Start Here]]. No scripts or Studio changes. [[Bugs]] unchanged.

---

## 2026-12-11 (session 17: L5 test-copy access cleanup)
### Changed
- **Frontier L5 Test** (universe 10783826229) only. FRONTIER (place 118778212853006) was not touched.
  - **Before:** the alt account was a collaborator with "Playtest this experience" access. Manage access was in Playtest mode with Early testers (locked on) and **Playtesters on**.
  - Claude switched **Playtesters off** on the Creator Dashboard (Manage audience → Manage access) and saved. Checked after a page reload: still off, nothing else changed.
  - The user removed the alt account in Studio (Game Settings → Permissions), because the dashboard can't edit creator permissions. Checked: the Collaborators page shows **No Collaborators**.
- Kept as evidence: `L5TestDriver`, `L5Contender`, the `L5TestLog` store and the test saves.
- Updated [[00 Start Here]] and [[Tests - Phase 1 Component 5]]. No bug changes. Phase 2 not started.

---

## 2026-12-11 (session 16: Phase 1 Component 5, test suite + two-server L5)
### Added
- **Saved Studio-only test suite** ([[Test Suite]], [[Decisions]] TD16), in FRONTIER place version 16:
  - a runner (`RunUnitTest`) with safety checks: Studio, Play mode and `PlayerData_Studio` only;
  - 24 unit tests and 28 integration tests;
  - a disabled `UnitTestRunner` switch;
  - `PlayerDataDebug` command-bar helpers.
  - Final run 52/52. The first run's 4 failures were a test-timing bug in the test code, now fixed.
- **DataService test hooks** (Studio-only, guarded three ways): `captureKicks` and `setLockWaitTime`, plus `getTestSwitches`.
- **Manual checklist** passed (C15/S15, R8, D13, D15, E1, U1–U4), each step approved by the user. Two notes: D13 needed a repeat because an autosave interfered, and U2 has automated evidence only. [[Tests - Phase 1 Component 5]].
- **Two-server L5 test:**
  - Built a separate private experience, "Frontier L5 Test" (its own universe and storage), with test-only scripts.
  - **L5b** (one account, two devices) had no overlap, so it wasn't counted.
  - **L5c** (two accounts) overlapped for 166 s. The second server got `Locked` every time, the first kept saving `Ok`, and after the handoff the second loaded exactly level 143.
  - The evidence and test data are kept in the test experience.
### Changed
- [[Decisions]] TD16: the planned `DataDebugService` is replaced by the hooks and ServerStorage tools, and the **D12 exception** is recorded (Studio-only test/debug tools may use SaveStore).
- [[Player Data]], [[Roadmap]] (all three Phase 1 "done when" checks met), [[Test Records]], [[DataService]] note, [[Scripts Index]].
### Fixed
- [[Bugs]] L5 (two-server locking) and L6 (tests not saved) resolved. L8 updated: `activeJobs` is now used. L11 rechecked by E1.
### Completion Review (read-only), then approved fixes ([[Decisions]] TD17)
- **Verdict: PASS WITH CONDITIONS.** Findings F1–F8. The user chose: fix F1 and F3–F6, accept F2 and F8, defer F7.
- **F1, Studio save protection** (test code only): new `Helpers/SaveSnapshot` and `SaveSnapshot_Integration`; the DataService tests now back up and restore your Studio save instead of deleting it. SNAP1–SNAP7 passed 7/7 in Run mode on fake IDs only. The first full-suite attempt was cut off after X5 (it was run in the background); the backup held and was restored and verified. The re-run passed **21/21**, and the save was restored exactly with no lock. [[Tests - Phase 1 Component 5]] §4.
- **F3:** [[Architecture]] updated for Component 5. **F4:** three comment-only fixes (DataSettings, SaveStore, SaveStore_Integration), checked so no other line changed. **F5:** [[Test Suite]] corrected. **F6:** missing gaps added to the test record. **F2:** documented.
- **Place version 17:** the user approved saving. FRONTIER is a Team Create place, so Studio had already saved the changes; Save reported nothing unsaved and Studio shows version 17. Checked in Studio: the F1 scripts (189/183/390 lines) and the three comment fixes are present.
- Final Git review: three outdated lines fixed (Roadmap, Player Data) and the two Roblox account names in the test record replaced with "main account" / "alt account". Committed and pushed as `e32f08b`.
### Phase 1 closed ([[Decisions]] TD18)
- **Phase 1, Player Data & Saving, is complete**, approved by the user after a closure review (no genuine blockers).
- [[Bugs]] L11 accepted as a known limitation (live-server check still planned before broader release); L7 / I5 deferred.
- Deferred: F7, M1 (`Config.DEBUG`, before launch). M3 (duplicate Inbox) left unchanged.
- I3 and I4 must be decided in Phase 2's architecture review, before implementation ([[Roadmap]]).
- Updated [[Roadmap]], [[Player Data]], [[00 Start Here]], [[Bugs]], [[Decisions]]. Phase 2 not started. Not committed.

---

## 2026-12-11 (session 15: project health audit + Git backups)
### Added
- **Project health audit** (no changes made): no critical issues. The top finding, I1 (no backup of the vault or Blender files), is now fixed. Other findings (I2–I5, M1–M6) are waiting for the user's decision.
- **Git + private GitHub backup** (approved by the user):
  - The project folder is now a git repository, connected to the private repo `raventamayo1/Frontier`. Nothing was moved.
  - A `.gitignore` leaves out Obsidian's window layout, Blender `.blend1` backups, temporary files and sensitive file types.
  - Commits use the GitHub noreply email.
  - The first snapshot (55 files, commit `b920d9b`) was checked for secrets, then pushed and verified against GitHub.
- [[00 Start Here]] Rule 3: a new end-of-session step to review changes (sensitive information, unexpected files, large assets; ask before committing anything suspicious), then commit, push and verify.
- [[Tools & Setup]]: a new **Backups** section with what's backed up and how to restore.

---

## 2026-12-10 (session 14: architecture review rule + L1–L2 review)
### Changed
- [[Development Rules]]: added the **architecture review** as a required part of workflow steps 2–5 before any new system or major component (7 questions plus a simplest-reliable recommendation). Set by the user. The existing workflow is unchanged.
### Fixed
- [[Bugs]] L1–L2, approved by the user ([[Decisions]] TD15), in [[DataService]] only:
  - **L1:** after a final save that isn't `Ok` or `LockLost`, the server releases its own lock, so the player can rejoin straight away.
  - **L2:** `SaveMigrations.upgrade` runs in `pcall`; a crash is handled like an unusable save (lock released, load-failed message, save untouched).
  - **Test switch:** a Studio-only `simulateUpgradeCrash`, guarded three ways.
- Tested on `PlayerData_Studio` only: L1a–L1d, L2a–L2b and a full regression, all passed ([[Tests - L1 L2 Review Fixes]]). Test save deleted afterwards. Saved as **place version 12**.
- Updated [[DataService]], [[SaveMigrations]], [[Player Data]], [[Bugs]], [[Decisions]], [[Test Records]] and [[00 Start Here]].
- [[Development Rules]]: added the **completion review** as a required part of steps 7–8 (7 checks, a 5-part report, never start the next component automatically). Set by the user.
- Completion review of the L1–L2 fixes: all 7 checks passed. Extra test E1 (shutdown while storage fails) showed Studio ends the server before the release is reached. Logged as [[Bugs]] L11. The leftover Studio test save was deleted afterwards, in a playtest the user started by hand; `PlayerData_Studio` is clean.

---

## 2026-12-10 (session 13: Blender connection fixed + first test asset)
### Changed
- Blender MCP now connected: the project `blender` server talks to Blender 5.3 on localhost:9876. Found a conflict: the Claude desktop **Blender Lab** extension (`mcp__Blender__*` tools) also uses port 9876 but a different protocol, so its calls hang (300 s timeout). Use the project `mcp__blender__*` tools; disable the extension or move it to another port to stop the conflict.
### Added
- First Blender test asset: low-poly iron sword (45 faces) in the Blender scene, collection `IronSword` (blade, crossguard, grip, pommel under an `IronSword` empty), materials `DarkIron` (lightened to grey 0.24, roughness 0.38 so it reads as iron) and `BrownLeather`. Not exported yet.
- **Saved** the sword as `Assets/Weapons/IronSword.blend` (new project folder outside the notes, chosen by the user). Geometry and materials checked unchanged after saving.
- New notes: [[Assets Index]] (where asset files and notes go) and [[Iron Sword]]. Linked from [[00 Start Here]].

---

## 2026-12-10 (session 12: Blender MCP setup)
### Changed
- Added the Blender MCP server to Claude Code for this project (`uvx --python 3.12 blender-mcp`). Installed Python 3.12 for uv from the user's terminal. The server starts, but Blender's add-on server isn't running yet, so it isn't connected. Details and findings (package rename, telemetry) in [[Tools & Setup]].

---

## 2026-12-10 (session 11: tools note)
### Added
- [[Tools & Setup]]: what is connected to Claude (Roblox Studio MCP, Ponytail), what was declined (roblox-dev), and **Blender MCP**: setup steps and cautions, marked ⏳ not installed yet. Linked from [[00 Start Here]].

---

## 2026-12-10 (session 10: TD11 built)
### Changed
- **Built [[Decisions]] TD11 in Studio.** [[DataSettings]] has a new `LOCKED_MESSAGE` ("Your save is still open on another server. Please wait a minute and try rejoining."), and [[DataService]] uses it only when the initial load result is `Locked`. The load-failed and lock-lost messages, the 30 s lock wait and every other setting are unchanged.
- Tested all three failure scenarios plus a regression run, on `PlayerData_Studio` only: [[Tests - TD11 Locked Message]]. Test save deleted afterwards. Saved as place version 11.
- Updated [[Player Data]], [[DataSettings]], [[DataService]], [[Architecture]], [[Decisions]], [[Test Records]] and [[00 Start Here]].
### Fixed
- [[Bugs]] L10 (the game showed the load-failed message for a locked save): resolved.

---

## 2026-12-10 (session 9: locked-save message)
### Changed
- **New decision ([[Decisions]] TD11):** a save locked by another server during initial loading now has its **own message**: "Your save is still open on another server. Please wait a minute and try rejoining." Before this, the plan used the load-failed message for this case. The load-failure and lock-loss messages are unchanged.
- Updated [[Player Data]] (Failure scenarios table and case 2), [[DataSettings]], [[DataService]], [[Architecture]] and [[Test Records]].
- **Documentation only.** The game still shows the load-failed message in this case, logged as [[Bugs]] L10 until the code change is approved.

---

## 2026-12-10 (session 8: vault reorganisation)
### Added
- [[Decisions]]: every approved decision in one place. Design decisions D1–D11 moved word for word from [[Design Questions]]. Technical and process decisions TD1–TD14 collected from [[Project Structure]], [[Roadmap]], [[Player Data]], this Changelog and chat. Race decisions stay in [[Races & Character Creation]].
- [[Architecture]]: how the scripts connect, how the server and players talk, and which parts are Studio-only. Checked read-only against Studio.
- `Testing/`: [[Test Records]] plus one record per component (Phase 0, Phase 1 Components 1–4), built from the recorded test outputs. Missing details are marked unrecorded.
- [[Bugs]] → **Known limitations** L1–L9 (including review fixes L1–L2).
- `Archive/` with an [[Archive Index]]; [[Inbox]] (it was linked but missing); [[Test Record Template]].
### Changed
- Renamed **Game Idea → [[Game Design Document]]** and updated every link.
- Open questions are now **Q** numbers and decisions **D** / **TD** numbers (same numbers as before).
- [[Player Data]]: the plan is marked approved, and a new **Failure scenarios** section keeps the three cases separate: initial load failure, save locked at join, and lock lost during play. Each has its own approved behaviour and exact message. Stale lines were annotated, not deleted.
- Updated the Script and System templates, all script notes (depends on / used by, tests, limitations), [[Development Rules]] (step 8 component record), [[00 Start Here]], [[Roadmap]], [[Project Structure]], [[Net]], [[Scripts Index]] and [[Systems Index]].
- Moved [[ReadyCheck]] to the Archive.
### Fixed
- The broken `[[Inbox]]` link, a duplicate phase table in Systems Index, and race odds repeated in several notes.
- Nothing in Roblox Studio, the scripts or any DataStore was changed.

---

## 2026-12-10 (session 7: Phase 1 build)
### Added
- **Phase 1 approved and started.** Component 1 built in Studio: [[TableUtil]], [[DataSettings]], [[SaveTemplate]] and [[SaveMigrations]] (new folder `ServerScriptService.Server.Data`). 14/14 checks passed. Saved as place version 5.
- **Component 2: [[SaveStore]]** built. It loads, saves and releases with a session lock, retries, a per-player queue, a storability check, and Studio-only test tools. Tests: 19/19 SaveStore, 18/18 bad-data, 15/15 Component 1. Studio only ever used `PlayerData_Studio`. Saved as place version 7.
- **Component 3: [[DataService]] + [[SpawnService]]** built. Join/leave/autosave (180 s, staggered)/shutdown saving, kept-out handling, lock-loss handling, character creation with the 1-slot limit, and a spawn gate (avatars appear only once data is ready). Includes a Studio-only test bridge. 33/33 checks over 5 playtest sessions, plus 14/14 Component 1 regression. Saved as place version 8.
- Component 3 **approved**. Lock-loss message wording approved: "Your save was opened somewhere else, so this session was closed to protect your progress. Please try rejoining." Cleared the leftover test save from `PlayerData_Studio` only.
- Checked the community **roblox-dev** plugin and decided **not to install it**: it assumes Rojo and files on disk, pushes multi-file output that conflicts with Ponytail and our one-component-at-a-time workflow, and its save advice differs from our tested design. We keep using Roblox's official Studio skills.
- **Component 4:** DataService now sets a `DataStatus` player attribute (Loading → Ready), and the new [[DataController]] shows "Loading your save..." until Ready. Removed the Phase 0 ReadyCheck test and its `ClientReady` remote. Tests U1–U5 and regression R0–R8 passed. The Studio test save was cleared afterwards. Saved as place version 10.
- Added [[Development Rules]] (set by the user): Obsidian as the source of truth, the 8-step build-and-approve workflow, Roblox standards, testing, communication and long-term quality. Linked from 00 Start Here (Rule 5) and CLAUDE.md so every chat reads it.
### Fixed
- A save containing a broken character crashed the upgrade instead of being refused. It is now checked before anything is filled in. Found by the component tests, before any real save existed.
- **Bug #2:** SaveStore retried unstorable data (e.g. a Part) 5 times instead of refusing it. Added a full storability check, so bad data is now refused instantly and the existing save is untouched. See [[Bugs]].

---

## 2026-12-10 (session 6: roadmap review)
### Added
- [[Roadmap]] note: phases 0–8, each with its purpose, systems, dependencies, testing and Obsidian notes, plus where each part of the race system lands.
### Changed
- **Approved a new phase order:** a new **Phase 2: Main Menu, Character Creation & Race Rolls** (the current priority), Stats & Levelling moved to Phase 3, and a new **Phase 8: Monetisation & Launch Prep**. The other phases shifted down one number. Updated [[Systems Index]] and [[00 Start Here]].
- Removed keep-or-swap from rerolls: the new race always replaces the old one.
- **Decided the character save structure** ([[Decisions]] D11): one save per account, split into account-wide info and a list of characters. Each character has its own race, rerolls, pity, level, XP, inventory and equipment. Rerolls and pity are per character, every new character gets its own free reroll, and players start with 1 slot. Slot counts, unlocks and shared rewards are still open ([[Design Questions]] Q22).
- Added [[Player Data]] with the confirmed save architecture and the **Phase 1 plan** (📝 awaiting approval).
- Decided: **if a save can't load, the player is kept out of the game** with the message "We couldn't load your save. Your progress is safe. Please try rejoining." No temporary data, no character creation, nothing saved.

---

## 2026-12-10 (session 5: races & rarity design)
### Added
- [[Races & Character Creation]] note: confirmed character creation (random race, rerolls: free, earned, Robux), rarity tiers, the 12-race lineup, Roblox paid-random-item rules, Claude's race benefit ideas, and a race-by-race tracker.
### Changed
- Recorded decisions 6–8 in [[Design Questions]] (rarity tiers, character creation, race lineup), and updated [[Game Design Document]] and [[Systems Index]].
- Decided **Human**: an even stat bonus, Quick Learner (XP), the Rally skill, milestones (longer Rally, then Resilient, then Rally heals), Silver Tongue (merchant prices), and the most appearance customisation.
- Decided **Elf**: an Agile stat bonus (movement and attack speed), Fleet-footed (faster dodge), the Wind Step dash, milestones (longer Wind Step, then Counterstep, then 2 charges), Forager, and a graceful nature-toned look.
- Decided **Orc**: a Sturdy stat bonus (HP and defence), Bloodrage, War Cry, milestones (longer War Cry, then Unstoppable, then Last Stand), Pack Mule, and a big tusked look. All three Commons are now done.
- Decided the **Uncommon tier rule**: a 2nd passive trait from Lv 1.
- Decided **Beastkin**: Predator crit stats, Scent of Blood plus Battle Hunger, Pounce, milestones (longer Pounce, then Rend bleed, then Pounce resets on kill), and a choice of animal look. The Tracker perk is the leading option, waiting on the HUD decision (new [[Design Questions]] Q19: minimap vs compass).
- Decided **Halfling**: Lucky (a chance to avoid hits), Small Target plus Hearty, Dust in the Eyes, milestones (wider Dust, then Lucky Streak, then blinded enemies take extra damage), Home Cook, and a small, cosy look with a normal hitbox. Added two possible general rules to discuss: R13 (race size is cosmetic only) and R14 (no race affects loot).
- Decided **Dwarf**: Ironclad (more from armour), Deep Delver plus Stout, Stoneform, milestones (longer Stoneform, then Grudge, then Shatter), Prospector, and a stocky, braided, runic look. All three Uncommons are now done.
- Decided the **Rare tier rule**: a signature mechanic plus one clear drawback.
- Decided **Dark Elf**: Arcane (faster weapon cooldowns), Ambush plus Darkvision, Shadowmeld stealth (≤3s hard cap, breaks on attacking or taking damage, no interacting while hidden), the Frail drawback, Arcane Assassin milestones, Shadow Broker, and a dusky look with shadow wisps.
- Decided **Vampire**: Predatory (damage), Bloodthirst lifesteal (signature) plus Creature of the Night, Blood Drain, the Blood-bound drawback (weaker outside healing), Overcome the Curse milestones (stronger Blood Drain, then Mist Step, then the drawback halved), Mesmerise, and a pale gothic look with crimson mist. Both Rares are now done. Added [[Design Questions]] Q20 (day/night cycle).
- Decided the **Epic tier rule**: the racial skill is a transformation.
- Decided **Dragonkin**: Dragonblood (damage and HP), Dragon Scales plus Fire-blooded, the Draconic Ascension transformation, the Heavy drawback, Ascendant milestones (longer Ascension, then Dragon's Breath in form, then no Heavy while transformed), Glide, and a scaled, horned look with folded wings.
- Reviewed **Vampire** (no changes) and logged two playtest checks: area-of-effect lifesteal, and its strength compared with Dark Elf.
- Decided the **Legendary tier rule** (an aura plus a heavier drawback), and that Celestial and Demonkin are a **mirrored pair**.
- Decided **Celestial**: Divine (HP and healing done), the Halo aura (damage reduction only, no healing, to protect Vampire's identity) plus Holy Light, Sanctuary, Gentle Hand (~−5% damage, softened from −10%), Guardian milestones, Lightbringer, and a radiant look with a halo and wings of light. Logged a playtest check on damage-reduction stacking.
- Decided **Demonkin** as Celestial's mirror: Infernal (damage and damage over time), the Dread aura (enemies take more damage) plus Soul Harvest, Hellgate, Reckless (~+5% damage taken), Tormentor milestones, Intimidating, and a horned, ember-cracked look with smoke wings. Logged a playtest check on vulnerability stacking. Both Legendaries are now done.
- Decided the **Mythical tier rule** (a one-of-a-kind mechanic plus a drawback, power at the top of the cap) and **Hero**: Champion stats, Rise to the Challenge plus Undaunted, Heroic Stand, Burden of Destiny, Unbreakable milestones plus a boss boost at Lv 50, Heroic Quests, an ordinary look with a golden glint, a server announcement and NPC recognition (name colour maybe). Added [[Design Questions]] Q21 (names, titles, leaderboards).
- 🎉 **All 12 races are designed.** Updated [[Game Design Document]].
- Decided the general race rules **R13** (every race has the same hitbox, so size is cosmetic only) and **R14** (no race ever affects monster loot or gold; gathering perks are allowed).
- Decided the **race roll odds** (R6): Common 88.2134% · Uncommon 10% · Rare 1.3333% · Epic 0.3333% · Legendary 0.1% · Mythical 0.02%, equal within a tier. Hero was lowered from your proposed 0.04% to 0.02% so it stands apart from each Legendary race. Recorded as [[Decisions]] D9.
- Decided the **reroll economy** (R7–R9, [[Decisions]] D10): 1 free reroll, keep-or-swap (later changed: the new race always replaces the old), reroll anytime and keep progress, tiered pity capped at Epic (Legendary and Mythical stay pure luck), earned from level milestones, quests and achievements, and login/weekly rewards, account-bound, singles + bundles, paid rerolls hidden in restricted countries. The numbers are still parked. Added Design Questions #22 (multiple characters).
- Decided the race benefit framework: a small capped power edge; stat tilts + passives + a racial skill for every race + non-combat perks and looks; no weapon affinity; drawbacks mainly from Rare up; perks unlock at milestone levels.

---

## 2026-12-10 (session 4: Phase 0 build)
### Added
- **Phase 0 built in Studio** ([[Project Structure]]):
  - Folders: `ReplicatedStorage.Shared` (Data, Simulation, Inputs, Util), `ServerScriptService.Server.Services`, `StarterPlayerScripts.Client.Controllers`, and `ServerStorage` (Monsters, LootTables, BossArenas).
  - Scripts: [[Server Main]], [[Client Main]], [[Loader]], [[Net]], [[Config]], [[ReadyCheck]] (test).
- Script notes for all of the above, listed in [[Scripts Index]].
### Changed
- Checked that Server Authority is on (AuthorityMode = Server, StreamingEnabled = true).
- Saved the place to Roblox (version 4).
### Fixed
- Nothing. Logged one low-priority Output warning that isn't from our code ([[Bugs]] #1).

---

## 2026-12-10 (session 3: foundation decisions)
### Changed
- Made foundation decisions 1–5 and recorded them in [[Design Questions]] (Decided table) and [[Game Design Document]].
- Decided the ability unlock rule: unlock levels are offset from the item's level requirement and can be overridden per item, and locked abilities are shown with a padlock. The default offsets (+0 / +5 / +10) are only a suggestion.
- Planned and approved **Phase 0** in [[Project Structure]]: Server Authority ON from day one, code lives inside Studio, Services/Controllers layout, naming rules, code style.
- Confirmed the **build order** (foundation first, in phases 0–5) in [[Systems Index]].
- Added the **Signature (4th) ability** for boss-exclusive and top-rarity weapons: a long cooldown, unlocks at the item's level +15.

---

## 2026-12-10 (session 2: vision)
### Added
- Filled in [[Game Design Document]] with the full FRONTIER vision, labelled ✅ confirmed / 💡 suggestion / ❓ open.
- Created [[Design Questions]]: 18 open decisions, each with a suggestion.
- Added a suggested system build order to [[Systems Index]].
- Checked that Claude can read the Studio place (it's still the default Baseplate template). Nothing was changed in Studio.

---

## 2026-12-10
### Added
- Set up the Frontier Obsidian vault: [[00 Start Here]], [[Game Design Document]], [[Bugs]], [[Changelog]], [[Systems Index|Systems]], [[Scripts Index|Scripts]], [[References Index|References]], [[Inbox]] and templates.
- Connected the Roblox Studio MCP server (`Roblox_Studio`) to Claude Code for this project, so Claude can work with Studio directly.

### Changed
- 

### Fixed
- 

---

## Template (copy this for new entries)
```
## YYYY-MM-DD
### Added
- 
### Changed
- 
### Fixed
- 
```
