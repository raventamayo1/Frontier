# 🐞 Bugs

Back to: [[00 Start Here]] · Related: [[Changelog]] · [[Scripts Index|Scripts]] · [[Test Records]]

Bugs (things broken) and **Known limitations** (gaps, shortcuts and unchecked areas) are both tracked here.

When a bug is fixed, move it to **Fixed** and mention it in the [[Changelog]].

## Open
| # | Bug | Where (system / script) | Steps to reproduce | Priority | Found |
|---|-----|-------------------------|--------------------|----------|-------|
| 1 | Output shows `ContentId: rbxassetid://203785492 failed due to: Asset type does not match requested type` (3×) on Play | **Not our code**: no FRONTIER script mentions this ID. Probably a built-in Roblox or template asset. | Press Play, check Output | 🟢 Low | 2026-12-10 |

## In progress
| # | Bug | Notes |
|---|-----|-------|
|   |     |       |

## Fixed
| # | Bug | Fix | Fixed on |
|---|-----|-----|----------|
| 2 | [[SaveStore]] didn't catch unstorable data (e.g. a Part): it retried 5× (~16 s) and reported "Failed" instead of refusing | Added a full storability check before any request is sent: Instances and other Roblox types, functions, NaN, ±infinity, invalid UTF-8, bad keys, lists with gaps or mixed keys, circular references and metatables are all refused instantly with "Invalid". 18 checks passed. | 2026-12-10 |

## Known limitations
*Not bugs: things that work as built but have a known gap, a shortcut, or an unchecked area. Each one says what would fix it, and whether that's approved.*

| # | Limitation | Where | Fix / plan | Status | Found |
|---|---|---|---|---|---|
| L1 | **A failed final save leaves the session lock** (when it fails, or is refused as `Invalid`, but isn't `LockLost`), so that player can't rejoin for up to 10 minutes. | [[DataService]] | After a final save that isn't `Ok` or `LockLost`, DataService releases the lock (only its own). If storage is still down, the release fails too and the lock expires as before. ([[Tests - L1 L2 Review Fixes]]) | ✅ Resolved 2026-12-10 (place version 12) | 2026-12-10 |
| L2 | **A crash inside `SaveMigrations.upgrade` isn't caught**, so the player would be stuck on "Loading your save…". | [[DataService]] | The upgrade runs in `pcall`; a crash releases the lock, shows the load-failed message and leaves the save untouched. Studio-only test switch `simulateUpgradeCrash`. ([[Tests - L1 L2 Review Fixes]]) | ✅ Resolved 2026-12-10 (place version 12) | 2026-12-10 |
| L3 | The loading screen is a plain placeholder (fixed colours, no StyleSheet). Marked `shortcut:` in the code. | [[DataController]] | ✏️ *2026-12-11:* replaced by the new [[Loading Screen]] (`ReplicatedFirst.LoadingScreen`, Stage A); DataController removed (R-D2). Its own stand-in visuals are tracked as L13. | ✅ Resolved 2026-12-11 (Stage A, accepted 11 December 2026) | 2026-12-10 |
| L4 | How Roblox's kick box shows the long messages on a phone screen hasn't been checked. | Kick messages ([[DataSettings]]) | Check with the Device Simulator. ✏️ *2026-12-11 (user, [[Tests - Loading Screen Stage A]] LT4c):* **checked in Studio on the desktop view.** Roblox's box shows the title "Disconnected", the line "You have been kicked by this experience or its moderators.", and the **exact TD10 message, clearly visible**, over the loading screen. **Still not checked:** a phone-sized screen (Device Simulator or a real phone), and the TD11 and lock-lost messages, which are longer. | 🟡 Partly checked (desktop OK; phone not yet) | 2026-12-10 |
| L5 | Session locking has only been tested with a simulated "other server", not two real servers. | [[SaveStore]] | **L5c (2026-12-11):** two accounts on two live servers of the separate test experience "Frontier L5 Test", overlapping for 166 s. Server B got `Locked` 5/5 with no data while A saved 59× `Ok` (no `LockLost`); after A's final save B loaded exactly A's last level (143) and released its own lock. An earlier one-account run (L5b) had no overlap and wasn't counted. ([[Tests - Phase 1 Component 5]] §3) | ✅ Resolved 2026-12-11 | 2026-12-10 |
| L6 | The tests aren't saved in the place yet. They were run from Claude's test scripts. | Phase 1 | Component 5: saved Studio-only suite, 52 tests, plus a written manual checklist ([[Test Suite]]). | ✅ Resolved 2026-12-11 (place version 16) | 2026-12-10 |
| L7 | Permanent errors are retried like temporary ones, wasting up to ~16 s before giving up. From the ponytail review. | [[SaveStore]] | Not proposed yet. Same as audit finding I5. | ⏸ Deferred (2026-12-11, [[Decisions]] TD18) | 2026-12-10 |
| L8 | Unused code: ~~the `activeJobs` test-bridge command~~ and `SaveTemplate.EQUIPMENT_SLOTS` (meant for Phase 4). From the ponytail review. | [[SaveTemplate]] | ✏️ *2026-12-11:* `activeJobs` **is now used** by the saved test suite and the L1/L2 tests (it shows when a load or save is still running), so it's no longer unused. Only `EQUIPMENT_SLOTS` remains unused, until Phase 4. Not proposed yet. | ❓ Open (EQUIPMENT_SLOTS only) | 2026-12-10 |
| L9 | Players' saves aren't yet registered for Roblox's automatic data deletion (right to be forgotten). | Creator Hub | Register `User_{UserId}` (beta feature). | Planned (Phase 8) | 2026-12-10 |
| L11 | If storage is failing **while the server shuts down**, the final save and the L1 lock release may not finish before the server closes, so the lock expires after 10 minutes instead. Studio's playtest stop doesn't give the full 25 s shutdown window, so this path can only be partly tested in Studio. | [[DataService]] | None needed now (same as before the L1 fix, and no data is lost). Check on a live test server if it matters. ✏️ *Rechecked 2026-12-11 (E1, [[Tests - Phase 1 Component 5]]):* only the unsaved change was lost, the last good save was intact, and after the full 10 minutes the next join took the expired lock over normally. Live-server check still planned before broader release. | ✅ Accepted as a known limitation (2026-12-11, [[Decisions]] TD18) | 2026-12-10 |
| L10 | **A save locked by another server at join still shows the load-failed message.** The approved separate message ("Your save is still open on another server. Please wait a minute and try rejoining.") isn't in the game yet. | [[DataSettings]] · [[DataService]] | Added `LOCKED_MESSAGE`, used only for the `Locked` result ([[Tests - TD11 Locked Message]]). | ✅ Resolved 2026-12-10 (place version 11) | 2026-12-10 |
| L12 | **Temporary development-only hand-off** on the Loading Screen: after loading, the scenery fades away to reveal the game, and Roblox's interface comes back. This is **not** the approved final transition (LS-D23). | `ReplicatedFirst.LoadingScreen` (`handOff()`, marked `shortcut:`) | When the Main Menu is built, replace only `handOff()` with LS-D23: the scenery and logo stay and keep moving, the rune fades out, the menu fades in, and Roblox's UI stays hidden ([[Loading Screen]] R-D4, [[Main Menu]] to-do). | Open until the Main Menu | 2026-12-11 |
| L13 | **Loading Screen stand-in visuals:** the 7 layers, the logo (text "FRONTIER") and the rune are code-drawn shapes, marked `shortcut:`. | `ReplicatedFirst.LoadingScreen` (`ASSETS` table) | Stage B: the approved AI artwork, uploaded only with the user's permission, with its IDs put in `ASSETS` ([[Loading Screen Plan]] §7). | **Partly fixed 2026-12-12:** the scenery stand-ins are replaced by the real tiled background (P-B10). The logo and rune are still stand-ins. | 2026-12-11 |
| L14 | **Stale comment in DataService** (line 136) still says "DataController shows 'Loading your save...'". DataController is gone; the Loading Screen now reads `DataStatus`. | [[DataService]] | Fix the comment the next time the user allows a DataService change (left untouched under P-Q1 = B, no server changes). | Open (comment only) | 2026-12-11 |
| L15 | **Roblox stores uploaded images at most 1024 px on the longest side** (measured 2026-12-12: the 2688 × 1512 test background was stored at **1024 × 576**). Full-screen backgrounds on desktop are stretched 1.9–2.5× and look softer than the source. Phones show no visible loss. | Loading Screen artwork ([[Loading Screen Plan]] P-B8) | Options for the user: accept 1024 × 576, use the 2×2 tiled background, or design the layers around the limit. ✅ **2×2 tiles tested (P-B9): each tile stored at 1024 × 576, clearly sharper, seamless.** ✅ **Decided (the user, 2026-12-12): the background uses 2×2 tiles.** | Worked around (2×2 tiles) | 2026-12-12 |

---
**Priority:** 🔴 High (breaks the game) · 🟠 Medium (annoying) · 🟢 Low (cosmetic)
