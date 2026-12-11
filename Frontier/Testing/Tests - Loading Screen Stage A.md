# Tests: Loading Screen, Stage A (code with drawn stand-ins)

Back to: [[Loading Screen]] · [[Loading Screen Plan]] · [[Test Records]]
**Date:** 2026-12-11 · **Run by:** Claude in Roblox Studio (FRONTIER, place 118778212853006, not published) · **Status:** ✅ **Stage A formally ACCEPTED by the user on 11 December 2026.** All Stage A checks are complete, including the user's manual checks. The deferred items below stay **open follow-ups** (Stage B, real-device testing, [[Bugs]] L4).

## Summary
**✅ Stage A checks complete:**
- **Automated and live checks by Claude:**
  - LT1 normal load;
  - LT3 slow save (live);
  - LT4 failed load: (a) automated tests, (b) live server kick with the exact TD10 text;
  - LT5 locked save: (a) automated tests, (b) live, exact TD11 text;
  - LT6 missing image;
  - LT9 phone, tablet and wide-desktop layout;
  - LT11 respawn;
  - LT12 full regression suite, 72/72.
- **User manual checks:**
  - LT4(c) TD10 kick box visual: the exact message is clearly visible;
  - LT7 and LT8 Reduced Motion;
  - LT13 normal visual inspection: the user likes the direction.

**⏭️ Intentionally deferred:**
- **LT2 slow connection: to Stage B.** Stage A has no images to download; it needs the real artwork.
- **To Stage B:** the logo readable at desktop and phone sizes (LS-D33), image sharpness (R-D3), dark halos on cut-outs, and seamless cloud and mist loops.
- **To Stage B, while building:** tuning the rune's size (it's small on phones), the timings (LS-D20, LS-D22), and confirming the pulse rules (LS-D21).
- **LT10 performance: to real-device testing.** It can't be measured in Studio; the screen only runs tweens.

**🟡 [[Bugs]] L4 (kick box on other screens): still open.** Checked on the desktop view (LT4c). **Still to do:** a phone-sized screen (Device Simulator or a real phone), and the **longer** messages: TD11 (save open on another server) and lock-lost.

**What was tested:** `ReplicatedFirst.LoadingScreen`, the new script, with code-drawn stand-ins and no images. Also the removal of `DataController`.
**Server scripts:** none changed (P-Q1 = B). All live failure tests used only the **existing** Studio-only test bridge and SaveStore test helpers, with the separate Studio store `PlayerData_Studio`.
**Test steps** were typed as commands during Play; nothing extra was saved into the place, apart from LT6's temporary wrong ID, which was reverted and checked afterwards.

| # | Test | How | Result |
|---|---|---|---|
| LT1 | **Normal load** | Fresh Play session | ✅ PASS. Output: `[LoadingScreen] Complete after 2.5 s` (the minimum time; the save was ready in about 1 s). After the hand-off the screen is gone, the avatar is in the world, and Roblox's chat and player list are back on. While a screen copy was up: chat and backpack hidden, only Roblox's menu buttons showing (screenshot), the veil faded (art showing), clouds moving. `[Client] Started 0 module(s)` confirms DataController is gone and the Loader copes with the empty folder. |
| LT2 | **Slow connection** (Network Simulator) | — | ⏭️ **Not run.** Stage A has no images to download, so a slow connection has nothing to slow down. To run in Stage B, with the real images. |
| LT3 | **Slow save, live** | Studio save backed up to slot -1099. Then the bridge's `leave`, a pretend other-server lock expiring in about 25 s, `setLockWaitTime(45)`, and the bridge's `join`. A copy of the screen was started while the server held `DataStatus = "Loading"`. | ✅ PASS. The server log shows "locked by another server, retrying..." 5×, then "ready". The screen copy logged `Complete after 20.3 s`, **after** the server's real "Ready", never before. Save then **restored and verified, backup removed**; switches back off. (A first attempt didn't measure, because the test copy had the screen's name and the delay was too short. It was redone; nothing was changed by it apart from the backed-up save.) |
| LT4 | **Failed load** | (a) The existing integration tests T5/X1/D14, L2a and T10 (in LT12). (b) Live: `simulateFailures(5)`, real kicks on, the bridge's `join`, with a screen copy up. | (b) ✅ PASS: 5 failed attempts, then `Server Kick Message: We couldn't load your save. Your progress is safe. Please try rejoining.` (the exact TD10 text), and the player was removed while the screen was still waiting (it never completed). Afterwards: the save exists, **no lock**, switches off. Claude's screenshot tool captures only the 3D/GUI view, so the kick box itself wasn't captured.
**(c) User visual check ✅ PASS (2026-12-11).**
- *First attempt:* the user repeated (b). The Output showed attempts 1/5 to 5/5, "could not load save (Failed); keeping them out" and the exact `Server Kick Message`, but the box wasn't clearly read.
- *Option A:* in Studio Play, a screen copy was started, then `LocalPlayer:Kick` was called with the exact TD10 text while the screen was up. This checks only what the player sees; the server path is already proven by (a) and (b).
- *Roblox's box showed:*
  - **Title** "Disconnected";
  - **description** "You have been kicked by this experience or its moderators.";
  - the **message "We couldn't load your save. Your progress is safe. Please try rejoining."**, **clearly visible**.
- Per LS-D16, TD10 is shown by **Roblox's own kick box**; FRONTIER has no custom error dialog. (a) see LT12. |
| LT5 | **Locked save** | (a) The existing integration test T7/X2 (in LT12). (b) Live: a fresh pretend other-server lock, `setLockWaitTime(15)`, real kicks on, the bridge's `join`, with a screen copy up. | (b) ✅ PASS: `Server Kick Message: Your save is still open on another server. Please wait a minute and try rejoining.` (the exact TD11 text) after the wait; the screen never completed. Clean-up: the pretend lock expired (as the integration tests do) and the switch reset. The next Play session loaded the save normally. |
| LT6 | **Missing image** | Temporarily set the Clouds image to a wrong ID (`rbxassetid://1`), Play, then **reverted** (a grep confirms no trace) | ✅ PASS. `[LoadingScreen] Image didn't load (Failure): rbxassetid://1` warnings, then `Complete after 2.5 s`; the game was revealed normally. |
| LT7 | **Reduced Motion on** | The user, by hand: Roblox's in-game Settings → Reduce Motion on, then a screen copy. A script can't switch it, because `GuiService.ReducedMotionEnabled` is read-only. | ✅ **PASS (user, 2026-12-11):** the scenery stayed still and the rune used the gentler pulse. |
| LT8 | **Reduced Motion switched off mid-screen** | The user, by hand, the same way | ✅ **PASS (user, 2026-12-11):** normal movement resumed when it was disabled. |
| LT13 | **Normal visual inspection** | The user, in Studio Play | ✅ **PASS (user, 2026-12-11):** saw the stand-in loading screen and **confirmed they like the direction**. |
| LT9 | **Devices** (Device Simulator) | iPhone 17 Pro (874×402, landscape) and iPad Pro M5 13" (4:3), with a safe-area probe; the Studio window (1506×626, very wide) as the wide desktop case | ✅ PASS on all three: the scene **covers** the screen (16:9 kept, cropping the edges, never stretched); the **logo and rune are fully inside the device safe area**. **Finding for Stage B:** on 4:3 the sides are trimmed by about 12.5% each, so the stand-in tree trunk and rock go off-screen. Keep important parts of the artwork in the middle three-quarters of the width. On the phone the rune is small (about 28 px): to tune (LS-D20). Studio was restored to no device, with quality Automatic as at the start; **the Device Simulator toolbar was left open** (it was closed before). |
| LT10 | **Performance on a phone** | — | ⏭️ **Not meaningful in Studio**: the simulator doesn't slow the PC down. The screen runs only tweens (no per-frame code). Real-phone check later. |
| LT11 | **Respawn after the hand-off** | Server set Health to 0 | ✅ PASS: respawned in 3.6 s; no loading screen appeared; Roblox's interface stayed on. |
| LT12 | **Full regression suite** | `RunUnitTest("all")`, fresh Play session | ✅ **`[SUMMARY] ALL PASSED: 72 run, 72 passed, 0 failed, 303.5s`**. Includes LT4(a) (T5/X1/D14, L2a, T10, exact TD10 text) and LT5(a) (T7/X2, exact TD11 text). The suite's own backup and restore: "save restored and verified; backup removed". Afterwards: backup slot -1099 empty, test switches off (`upgradeCrash` and `kickCapture` false), no jobs running, the Studio save present with 1 character. |

**Final clean-up check (Edit mode, after the last Play):**
- `ReplicatedFirst` holds only `LoadingScreen`.
- Its `ASSETS` are all `nil` (no image IDs, no LT6 leftover).
- No `LoadingScreenTestCopy` exists anywhere.
- `Controllers` is empty.
- The Device Simulator is back to no device.

**Code read-through:**
- ✅ No FRONTIER module is required from `ReplicatedFirst`.
- ✅ No server-owned attribute is written by the client (it only reads `DataStatus`).
- ✅ `shortcut:` comments are on the stand-ins (`ASSETS` table, the stand-in drawers, the logo and rune stand-ins) and on `handOff()` (L12).
- ✅ No server script was changed.

**Pre-existing, unrelated:** `ContentId: rbxassetid://203785492 failed…` (Bugs #1) still appears on every Play. It's not referenced by any script.
