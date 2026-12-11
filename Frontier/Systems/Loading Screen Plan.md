# Loading Screen: implementation plan

**Status:** ✅ APPROVED by the user (2026-12-11), with **P-Q1 = Option B: no server changes at all**. ✅ **Stage A formally ACCEPTED by the user on 11 December 2026** ([[Tests - Loading Screen Stage A]]). **Stage B (artwork) is not started** and needs the user's explicit go-ahead; nothing generated or uploaded.

*Open follow-ups carried from Stage A:*
- **Stage B:**
  - the artwork (L13);
  - LT2 slow connection with real images;
  - the logo readable at desktop and phone sizes (LS-D33);
  - image sharpness through the test image (R-D3);
  - dark halos on cut-outs;
  - seamless cloud and mist loops;
  - keeping important art in the middle three-quarters of the width (LT9 finding);
  - tuning the rune size and the timings (LS-D20, LS-D22);
  - confirming the pulse rules (LS-D21).
- **Real-device testing:** LT10 performance.
- **[[Bugs]] L4:** the kick box on a phone-sized screen, and the longer TD11 and lock-lost messages.
- **Also open:** L12, the temporary hand-off, until the Main Menu. L14, the stale DataService comment, until a server change is allowed.
- **Stage D docs, not yet done:**
  - TD22 in [[Decisions]];
  - the `Scripts/LoadingScreen` note;
  - the [[DataController]] note marked removed;
  - [[Architecture]];
  - [[Player Data]] wording;
  - [[Player Experience]] journeys;
  - [[Systems Index]] links.

*Stage A notes on the plan:*
- (1) The logo and rune sit centred in the one full-screen `ScreenGui`, instead of a separate safe-area frame. Measured on a phone and a tablet: both stay inside the device safe area.
- (2) The tree sways inside a pivot frame, because GUI rotation turns around the centre, not the trunk.
- (3) The four waits run one after another in code, but their processes overlap in time, so the total is still the slowest one.
- (4) Reduced Motion can't be switched by a script, so LT7 and LT8 are user checks.
**Spec:** [[Loading Screen]] (LS-D1 to LS-D34, architecture review with R-D1 to R-D4, approved 2026-12-11).
**Scope:** the Loading Screen only. No Main Menu. **Component 1 isn't touched** (still built in Studio, not accepted).

Labels: ✅ = follows an approved decision. 💡 = Claude's proposal inside this plan. ❓ = needs the user's answer before building.

---

## 1. Files to create, modify and remove (in Studio; code lives in Studio only, TD2)

| Action | Studio path | What changes |
|---|---|---|
| **Create** | `ReplicatedFirst.LoadingScreen` (LocalScript) | The whole loading screen (section 2). |
| **Remove** | `StarterPlayerScripts.Client.Controllers.DataController` (ModuleScript) | The "Loading your save..." placeholder UI, which is its only job (R-D2). The `Controllers` folder stays (empty); the Loader already copes with an empty folder ("Started 0 module(s)"). |
| **Modify (comment only)** | `StarterPlayerScripts.Client.Main` | The header says "The ONLY client script". It becomes "the only client script apart from `ReplicatedFirst.LoadingScreen` (TD22, R-D1)". No code changes. |
| **No change** | `ServerScriptService.Server.Services.DataService` and **every other server script** | **Not touched at all**, not even comments (R-D2, P-Q1 = B). Its line-136 comment still says "DataController shows 'Loading your save...'". That comment becomes out of date, so it's **recorded in [[Bugs]] as a stale comment** to fix whenever the user next allows a DataService change. |
| **Images** (later, each upload only with the user's permission, R-D3) | Roblox images owned by the user's account | 7 layers + logo + rune (+ 1 test image). Their asset IDs go into a table at the top of `LoadingScreen`. |

**Not touched:** all server scripts (DataService, SpawnService, SaveStore, SaveTemplate, DataSettings, RaceService), Races, the tests' code, the test bridge, the Loader, `Client.Main`'s code, Component 1, the roadmap.

## 1b. How the new script detects the server's `Ready` state (clarification, 2026-12-11)
**It reads the same signal the existing placeholder reads today. Nothing on the server changes, and nothing is bypassed.**

**What the server already does** (✅ read from the live code, unchanged):
- `DataService.handleJoin` sets `player:SetAttribute("DataStatus", "Loading")` at join (line 138).
- It sets `"Ready"` (line 188) only after the save has loaded, been upgraded and been checked, and the session lock is held.
- On any failure it **never** sets `"Ready"`: it closes the profile and kicks with TD10 or TD11.
- `SpawnService` spawns the avatar from DataService's own ready callback, not from the attribute.

**How the value reaches the client:** Roblox automatically copies attributes on the `Player` object to that player's game. This is exactly how `DataController` works today. It was tested in Phase 1 (R6) and in the live spawn-gate check.

**What `LoadingScreen` does:**
```lua
local player = Players.LocalPlayer
local function saveReady() return player:GetAttribute("DataStatus") == "Ready" end
-- wait: if not ready now, wait on player:GetAttributeChangedSignal("DataStatus") until it is
```

**Edge cases:**
- **The attribute hasn't arrived yet** (`nil`, because the script runs very early): treated as **not ready**, the same as today.
- **A slow load:** it stays `"Loading"`, so the screen keeps waiting.
- **A failed or locked load:** it never becomes `"Ready"`. The screen keeps waiting until the server's kick box appears over it.

**It only reads.** The script never writes `DataStatus` or any other attribute the server owns, and never contacts the server.

**Safety (TD14):** the server never reads this attribute back. A cheater who changes their own copy could only hide their own loading screen early. They still get no avatar, no save data and no access, because every one of those is decided on the server by DataService and SpawnService, exactly as now.

## 2. What `ReplicatedFirst.LoadingScreen` is responsible for (R-D1)
Only these things, in one LocalScript of about 150–200 lines:
1. **Show FRONTIER's screen first** and remove Roblox's default screen.
2. **Hide Roblox's interface** while it shows (LS-D26).
3. **Draw** the temporary sky gradient, then the 7 layers, logo and rune (LS-D18, LS-D32).
4. **Animate** the clouds, mist, tree and rune, and respect Reduced Motion (LS-D29).
5. **Wait for the four completion conditions** (section 4).
6. **Hand off:** mark the screen as complete for FRONTIER's other code, then run the **temporary development hand-off** (section 6).

It uses **only Roblox services**, and no FRONTIER modules (nothing from `ReplicatedStorage` has arrived yet when it starts). It never talks to the server and never changes any attribute the server owns. **Hand-over to FRONTIER's existing startup:** `Client.Main` and the Loader start exactly as today, in parallel. The screen sets a `LoadingComplete = true` attribute on its own `ScreenGui` when it finishes, so the future Main Menu Controller (started by the Loader) can wait for that and take over the same `ScreenGui`. That attribute is the whole hand-over contract.

💡 **Layout inside the script:** a config table at the top (asset IDs, timings, colours, all tunable while building, LS-D20, LS-D22), then small local functions (`buildScreen`, `startMotion`, `waitUntilComplete`, `handOff`). **`handOff` is the only part the Main Menu later replaces.**

## 3. Startup and hand-off sequence
```
Player joins
 ├─ Roblox app's joining screen (no game can replace it)
 ├─ ReplicatedFirst.LoadingScreen starts (first thing to replicate)
 │   1. Build ScreenGui in PlayerGui: IgnoreGuiInset, DisplayOrder 100, ResetOnSpawn false
 │      → temporary sky-gradient background visible at once (no image needed)
 │   2. ReplicatedFirst:RemoveDefaultLoadingScreen()   (only after ours is showing)
 │   3. StarterGui:SetCoreGuiEnabled(All, false)       (Roblox menu button stays)
 │   4. Start the minimum-time timer (LS-D22)
 │   5. Preload logo, rune, layers → each fades in over the gradient as it's ready (clean change, LS-D25)
 │   6. Start motion (or the gentle-only version with Reduced Motion)
 │   7. Wait: images done + game loaded + DataStatus == "Ready" + minimum time passed
 │   8. ScreenGui:SetAttribute("LoadingComplete", true)
 │   9. handOff() — TEMPORARY (R-D4): rune fades out → scenery + logo fade out
 │      → Roblox's interface back on → ScreenGui destroyed
 └─ In parallel, as today: Client.Main → Loader → Controllers (none left after DataController goes)
    Server, as today: DataService loads the save → DataStatus "Ready" → SpawnService spawns the avatar
```
The avatar spawns behind the screen when the save is ready (unchanged server behaviour) and is revealed by the temporary hand-off.

## 4. Asset loading and the four completion conditions (LS-D15, LS-D22)
| # | Condition | How |
|---|---|---|
| 1 | The screen's own images are loaded | `ContentProvider:PreloadAsync({layers, logo, rune})`. Never errors; a failed image is just reported in the callback. |
| 2 | The game has loaded | `game:IsLoaded()`, otherwise wait for `game.Loaded`. |
| 3 | The save is ready | `player:GetAttribute("DataStatus") == "Ready"`, otherwise wait for it to change. Read only; the server decides (TD14). |
| 4 | The minimum time has passed | A timer started at step 4; 💡 starting value 2.5 s, tuned on screen. |

- The four waits run **at the same time**, so the screen takes as long as the slowest one, not the sum.
- 💡 **An image that fails or is waiting for moderation** never blocks the screen: condition 1 counts it as finished, and the gradient shows where it would be (risk H in the spec).
- **Clean fade-in (LS-D25):** each image starts fully see-through and fades in after its preload finishes, so nothing pops in half-drawn.
- 💡 **Sizing:** one 16:9 "scene" frame covers the screen, cropping the edges on other shapes (LS-D28). All 7 layers sit inside it, so they stay lined up. The logo and rune sit in a separate frame that respects the device safe area (`ScreenInsets` set to the device's safe insets), so a notch never covers them.

## 5. Failures and Reduced Motion
**Failures (LS-D16):**
- A failed or locked save still ends with DataService's existing kick messages (TD10, TD11). Roblox's kick box covers everything, including our screen. **No server code changes.**
- While waiting, the screen simply keeps pulsing. Condition 3 never becomes true, so the player is never let in early.
- If the player leaves mid-load, the script stops with them (nothing to clean up on the server side).

**Reduced Motion (LS-D29):**
- Read `GuiService.ReducedMotionEnabled` at the start and follow changes to it.
- **On:** cloud, mist and tree motion stop (all layers still), and the rune uses a smaller, slower pulse.
- **Off:** full motion.
- Switching mid-screen takes effect straight away.

## 6. The temporary development hand-off, and how it gets replaced (R-D4)
**Now (development only):** inside `handOff()`, with a `shortcut:` comment:
1. the rune fades out;
2. the scenery and logo fade out;
3. Roblox's interface comes back on;
4. the ScreenGui is destroyed.

The game is visible and playable for testing.

**Documented in three places:**
- the code comment;
- [[Bugs]], as a new entry, "temporary development hand-off";
- the [[Main Menu]] to-do (already added).

**The approved final transition (LS-D23) is unchanged:**
- the scenery and logo stay and keep moving;
- the rune fades out;
- the Main Menu fades in.

**Replacement later (Main Menu work, not now):**
- `handOff()` becomes "fade the rune out and keep everything else".
- The Main Menu Controller waits for `LoadingComplete`, adds its PLAY button and Settings icon to the same ScreenGui, and fades them in.
- Roblox's interface stays hidden until the Main Menu decides (LS-D27).
- Only `handOff()` changes; nothing else in the loading screen is redone.

## 7. Build order (each stage needs the user's approval to start)
**Stage A: code with placeholder visuals (no uploads needed).**
- Build `LoadingScreen` with **code-drawn stand-ins**: coloured frames for the 7 layers, a simple shape for the rune, and text "FRONTIER" for the logo, all clearly marked `shortcut:`.
- Remove DataController, and update the `Client.Main` comment. No server script is touched.
- This makes the whole system testable before any art exists (LS-D31 fallback spirit).

**Stage B: artwork (ForgeGUI, user's credits; every result reviewed with the user, LS-D31).**
1. **Master image:** a clean high-resolution remake of the concept's version 2 scene. The user approves it.
2. **Test image (R-D3):** one layer prepared as a test, plus edge fill against dark halos. **Ask permission → upload → check sharpness in Studio at desktop size** → pick the final layer size.
3. **The 7 layers**, cut from the master, with hidden parts filled in. The user reviews them, especially the cloud and mist loops and the tree cut-out (LS-D32).
4. **Logo** (LS-D19, LS-D33), shown over the scenery at desktop and phone sizes. **Rune** (LS-D34). The user reviews both.
5. **Ask permission → upload** all final images, then put their asset IDs in the config table.

**Stage C: tests (section 8). Stage D: docs and closure (section 9).**

✔️ **P-Q1 = Option B (the user, 2026-12-11): no server changes.** No new DataService test switch, not even a Studio-only one. Slow and failed loads are tested with the **existing** server test tools instead (section 8).

## 8. Studio testing sequence
*Run in Play mode in Studio, using the separate Studio save store (never real saves). Results recorded in a test note like earlier phases.*

| # | Test | Pass when |
|---|---|---|
| LT1 | **Normal load** | Our screen is the first in-game screen; Roblox's default screen is gone; Roblox's interface is hidden (menu button only); the screen stays at least the minimum time; `LoadingComplete` is set only after `DataStatus == "Ready"`; the temporary hand-off reveals the game, the avatar is there, and Roblox's interface is back |
| LT2 | **Slow connection** (Roblox Network Simulator) | The gradient shows first, images fade in cleanly, the rune keeps pulsing, and nothing breaks |
| LT3 | **Slow save, live.** Uses the existing tools (no server change): the integration tests' "lock expires during the wait" setup (X4: a fake other-server lock that expires in about 5 s, plus `setLockWaitTime`), then the bridge's existing `leave` and `join` commands on the live player. While the server really holds `DataStatus` at `"Loading"`, a **copy of the `LoadingScreen` script is run in the player's game** as a test step. | The screen stays and pulses for the whole wait; it ends only after the server's real `"Ready"` |
| LT4 | **Failed load.** (a) **Server side:** the existing integration tests T5/X1/D14, L2a and T10 (in the regression run) prove the exact TD10 message and the safety rules. (b) **Live:** with the screen copy up, the existing `simulateFailures` switch, plus `captureKicks` turned off, plus the bridge's `join`, so the server really kicks. | (a) pass; (b) the TD10 message appears in Roblox's kick box over our screen; the server never set `"Ready"` |
| LT5 | **Locked save.** (a) The existing integration test T7/X2 proves the exact TD11 message. (b) **Live:** the same as LT4b, using the existing fake lock and a shortened `setLockWaitTime`. | (a) pass; (b) the TD11 message appears over our screen after the shortened wait |

**How the live LT3 to LT5 runs stay safe** (all existing tools, nothing new on the server):
- They use only the existing Studio-only `DataTestBridge` commands and SaveStore test helpers, which refuse to run outside Studio.
- They use the **separate Studio save store**, never real saves.
- The Studio test save is **backed up first and restored after** (the same backup slot the test runner uses), then checked.
- A real kick ends the playtest, so LT4b and LT5b each run in their own Play session, last.
- The test steps (the bridge calls, and the screen copy run in the player's game) are typed as commands while testing; nothing is saved into the place.
- ⚠️ **Dependency:** the screen copy needs a way to run a command in the player's game during Play. If that isn't available, the fallback is LT3 to LT5 (a) from the regression suite, plus watching the real first-join screen. Any part that couldn't be seen live is reported honestly in the test record.
| LT6 | **Missing image** (a wrong asset ID in the config, temporarily) | The screen still finishes; the gradient shows in its place; a warning in Output |
| LT7 | **Reduced Motion on before joining** | Scenery still, rune gentle pulse |
| LT8 | **Reduced Motion switched mid-screen** | Motion stops and restarts straight away |
| LT9 | **Devices** (Device Simulator: a phone, a tablet, 16:9 and ultrawide desktop) | Scenery fills without stretching; logo and rune fully visible and in the safe area; logo readable on the phone (LS-D33) |
| LT10 | **Performance** on the phone-sized device | No noticeable frame drops; only tweens running |
| LT11 | **Respawn after hand-off** | No loading screen reappears (it only shows on joining, LS-D30); the Studio respawn still works as before |
| LT12 | **Full regression suite** (`RunUnitTest("all")`) | All tests pass, the same count as today (72, including Component 1's, which stays unaccepted); the Studio save is backed up and restored as usual |

Plus a code read-through:
- no FRONTIER module is required from `ReplicatedFirst`;
- no server attribute is written by the client;
- each `shortcut:` comment is present.

**No server script is modified for any test** (P-Q1 = B).

## 9. Documentation updates and closure
**During or after the build (Obsidian is the source of truth):**
- [[Loading Screen]]: build status, final timings and sizes, asset IDs, test results, "built" status.
- **New script note** `Scripts/LoadingScreen` (what, why, how, risks, like other script notes).
- [[DataController]] note: marked removed and replaced by LoadingScreen (R-D2).
- [[Decisions]]: **TD22**, the R-D1 `ReplicatedFirst` exception.
- [[Bugs]]: **L3 closed** (placeholder replaced); **new entry** for the temporary development hand-off (R-D4), open until the Main Menu; **new entry** for DataService's stale line-136 comment (it mentions DataController, and is left untouched under P-Q1 = B).
- [[Player Data]]: the "main menu replaces it" wording updated.
- [[Architecture]]: the client startup now has two starting points (R-D1).
- [[Player Experience]]: the Loading Screen added to both journeys. [[Systems Index]]: links to Loading Screen, Main Menu and this plan.
- A test record with LT1 to LT12 results.
- At session end: [[00 Start Here]], [[Changelog]], [[Bugs]].

**Closure process:**
1. All tests pass, or failures are reported honestly.
2. Show the user the summary, changed scripts, test results and screenshots or recordings.
3. **The user accepts** the Loading Screen as finished.
4. Docs are finalised.
5. **Commit and push only when the user explicitly asks.** Only the intended Markdown files; never `.obsidian/app.json` or `graph.json`; and **Component 1's docs are not included** (it's still a separate pending decision).
6. A sensitive-info check before any commit, as usual.

## 10. Remaining risks and dependencies
| Risk or dependency | Effect | Handling |
|---|---|---|
| **The artwork** (AI quality, loops, tree cut-out, style match) | The biggest risk to finishing tonight | Stage A doesn't depend on it; placeholder fallback (LS-D31); master-first approach (LS-D32) |
| **Uploads need the user's permission each time** | Stages B2 and B5 pause for the user | Batched: one ask for the test image, one for the final set |
| **Moderation** | Images can appear blank for a while, or be rejected | The gradient fallback, and the screen still finishes (LT6); regenerate if rejected |
| **Image sharpness unconfirmed** | Layers might need to be smaller or larger | The R-D3 test image before the final set |
| **Dark halos on cut-outs** | Visible outlines | Edge fill; checked on the test image |
| **ForgeGUI credits** | Generation costs credits | Master first; few retries before falling back |
| **Live LT3 to LT5 need a command run in the player's game during Play** | If unavailable, the live part can't be seen | Fall back to the existing integration tests plus the first-join screen; reported honestly |
| **DataService's comment goes stale** | Misleading for a reader | Recorded in [[Bugs]]; fixed when a DataService change is next allowed |
| **The temporary hand-off left in by mistake** | The wrong final transition | `shortcut:` comment, Bugs entry, Main Menu to-do |
| **The place isn't published** | Changes are in Studio only until published | Publishing isn't part of this plan; ask separately |
| **Component 1 is in the same place file** | Regression runs include its tests | Its code isn't touched; it stays unaccepted and out of commits |
