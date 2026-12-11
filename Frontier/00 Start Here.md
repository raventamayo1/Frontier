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
- [x] **Phase 1 (Player Data & Saving) complete** (closed by the user 2026-12-11, [[Decisions]] TD18): Completion Review passed with its fixes applied (TD17), place version 17, docs committed and pushed (`e32f08b`).

## What's next
*The next few things to work on, most important first.*

- [x] Phase 1: Component 5 **Completion Review** done (2026-12-11): PASS WITH CONDITIONS; fixes F1 and F3–F6 applied and tested ([[Decisions]] TD17)
- [x] Place version 17 (test code + comment fixes; approved, already saved by Team Create, checked 2026-12-11)
- [x] The user's approval to close Phase 1 (2026-12-11, [[Decisions]] TD18)
- [x] Access to the test experience "Frontier L5 Test" cleaned up (2026-12-11): Playtesters off, alt account removed, no collaborators left. The L5 test scripts and data are kept as evidence (removing them would need the user's approval).
- [x] Phase 2 **architecture review** done and approved (2026-12-11): I3 → [[Decisions]] TD19, I4 → TD20, plus rarity colours D12, pity rules and placeholders D13, Hero announcement scope D14.
- [ ] **Phase 2 Component 1** (race data for 13 races, roll engine, safe save changes): plan drafted in [[Phase 2 Plan]] (updated for Wraith and 125/500 on 2026-12-11), **waiting for the user's approval**. Its two questions are answered (2026-12-11): the first roll counts toward pity (D13), and FRONTIER is now private (TD21).
- [ ] Before Phase 3: the CCL test in a separate throwaway place (TD20). Not started; needs its own plan and approval.
- Deferred (TD18): F7 (Studio test tools) · M1 `Config.DEBUG` (before launch) · M3 duplicate Inbox (left as is) · I5/[[Bugs]] L7 · L11 live-server check (before broader release).

## Current focus
*What are we working on right now?*

- **Phase 1 is complete** (closed 2026-12-11, [[Decisions]] TD18): all 5 components ([[Player Data]]) built and tested, all three Roadmap "done when" checks met, Completion Review fixes tested. The place is at version 17.
- **Phase 2 has started with planning only** (2026-12-11): the architecture review is approved (TD19, TD20) and Component 1 is waiting for approval in [[Phase 2 Plan]]. No Phase 2 code exists yet.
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
