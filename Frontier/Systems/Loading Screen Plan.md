# Loading Screen: implementation plan

**Status:** ✅ APPROVED by the user (2026-12-11), with **P-Q1 = Option B: no server changes at all**. ✅ **Stage A formally ACCEPTED by the user on 11 December 2026** ([[Tests - Loading Screen Stage A]]). Stage B (artwork) built and tested (P-B1 to P-B13). ✅ **Final validation passed and the Loading Screen phase CLOSED on 12 December 2026** (P-B14).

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
- **Stage D docs: ✅ done 2026-12-12 (P-B14):**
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
> **Naming note (2026-12-12):** "Stage A–D" in this plan are the **Loading Screen's own internal stages**. They are **not** the broader FRONTIER project stages set by the user on 2026-12-12 (**Stage C:** visual asset production · **Stage D:** Main Menu and player experience design · **Stage E:** implementation and integration · **Stage F:** testing, polish and acceptance). To avoid confusion, this plan writes **"LS Stage A–D"** where it could be mistaken for a project stage.
**Stage A: code with placeholder visuals (no uploads needed).**
- Build `LoadingScreen` with **code-drawn stand-ins**: coloured frames for the 7 layers, a simple shape for the rune, and text "FRONTIER" for the logo, all clearly marked `shortcut:`.
- Remove DataController, and update the `Client.Main` comment. No server script is touched.
- This makes the whole system testable before any art exists (LS-D31 fallback spirit).

**LS Stage B: artwork and its code changes.** ✅ **Production plan approved by the user on 2026-12-12**, with P-B1, P-B2 and P-B3 below. **Production has not started**: each step waits for the approval gate named in it. Tools: ForgeGUI with the user's credits; every result is reviewed with the user (LS-D31). Design decisions followed: LS-D35 to LS-D49 ([[Loading Screen]]) and UI-D1 to UI-D5 ([[UI Style]]).

**Findings that shape the plan (checked 2026-12-12):**
- **ForgeGUI** (free, read-only capabilities check): image preparation up to **4096 px** on a side and about **16 million pixels**; straight (unmultiplied) transparency; built-in steps are colour-to-transparency, brightness-to-transparency and resize. **The generation and background-removal tools' output sizes and costs are checked before any generation** (gate 2).
- ⚠️ **UNVERIFIED: how sharp Roblox shows large images** (open since the architecture review, R-D3). Roblox's docs only say an image "looks best when it displays at its native resolution". **Claude's memory, not confirmed:** Roblox has in the past shrunk large images to about **1024 px**. If that's still true, full-screen layers would look soft on desktop, and each layer would be **split into tiles** (for example 2×2) inside the scene frame. **The test image decides this. Treat 1024 px as unverified until then.**
  - ✏️ *2026-12-12: **now measured (P-B8):** the 2688 × 1512 candidate is stored at **1024 × 576**. The 1024 px limit is confirmed for this upload ([[Bugs]] L15). The warning above is kept as the original record.*

**Approved choices (the user, 2026-12-12):**
- **P-B1, logo method:** try **L1 first** (an AI-generated complete logo) with a **limited number of attempts**. If the lettering is distorted or incorrect, switch to **L2** (the AI makes the emblem and metal finish; the letters come from a real font licensed for commercial use, put together locally). **Correct lettering and visual quality come first.**
- **P-B2, rune glow:** a **neutral-white soft diamond haze made locally** (no AI, no credits), **tinted amber in Roblox** (`#E59A2E`, LS-D46), so the colour can be changed **without regenerating the image** (LS-D47).
- **P-B3, resolution and layering:** the **final resolution, tiling and per-layer cropping are decided after the test image** has been uploaded and checked for **sharpness, transparency halos, memory use and device presentation**. ✏️ *2026-12-12: settled for the background plate by P-B9 (2×2 tiles, see below).*

**P-B4, production-method amendment: four scenery pieces** (approved in principle by the user, 2026-12-12)
> This **amends only how LS-D32's layers are produced**. It does **not** change the approved visual design. **LS-D32's visual requirements stay in full:** the same scene; only the **clouds** (drift slowly sideways), **mist** (drifts the opposite way and gently thickens and thins) and **tree** (sways very gently) move; all scenery movement is off with Reduced Motion on; the tree is separate **only if it extracts cleanly**, otherwise **master artwork quality comes first**; the logo and rune stay separate; no sun rays.
>
> **The four pieces:**
> 1. **Background plate:** the sky, far landscape, valley and foreground ground **combined into one image**. They never move relative to each other, so combining them doesn't change how the screen looks.
> 2. **Clouds:** a **separate generated layer**.
> 3. **Mist:** **drawn locally** (no credits).
> 4. **Tree:** separated **only if the cut-out is clean**; otherwise it **stays part of the background** (and doesn't sway).
>
> **Quality conditions (the user):**
> - The **clouds blend naturally into the sky, with no visible halos**.
> - The **mist looks like natural atmospheric haze, not artificial bands**.
> - The **background keeps the detailed painted look of the approved concept**.
> - **If separate clouds or any other piece compromises quality, the approach is reconsidered** with the user rather than forced.
>
> *Why:* the read-only ForgeGUI check (2026-12-12) found **no tool to fill in areas hidden behind cut-out parts**, and generating seven matching layers separately risks them not lining up. Four pieces need fewer generations and much less memory, with no alignment problems.
>
> *Effect on the steps below:* where Step 3 says "the 7 layers", it now means these four pieces. The clouds, the mist and the tree cut-out are still each reviewed at gate 5.

**P-B5, tool for the first scenery test: Gemini** (the user, 2026-12-12)
> **Tool selection**
> - **Gemini is the selected tool for the first master scenery generation test.**
> - **ForgeGUI is on hold, not permanently rejected.** The ForgeGUI findings above still apply if it's used later.
> - This is a **tool choice for the initial test only**, **not a permanent commitment** to Gemini for all future assets. Where this section says "ForgeGUI", read it as "the selected tool" for this test.
>
> **Gemini's confirmed capabilities and limitations** (from the user's investigation)
> - It **can generate detailed 16:9 fantasy scenery using an uploaded reference**.
> - **No visible watermark** is added, but **SynthID and provenance metadata may be embedded**.
> - **Chat output resolution is chosen automatically**; **exact pixel dimensions are not guaranteed**.
> - **Follow-up edits can introduce subtle visual drift.**
> - **Production-ready transparent PNG layers with clean alpha channels are not guaranteed.**
> - **External image editing may be required** for the final resolution, layer separation and transparency cleanup.
> - **Commercial use is generally permitted under Google's terms, subject to applicable policies and account terms.** This is **not an unconditional commercial licence**.
>
> **First test scope**
> - **One unified 16:9 scenery background.**
> - **Visual reference:** the existing approved `Main menu loading screen.png` ([[Ref - FRONTIER Loading Screen Concept]]).
> - **All approved LS-D32 and LS-D35 to LS-D39 requirements are preserved** ([[Loading Screen]]).
> - **Not included:** no logo, compass emblem, rune, loading bar, text, caption bars or UI.
> - **No separate layers** in this first test (P-B4's four pieces come later).
> - The result is **a draft for evaluation, not the final master asset**.
> - **Result (2026-12-12):** [[Ref - FRONTIER Gemini Background Draft 1]].
>
> **Approval boundaries:** recording this **does not authorise** image generation, asset creation, uploads, Studio changes, scripts or GitHub changes. **The user authorises the Gemini generation separately** when ready.

**P-B6, selected background candidate: the 2× Digital Art upscale** (the user, 2026-12-12)
> - **Selected candidate:** the first Gemini generation (P-B5), upscaled 2× in **Upscayl 2.15** with the **Digital Art** model: **2688 × 1512 PNG**.
>   - **File:** `Frontier/References/Media/Frontier gemini generated upscayl 2x.png`
>   - **Source:** the original Gemini download, **1344 × 756 JPEG** (confirmed as Gemini's real output size, not a chat preview).
>   - **Reference notes:** [[Ref - FRONTIER Background 2x Upscale Candidate]] (this candidate) · [[Ref - FRONTIER Gemini Background Draft 1]] (the source) · [[Ref - FRONTIER Background 3x Upscale Comparison]] (the 3× comparison, not used).
> - **Why:**
>   - the user likes the composition;
>   - the 2× is crisper than the original, with clean clouds, sky and mist and **no repeating patterns or distortions**;
>   - the user prefers its look as **less obviously AI-generated**;
>   - **3× added no real detail** over 2× (the same 4× model output sized down) and needs more than twice the memory, so it **isn't used**.
> - **Known trade-off, accepted by the user:** the upscaler **flattened some painted brushwork** on the castle walls, leaves and snow.
> - **Status:**
>   - **a candidate only.** It is **not the approved master image** (gate 3 isn't passed); ✏️ *later on 2026-12-12: approved as the master (P-B10);*
>   - **the gate-4 test image hasn't started**; ✏️ *later on 2026-12-12: the limited P-B7 technical test ran (results in P-B8), but **gate 4 is still not passed**;*
>   - **the final resolution is still set by the test image** (P-B3).
> - **Still open from the first review:**
>   - the **busy lower-left and rune ground** (LS-D36);
>   - the **clouds tangled with the castle spires**, and **whether the tree cuts out cleanly** (P-B4);
>   - the castle's **narrow margin on 4:3** (about 2% of the screen), and the **ruined arches lost on 4:3**;
>   - the **dark ground mostly trimmed at 21:9** under Option C (LS-D39), behind where the rune sits.
> - **No more upscaler testing** unless the test image shows a problem.
> - **Upscaler licence (checked 2026-12-12):**
>   - Upscayl's **"Digital Art"** model is **Real-ESRGAN's anime model** ("realesrgan-x4plus-anime", Xintao Wang), under the **BSD 3-Clause** licence, which puts **no restriction on output images**, including commercial use. Sources: Upscayl's model list on GitHub (versions 2.9.9 to 2.11.5) and `Real-ESRGAN_LICENSE.txt` in Upscayl's repository.
>   - ⚠️ **Not independently verified for Upscayl 2.15:** later versions renamed the file to `digital-art-4x`. The name "Digital Art" and the file size (about 8.7 MB) match the same model, but no published statement for 2.15 was found.
>   - Upscayl labels **Remacri, Ultramix and Ultrasharp as non-commercial**: **don't use them for FRONTIER assets**.
>   - The image's own terms are still **Gemini's** (P-B5). The upload must also pass Roblox moderation.

**P-B7, exception to the gate order: a limited candidate technical test before gate 3** (approved by the user, 2026-12-12)
> **Gates 3 and 4 are unchanged** (see "6. Approval gates" below). This is a recorded exception, not a new order.
>
> 1. **The exception:** a **limited candidate technical test** runs **before gate 3**. It answers **technical questions only**: how Roblox presents and stores the image (sharpness, whether it shrinks large images, compression), cropping at 16:9, 21:9, 4:3 and phone shapes, and memory. **It does not approve the master image (gate 3) and does not pass gate 4.**
> 2. **First upload only:** permission for **one upload**: the existing 2× candidate, `Frontier/References/Media/Frontier gemini generated upscayl 2x.png` (2688 × 1512, P-B6).
>    - **Before uploading, the user checks their Asset Privacy setting** (Creator Dashboard → Settings → Advanced → Asset Privacy). New images are Open Use unless it's on, and **Open Use can't be undone**.
>    - The asset uses a **neutral name and description** (others can still see them).
>    - Any game permission is granted **only to FRONTIER's own experience**, if needed. **Game permissions can't be revoked.**
> 3. **Temporary test screen:** Claude may build a **temporary, unsaved test screen** in Studio **Play mode only**, using typed commands: the cover-fit view, guide overlays, the Option C crop imitation and the native-pixel inspection mode. It disappears when Play stops, and **nothing is saved into the place**.
> 4. **No more uploads without separate approval:** the 1344 × 756 baseline, the 2048 × 1152 version and the tiled fallback each need the user's **separate explicit approval**, based on the first results.
> 5. **Not authorised:** **no** permanent asset integration (no image IDs in the Loading Screen script or config), **no** script changes, **no** changes to saved Studio objects, **no** commits or pushes, and **no** publishing of the experience.
>
> **Test method (agreed 2026-12-12):** three separate checks:
> - **(a) full-screen presentation** at real device sizes, compared with a local copy resized to the same size;
> - **(b) native-pixel inspection** of small texture regions at one source pixel per screen unit, with the 1:1 chain verified (label size, capture size against `ViewportSize`, Windows scaling, region alignment) and compared as saved files at the same whole-number enlargement;
> - **(c) memory readings, as supporting evidence only, not proof** of shrinking.
>
> **Still to verify during the test, not assumed:** how `ImageRect` coordinates map to the uploaded image, whether Studio screenshots are pixel-exact, and whether a Restricted image loads in this unpublished place.
> - **Result (2026-12-12):** see **P-B8** below.

**P-B8, P-B7 test results** (run by Claude on 2026-12-12 under P-B7; **a test record, not a decision**)
> **Status:** the P-B7 test is **complete**. **Gate 3 is not passed** (no master approved) and **gate 4 is not passed**. The user reviews this evidence and decides separately. **Nothing was saved into the place, no script changed, nothing published or committed, and only the one approved image was uploaded.**
>
> Labels used: **✅ measured** (seen in Studio or computed from screenshots) · **📐 calculated** (arithmetic, not measured) · **❓ assumption or unverified**.
>
> **1. The asset**
> - **Uploaded by the user through Creator Dashboard** as a **Decal**, which created a separate **Image** asset. Only the Image works in an `ImageLabel`.
>   - **Image used for the test: `76660760485218`.** Its name is the **original filename**, "Frontier gemini generated upscayl 2x" (asset names are visible to others).
>   - Decal `97451288279689`, "FRONTIER Loading Screen Background Test A". **Not used in screens.**
>   - Both are owned by the user's account, moderation Approved. Revision time 2026-12-11 15:37 UTC.
> - **Privacy:** **Restricted**, and **FRONTIER (universe 10783733044) listed under Experiences with permission**, both **confirmed by the user in Creator Dashboard**. The Open Cloud asset API **doesn't return the privacy state**, so Claude couldn't confirm it independently.
> - **Earlier upload, not used:** Decal `121273670011353` with Image `75232453006257`. It still exists; keeping or archiving it is the user's call.
>
> **2. Loading in Studio**
> - ✅ **A Restricted image granted to FRONTIER loads and renders in this unpublished place.** It showed `IsLoaded = true`, fetch status `Success`, and the screenshot showed the picture drawn.
> - ✅ **Testing lesson:** the first load checks used a **hidden, fully transparent 10 × 10 label** through the Studio MCP command channel. They returned `Failure` for **both our image and a public Open Use control image** (Image `4969858203`, from the free decal "sky" by Ayzria), with **no error in Output**. **Visible, opaque labels, checked by screenshot, loaded both within about 1 second.**
>   - ❓ The exact cause isn't confirmed. The Roblox docs say textures of invisible images may be unloaded after preloading.
>   - **For future tests:** use visible, opaque images and verify with a screenshot.
>
> **3. Native-pixel inspection: the stored size is 1024 × 576**
> - ✅ **Roblox stores this image at 1024 × 576**, not the uploaded **2688 × 1512**, a reduction to about 38% per side. The evidence:
>   - picture regions asked for beyond x = 1024 or y = 576 come back as **streaks** (the edge pixel repeated);
>   - rectangles of 1024 × 576, 1344 × 756 and 2688 × 1512 **all show the same whole picture**;
>   - a region ending exactly at (1024, 576) shows **real picture to the last pixel**.
> - ✅ **`ImageRectOffset` and `ImageRectSize` use the stored 1024 × 576 pixels**, not the uploaded file's pixels. Rectangles past the edge are clamped. This answers P-B7's open question.
> - ✅ **The 1:1 chain is verified:**
>   - Windows display scaling is 100% (96 DPI);
>   - each label's `AbsoluteSize` equalled the requested size;
>   - the screenshot was the same size as `ViewportSize` (1506 × 586);
>   - the regions lined up with **zero pixel shift**.
> - ✅ **The 1:1 captures match a local 1024 × 576 bicubic resize of the source**, with an average colour difference of **1.51** (castle area) and **2.40** (lower-left grass) out of 255. That's about the noise of the JPEG screenshots.
> - ❓ **Not found in the Roblox docs:** no page stating this 1024 limit was found, so it's **measured, not documented**.
> - ❓ **Not tested:** the graphics quality was "Automatic". Whether a higher setting changes the stored size wasn't tested, but the exact cut at 1024 suggests a size fixed at upload.
> - ✅ This **confirms, by measurement, the "about 1024 px" limit P-B3 had left unverified**, at least for this upload.
>
> **4. Full-screen presentation** (Device Simulator; the image cover-fitted to the whole screen)
>
> | Screen | Quality (✅ measured against local copies resized to the same screen) | Framing |
> |---|---|---|
> | **1920 × 1080** (HD 1080) | **Softer than the source.** It is closer to a copy made from the 1024 version (average gap **1.84**) than one made from the full 2688 source (**3.26**). Fine-detail score: Roblox **2.62**, local-1024 **3.06**, full source **4.23**. Spires and windows are visibly blurrier than the source at 2× zoom | Full 16:9 frame, nothing trimmed |
> | **1366 × 768** (Average Windows) | The same pattern (**1.89** vs **3.03**) | Full frame |
> | **2560 × 1080**, centred | The same pattern (**1.82** vs **3.18**) | ⚠️ **The spire tip touches the top edge.** This confirms the reason for LS-D39 |
> | **2560 × 1080**, Option C imitation | The same pattern (**2.01** vs **3.09**) | **The whole spire is visible, with sky above it.** **Most of the foreground grass and the dark ground behind the rune position is trimmed.** Test balance only: 20% of the overflow trimmed from the top and 80% from the bottom. **This is not the tuned LS-D39 value** |
> | **iPad 9th gen (4:3)** | The same pattern (**1.81** vs **2.48**) | ⚠️ **The castle's right edge almost touches the frame**, and the **ruined arches are cut off**, as the Gemini draft review predicted |
> | **iPhone 16 Pro, Galaxy A06** (landscape) | **No visible loss:** both copies match equally (about **3.4–3.5** each). These screens use fewer points than 1024 across | Good framing: castle, arches and tree visible |
>
> - ❓ **How exact these comparisons are:** only the 1920 × 1080 capture came back at full size. The other screenshots were resized by the capture tool (2560 × 1080 came back as 1920 × 809, for example), and all screenshots are JPEG.
> - 📐 Desktop stretch: a 1024-wide image stretched to 1920 is **1.875×** and to 2560 is **2.5×**. On phones it is drawn smaller in points, but phones have 2–4 physical pixels per point, so on the physical screen it is still magnified.
> - **Phones:** the test screen sat inside the device safe area (A06: 705 × 338; iPhone 16 Pro: 750 × 401). How the real screen covers the notch area is a Stage B implementation detail, **not decided here**.
>
> **5. Texture memory: ⚠️ inconclusive**
> - ✅ `Stats:GetMemoryUsageMbForTag(GraphicsTexture)` stayed at **46.43 MB** with the image shown, hidden, removed and shown full-screen. **This reading can't isolate one image in Studio.**
> - 📐 1024 × 576 × 4 bytes ≈ **2.3 MB** decoded, about **3 MB** with mipmaps. ❓ Compression is unverified.
> - 📐 The earlier **16.3 MB** figure for 2688 × 1512 **doesn't apply**, because Roblox doesn't keep that size. The **~230 MB estimate for seven 3840 × 2160 layers** (step 3 below) **no longer applies** in that form either: each image would be stored at most 1024 px on its longest side.
>
> **6. Consequences, ❓ for the user's review (nothing decided)**
> - **The 2× upscale gains nothing in Roblox:** even the original 1344 × 756 Gemini file would be stored at 1024 × 576.
> - **Sharper desktop backgrounds would need several images** (for example the 2×2 tiled fallback, P-B7 item 4, which needs separate approval), or **accepting** the softness, or **designing the layers around** the limit.
> - **P-B3's** final resolution, tiling and per-layer cropping are still to be decided, **now with this measurement**.
> - The cropping issues above (21:9 spire, 4:3 castle margin and arches) are **unchanged** from the Gemini draft review. They are framing questions for the master image (gate 3) and the LS-D39 tuning.
>
> **7. Studio after the test**
> - Device Simulator back to **no device**. Scaling mode unchanged (**Scale to Physical Size**), graphics quality unchanged (all **Automatic**, mode "Selected device"), toolbar open as at the start, orientation never changed.
> - **No test objects left.** Every test object was created in Play mode and removed when Play stopped.
> - **Evidence:** screenshots and comparison crops are in Claude's temporary folder only. They're **not saved in the vault**.

**P-B9, 2×2 tiled background prototype** (run by Claude on 2026-12-12 at the user's request; **a test record, not a decision**)
> - **Tiles:** the 2× candidate split into four exact 1344 × 756 PNGs (pixel-checked against the source; the candidate itself unchanged), in `Assets/LoadingScreen/Tiles 2x2/`. **Uploaded by the user** via Creator Dashboard as Restricted, FRONTIER granted.
>   - **Image IDs:** TopLeft `90642274921971` · TopRight `117052355236463` · BottomLeft `111541809199173` · BottomRight `97585554741312`. (The Decal IDs, `116888910312645`, `92906295366728`, `108648656450376`, `102806409880981`, don't load in an `ImageLabel`.)
> - ✅ **All four load in the unpublished place** (about 2.6 s for the first load).
> - ✅ **Stored size, read directly with `AssetService:CreateEditableImageAsync`: every tile is 1024 × 576** (and the single image too). So the tiled background holds **2048 × 1152**, four times the pixels of the single image.
> - ✅ **Clearly sharper on desktop.** At 1920 and 2560 wide, the castle's spires, windows and cliff are visibly crisper than the single image (screenshots 1 and 2).
> - ✅ **Seamless.** No visible line or gap at the tile cross at 1:1, at 1440p scale, at 4× magnification, or at a fractional size (3440 × 1440, tiles 1720 × 967.5); a magenta backing showed through nowhere.
> - ✅ **Framing is identical** to the single image at 16:9, 21:9 and 4:3 (same cover fit). The 21:9 spire and 4:3 margin issues are unchanged (LS-D39 and the master image deal with them).
> - 📐 **Memory:** about 9.4 MB decoded for four tiles vs about 2.3 MB for one image (not measured).
> - **Method:** Play mode only, a temporary `ScreenGui` in PlayerGui; nothing saved into the place, production loading screen untouched. Screenshots in `Assets/LoadingScreen/Tiles 2x2/Test screenshots/`.
> - **Recommendation (Claude):** use 2×2 tiles for the **background plate**, so the 1024 limit (L15) is solved by tiling, not by accepting softness.
>
> ✅ **Decision (the user, 2026-12-12): P-B9 accepted. The background plate is built from 2×2 tiles.** This settles P-B3 for the background: **four 1344 × 756 tiles** cut from the 2688 × 1512 image (each stored at 1024 × 576), placed as four quarters of the existing 16:9 cover frame. The tiles above are cut from the **candidate**: if the approved master (gate 3) differs from it, the master is re-cut and re-uploaded the same way. The other pieces (clouds, mist, tree, logo, rune) are smaller and are sized when they're made.

**P-B10, master approved and first real build** (2026-12-12)
> - ✅ **Gate 3 passed (the user, 2026-12-12):** the 2× candidate **is the approved master**, with the documented compromises accepted (busy lower-left, clouds tangled with the spires, tight 4:3 margin and arches cut). So the P-B9 tiles are **final**.
> - **Scenery pieces (P-B4), decided while building (Claude; within P-B4's own fallbacks):**
>   - **Tree: stays painted into the background and doesn't sway.** It's against the bright sun-lit sky with no clean edge, and swaying it would need the sky behind it repainted. This is P-B4's stated fallback.
>   - **Clouds: the painted clouds stay in the background**, because they overlap the spires and can't be lifted out cleanly. The **drifting movement (LS-D32)** comes from a **separate layer of soft cloud wisps**, made locally (no credits) and drifting slowly over the painted sky.
>   - **Mist: made locally as P-B4 planned:** a soft haze band that tiles seamlessly left to right, drifting the other way across the valley and slowly thickening and thinning.
>   - Both are pure white with soft transparency (no dark halos), 1024 × 256 each, in `Assets/LoadingScreen/Motion layers/` with a preview over the master. ⏳ **They need uploading by the user** (Restricted, FRONTIER granted); then their Image IDs go in `ASSETS.Clouds` and `ASSETS.Mist`. Until then those layers are simply left out.
> - ✅ **Built in `ReplicatedFirst.LoadingScreen` (gate 7 for the background, approved by the user 2026-12-12):**
>   - the **four tiles** replace the drawn sky, far landscape, valley, ground and tree stand-ins;
>   - **LS-D39:** on screens wider than 16:9 only **20%** of the trim comes off the top (`TOP_TRIM_SHARE`, tuned value still open);
>   - cloud and mist layers are left out while they have no image (no ugly stand-ins over real art);
>   - the scenery now needs no fade of its own: the veil covers it until every image has loaded; the logo and rune (above the veil) still fade in;
>   - **unchanged:** the four completion conditions, the read-only `DataStatus` check, `LoadingComplete`, the temporary hand-off (L12), Reduced Motion, and the logo and rune stand-ins (still `shortcut:`).
> - ✅ **Tested in Play (2026-12-12):**
>   - **16:9 (HD 1080):** full scene, crisp, no seams. **21:9 (2560 × 1080):** the whole spire visible with sky above it (LS-D39 works); the rune now sits over the lighter valley instead of dark ground (as P-B6 predicted; check its readability when the real rune is made). **4:3 (iPad 9th gen):** whole castle visible, tight right margin, arches cut (accepted).
>   - Loading completes after 2.5 s (the minimum time); no errors from FRONTIER's scripts. A warning about asset `203785492` comes from outside FRONTIER's scripts (not ours).
>   - **Regression: 72/72 passed.**
>   - Screenshots: `Assets/LoadingScreen/Stage B screenshots/`. The Device Simulator was reset to no device and the temporary 21:9 device removed.
> - **Not yet tested:** slow, failed and locked loads with the new art (the loading logic didn't change); a real phone (LT10).

**P-B11, cloud wisps and mist added** (2026-12-12)
> - **Uploaded by the user** (Restricted, FRONTIER granted). ⚠️ The IDs sent were **Decal IDs, with the two labels swapped**; the asset names and the pictures (checked on screen) agree:
>   - **Cloud wisps:** Decal `130051105484752` → **Image `88528086897544`**;
>   - **Mist:** Decal `108363918690363` → **Image `111902112227557`**.
> - ✅ **Isolated test first** (Play only, a throwaway copy of the scene): both load in under 1 s; they blend naturally (white, soft, no halos); in 15 s on a 1506-px screen the wisps drifted 251 px left and the mist 162 px right; 87 fps.
> - ✅ **Then built in:** the two Image IDs in `ASSETS.Clouds` and `ASSETS.Mist`. No other code changed.
> - ✅ **Live tests** (for steady screenshots, an unsaved Play-only copy of the real script with a 60 s minimum time):
>   - 16:9, 21:9 and 4:3: wisps in the sky, mist over the valley and lake, nothing covering the castle; no visible loop seam;
>   - both layers move (wisps left, mist right) and the mist breathes (transparency 0.11 → 0.01 over 5 s); all 8 images loaded;
>   - **171 fps**, worst frame 23.7 ms (Studio PC); `GraphicsTexture` 75.7 MB (supporting only; it can't isolate the screen). 📐 Calculated: about 11 MB decoded (4 tiles + 2 motion layers);
>   - the real screen completes after 2.5 s with no image warnings; **regression 72/72**.
> - **Not tested:** Reduced Motion with the new layers (the code path is unchanged: still scenery, gentle rune); a slow connection (LT2); a real phone (LT10).
> - Screenshots 4–9 in `Assets/LoadingScreen/Stage B screenshots/`.

**P-B12, the rune: drawn locally, "Celestial Radiant"** (2026-12-12, [[Loading Screen]] LS-D50)
> - **Method changed by the user:** drawn locally from exact geometry instead of an AI image (LS-D34). No credits; perfectly symmetrical.
> - **How it was chosen:** Studio can't show an image before it's uploaded (EditableImage is switched off in FRONTIER's settings and stays off), so each design was placed on a **live Studio capture** of the loading screen (rune hidden) at the planned size and position, glow at full strength. Round 1: Minimal, Ornate, Ancient, Celestial → Celestial. Round 2: Slender, Radiant, Bold → **Radiant**. Comparison sheets in `Assets/LoadingScreen/Rune/Variations/`.
> - **Files for upload:** `Assets/LoadingScreen/Rune/FRONTIER LS Rune Lines.png` (1024 × 614, gold) and `FRONTIER LS Rune Glow.png` (512 × 307, white). Made by `rune_variations.py final`; restyling = change the settings and run it again.
> - **Code (Studio, `ReplicatedFirst.LoadingScreen`), ready before upload:**
>   - a `RUNE` settings table: 5:3 frame, 16.5% of the screen height (diamond about 11%), bottom edge 90% down (LS-D48), glow tint `#E59A2E` (LS-D46), pulse values (LS-D49);
>   - `ASSETS.Rune` (lines) and `ASSETS.RuneGlow` (glow); nil = the drawn stand-in, which now sits in the new frame;
>   - the pulse runs on its own: normal 1.5 s each way, glow 100–40%, lines 100–88%; Reduced Motion 2.5 s, glow 100–70%, lines steady;
>   - the rune images fade in with the logo and only then start pulsing; the hand-off stops the pulse.
> - ✅ **Checked:** compiles; the stand-in still works in the new frame (16.5% of the height, bottom at 90%); the stand-in's lines dim 0–0.12 while its glow carries the pulse.
> - **Uploaded by the user** (Restricted, FRONTIER granted). The IDs sent were Decal IDs; names and pictures agree (checked on screen):
>   - **Lines:** Decal `122008845972303` → **Image `73190711464370`**;
>   - **Glow:** Decal `140559169593941` → **Image `136011529938217`**.
> - ✅ **Built in:** both Image IDs in `ASSETS.Rune` and `ASSETS.RuneGlow`. No other change; the Radiant design is unchanged.
> - ✅ **Live tests** (steady screenshots from an unsaved Play-only copy of the real script, held for 120 s):
>   - **16:9 (HD 1080):** 296 × 178 frame; diamond **11.0%** of the height, whole rune 15.5% of the width, bottom edge at **90.0%**, centred. The live rune matches the chosen preview (same thickness and glow, checked side by side at 3×);
>   - **21:9 (2560 × 1080):** the same pixel size (it follows the height); it sits over the valley trees and stays readable thanks to the glow;
>   - **4:3 (iPad 9th gen):** diamond 11.0% of the height, 19.8% of the width, bottom at 90%;
>   - **Phone (iPhone 14, 843 × 388 points):** the diamond is **42 points** tall (LS-D48 expects 40–45), clear of the home-indicator bar. ⚠️ The main lines are **1.5 points** thick, slightly under LS-D48's "about 2" (about 4.5 real pixels on this 3× screen, and they read clearly). **Not changed** (the user: don't change Radiant); revisit with the logo's line thickness;
>   - **Pulse:** glow strength **40–100%**, lines **88–100%**, turning every **1.5 s** (a 3 s breath), LS-D49;
>   - **Reduced Motion** (forced on in a Play-only copy, because the real setting is read-only): glow **70–100%**, lines **completely steady**, turning every **2.5 s**; the scenery stays still;
>   - the rune fades in with the logo (visible after about 1 s) and then pulses; the real screen completes after 2.5 s with no image warnings; **regression 72/72**.
> - **Not tested:** Reduced Motion switched by hand in Roblox's settings (as in LT7/LT8), a slow connection (LT2), a real phone (LT10).
> - Screenshots 10–15 in `Assets/LoadingScreen/Stage B screenshots/`.

**P-B13, the logo: drawn locally, "Crest A3 Fine detail"** (2026-12-12, [[Loading Screen]] LS-D51)
> - **Method changed by the user:** drawn locally like the rune (P-B12) instead of P-B1's AI attempts. No credits; the lettering comes from a real font, so every letter is correct.
> - **How it was chosen:** each design placed on a **live Studio capture** of the loading screen (logo hidden, Radiant visible) at the planned size and position, with actual-size, 2× close-up and phone-size sheets. Round 1: five concepts → **Crest**. Round 2: five Crest variations → **Classic**. Round 3: three refinements → **Fine detail**. Sheets in `Assets/LoadingScreen/Logo/Concepts/`.
> - **File for upload:** `Assets/LoadingScreen/Logo/FRONTIER LS Logo.png` (1024 × 342, transparent, soft shadow included; Roblox's 1024 px limit, [[Bugs]] L15). Made by `logo_concepts.py final`. Placed back at its planned box, it matches the chosen preview (`Final A3 - preview vs export (2x).jpg`).
> - **Font:** Accanthis ADF Std, which ships with Roblox. The upload is a picture of the letters, so the font file itself isn't shared. ✅ Licence checked 2026-12-12 (P-B14, task 1): GPL v2 or later with font exception; our use is permitted.
> - **Planned placement (built in after the upload, then tuned on screen, LS-D43):** an ImageLabel, `ScaleType` Fit, anchored top centre, **47% of the width × 28% of the height**, top at **5.8%**. Fit keeps the shape: on 16:9 it fills that box, on wider screens the height sets its size (so it never grows past 28% of the height), and on 4:3 and phones the width does. To check live: the gap below Roblox's top bar, and the needle's end on phones (LS-D43).
> - **Uploaded by the user** (Restricted, FRONTIER granted). The ID sent was a Decal ID: Decal `125460870867349` "FRONTIER LS Logo" → **Image `125428080534356`**. Checked on screen: the complete A3 logo; loaded in 0.82 s.
> - ✅ **Built in:** the Image ID in `ASSETS.Logo`, and a `LOGO` settings table (`aspect` 1024/342, `top` 0.058, `width` 0.4674, `height` 0.2778). The logo keeps its shape with a `UIAspectRatioConstraint` (FitWithinMaxSize), top edge fixed. It fades in like the rune; no other change.
> - ✅ **Live tests** (steady screenshots from an unsaved Play-only copy of the real script, held for 120 s; the real screen showed the image logo and faded it in, visible after 0.94 s):
>   - **16:9 (HD 1080):** 896 × 299, 46.7% of the width, top 5.8%, needle ending 33.6% down, centred. Matches the chosen preview;
>   - **21:9 (2560 × 1080):** the same pixel size (the height sets it), 35.1% of the width, clear of the castle;
>   - **4:3 (iPad 9th gen):** 504 × 168, 46.7% of the width (the width sets it), top 5.8%, needle ending 26.6% down;
>   - **Phone (iPhone 14, 843 × 388 points):** 322 × 107 points, 38.3% of the width, exactly centred on the full screen (notch side included), top 22 points down, beside Roblox's buttons rather than under them; needle ending 33.6% down, far above the rune (top at 285 points). As expected, the inner ring merges into the outer ring at this size (LS-D51);
>   - the real screen completes after 2.5 s with no image warnings; **regression 72/72** (287.9 s).
> - **Not tested:** a real phone (LT10), a slow connection (LT2).
> - Screenshots 16–19 in `Assets/LoadingScreen/Stage B screenshots/`.

**P-B14, final validation** (2026-12-12; requested by the user: validation only, no redesign or new features)
> - **Task 1, font licence: ✅ checked.**
>   - **The file used:** `AccanthisADFStd-Regular.otf` from Roblox's `content/fonts` (51,728 bytes, SHA-256 `1b1dc599…63ed89`; identical in all 26 installed Roblox versions). Roblox ships no separate notice file for it.
>   - **The font's own name table:** "Copyright © Arkandis Digital Foundry under the GNU General Public License V2 and later, with font exception." · "The use of this font is granted subject to the GNU General Public License with font exception." · "Accanthis is a trademark of ADF." · designer Hirwen Harendal (CTAN spells it Hirwin), version 1.008.
>   - **The package's own notice:** CTAN `fonts/accanthis/doc/NOTICE.txt` (read on the AARNet mirror, https://mirror.aarnet.edu.au/pub/CTAN/fonts/accanthis/doc/NOTICE.txt) says the same: GPL version 2 or later, with font exception. The exception says a document that uses the font, even with the font or unaltered parts of it embedded, does not become GPL-covered because of the font. `doc/COPYING` is the standard GPL v2. ADF's page http://arkandis.tuxfamily.org/adffonts.html repeats the licence. CTAN's package page also lists LPPL (for the TeX support files, not the font).
>   - **What it means for FRONTIER** (a reasonable reading of the licence, not legal advice): we don't distribute or change the font file; we use a **picture** of its letters inside our logo. The GPL places no limits on *using* a font, including commercially, and the font exception makes clear that a work made with the font isn't pulled under the GPL. So **commercial use in FRONTIER is permitted**, with **no attribution requirement** and **no obligation to share FRONTIER's files**. The GPL's conditions (licence text, source) apply only if we ever distribute the font file itself, which we don't. We don't use the name "Accanthis" (ADF's trademark) anywhere in the game. No source discusses rasterised logos specifically; the font exception is the closest term and covers it.
> - **Task 2, real phone: ✅ passed (reported by the user).** After the private test publish (see below) the user played FRONTIER on their own phone and reported that everything looked good: background framing, logo, rune and motion, readability, Roblox's buttons and the change into gameplay. Frame rate wasn't measured on the phone (LT10 rests on the user's view plus 171 fps in Studio).
> - **Task 3, slow connection: ⚠️ partly passed, one genuine issue.**
>   - **Slow server connection** (Studio Network Simulator, "Bad Connection (3G)": 150/180 ms delay, 70/90 ms jitter, 0.5% loss; measured ping 366 ms): the real screen completed after **3.1 s** (2.5 s normally), no warnings or errors, Roblox's interface returned, the character spawned. The simulator was reset to off afterwards (it was off before). Note: the simulator delays client–server traffic only, **not image downloads**, so images were tested separately below.
>   - **Missing images (LT6)**, Play-only copy with the logo and rune-lines IDs pointing at a non-image asset: two warnings in Output (`Image didn't load (Failure)`), the screen still completed and handed off. The player would see the scenery and the rune's glow, with **no logo and no rune lines**. Acceptable: it only happens if an uploaded image is removed or moderated.
>   - **Late images (LT2)**, Play-only copy holding the images back 8 s: the plain sky gradient shows (no logo, no rune) until they arrive, then **the artwork only flashes**: logo up to about 80%, rune never shown, screen gone 1.75 s later. ❌ **Genuine issue, recorded as [[Bugs]] #3**; not fixed (needs the user's approval).
>   - The game view after the hand-off looked dark in Studio's screen capture, with and without the simulator, while the character, camera and 29 parts were all present: a capture-tool limitation, not a loading-screen problem.
> - **Task 4, L16 in the normal Roblox client: ✅ passed (reported by the user).** In the normal Roblox player the user reported no problem with the loading screen, so no zoom. This confirms L16 was Studio's play window widening, not the loading screen. [[Bugs]] L16 resolved.
> - **Bugs #3 fix (approved by the user as a minimal fix, 2026-12-12):** one setting, `ARTWORK_HOLD_SECONDS = 1`, and the minimum-time step now waits for whichever is later: the 2.5 s minimum (unchanged) or the moment the logo and rune have **finished their 1 s fade-in and stayed fully visible for 1 s**. Nothing else changed (missing-image handling, Reduced Motion, animations, hand-off, layout).
>   - **Late images** (held back 8 s): fully faded in at 8.97 s (logo and rune lines both reach 100%), the rune starts pulsing, `LoadingComplete` at 10.09 s (**1.1 s fully visible**), then the usual hand-off; removed at 11.92 s. ✅
>   - **Normal loads:** the real screen now completes at **3.4–3.5 s** in Studio (five joins: 3.8, 3.5, 3.4, 3.5, 3.5 s). The images take about 1.4–1.5 s to arrive on a Studio join, so the new hold applies; before the fix those joins ended at 2.5 s, just as the artwork finished fading in. With the images already cached they finish at once and the **2.5 s minimum applies exactly** (measured 2.52 s). ✅ (trade-off noted for the user)
>   - **Missing images:** two warnings, completes at 2.52 s, hands off. ✅
>   - **Reduced Motion** (forced in a copy): clouds still, rune lines steady, glow 70–100%. **Normal motion:** clouds drift left, mist right, lines 88–100%, glow 40–100%. ✅ Unchanged (LS-D49).
>   - **Aspect ratios:** 16:9 logo 896 × 299 / rune 296 × 178; 21:9 897 × 299 / 296 × 178; 4:3 504 × 168 / 222 × 133; iPhone 14 322 × 107 / 106 × 64. Identical to P-B12 and P-B13. ✅
>   - **Regression 72/72** (287.8 s), no failures or errors. Studio reset afterwards (default device, no custom devices, no test copies, network simulator off).
> - **Private test publish (the user's decision, 2026-12-12):** before publishing, Git matched GitHub (`79ea815`), and the experience was still private (an anonymous look-up showed no title or creator). Claude saved Studio as **place version 33** ("Before private test publish…") as a restore point; **the user published** from Studio (Claude's tools can save but not publish). The build also contains Phase 2 Component 1's code, **still not accepted**: its race roller isn't called by anything live; its only live effect is three extra fields (race, rerolls, pity) filled into saves. The user accepted that their own real save in `PlayerData` gets those fields. FRONTIER stays private (TD21).
> - **Result: ✅ all four tasks pass. The Loading Screen phase is CLOSED (2026-12-12)**, at the user's instruction ("once all four tasks pass… close the Loading Screen phase"). LS Stage D docs done: [[Decisions]] TD22, [[LoadingScreen]] script note, [[DataController]] archived, [[Architecture]], [[Player Data]], [[Player Experience]] journeys, [[Systems Index]], [[Tests - Loading Screen Stage B and Validation]].
> - **Still open after closure (none block it):** [[Bugs]] L12 (temporary hand-off until the Main Menu), L14 (stale DataService comment), L4 (kick box on a phone), the LS-D16 revisit after real playtests.

**1. Scenery**
- **Step 1, master image** (gate 2: generation authorised):
  - **Reference:** the concept's second panel, with the logo, rune and caption bar removed.
  - **The prompt follows the decisions:** a close remake (LS-D18) · the castle at about 60–82% of the width, with the right side continued naturally (LS-D35) · calm areas behind the logo, rune and lower-left (LS-D36) · no banners or crests (LS-D37) · Neva's colour and atmosphere, with the painted style kept (LS-D38) · no sun rays (LS-D32) · no particles, text, logo or rune.
  - **Size:** 16:9, as large as the generator gives up to **3840×2160**, confirmed before generating.
  - **Guide-line check before the user's review:** guide lines drawn on a preview copy in Claude's temporary folder: the middle-75% lines, the 4:3 crop, and the 21:9 crop trimmed mostly from the bottom (LS-D39). That shows whether the castle, including the spire, meets the rules.
  - **Master-image checklist** (gate 3: the user approves): the composition matches the concept · the castle is within about 60–82% · the right-side fill looks natural · the calm areas are there · no banners, crests, text, sun rays or particles · the painted style is kept, with Neva's colour · some sky above the spire.
- **Step 2, test image (R-D3):**
  - One layer at a few candidate sizes, with the edge colours filled outward to avoid dark halos.
  - **Gate 4: ask permission, then upload.** Check sharpness and halos in Studio at desktop size, and in a 4:3 view.
  - **The result fixes (P-B3):** the final layer size, whether layers need tiling, and the memory budget.
- **Step 3, the 7 layers** (LS-D32). ✏️ *2026-12-12: produced as **four pieces** under **P-B4** above (background plate, clouds, locally drawn mist, tree only if clean). The bullets below still apply to those pieces.*
  - Cut from the master, with hidden parts filled in.
  - **Clouds and mist** are made as **strips that repeat seamlessly** left-to-right. The seam is checked by placing two copies side by side on a local preview.
  - **The tree is separated only if it cuts out cleanly**; otherwise the master's quality comes first.
  - **Each layer is cropped to the area it actually covers** to save memory (for example, the far-landscape layer is only a band of the screen). ⚠️ **UNVERIFIED estimate (Claude's own):** seven full 3840×2160 images would take very roughly **230 MB** of memory once decoded, too much for a modest phone. **Confirmed or corrected by the test image and testing.** ✏️ *2026-12-12: **P-B8** measured that Roblox stored the 2688 × 1512 test image at **1024 × 576**, so this estimate no longer applies in this form; the layer budget is still to be redone (P-B3).*
  - **Before the user's review:** all layers reassembled on a local preview and compared with the master, so nothing is misaligned or missing (gate 5).
  - **Device cropping:** the existing scene frame keeps every layer lined up. The tree and rock may be cropped at the edges (LS-D35), and ultrawide screens trim mostly from the bottom (LS-D39, a small code change in this stage).

**2. Logo** (LS-D40 to LS-D43, LS-D33)
- **Made by P-B1:** L1 first: the letters, simplified compass star, warm silver and soft shadow in one image, with **every letter of "FRONTIER" checked** for warping or misspelling, and a few attempts at most. Then L2 if needed.
- **Export:**
  - a transparent PNG with the edge colours filled outward, and the soft shadow included;
  - the lettering about 40% of a 3840-wide screen (about 1500 px), on a canvas roughly 2048 px wide, **adjusted after the test-image result**;
  - the needle shortened, and the lines thick enough for phones.
- **Readability check:** first on local previews over the master at desktop, 4:3 tablet and phone sizes; after upload, in the Device Simulator. A thin outline is tried only if needed (LS-D33). Reviewed at gate 5.

**3. Rune** (LS-D45 to LS-D49)
- **Lines:** an AI image from the concept's rune, harmonised with the logo, with a tiny centre star (LS-D34, LS-D45, LS-D46). **If the result comes out uneven, LS-D34's fallback applies** (built from simple shapes). A transparent PNG at about 2× its largest on-screen size (roughly 640×280), adjusted after the test-image result.
- **Glow (P-B2):** a neutral-white soft diamond haze made locally, tinted amber in Roblox.
- **Pulse, implemented in this stage's code changes** (LS-D49), updating the Stage A code:
  - **Normal:** the glow fades between 100% and 40% strength and the lines between 100% and 88%, with smooth easing, 1.5 s each way.
  - **Reduced Motion:** the glow between 100% and 70%, 2.5 s each way; the lines steady.
  - **Size and position:** the size follows the screen height, at about 88–90% down the screen (LS-D48).

**4. Preparing for the interface** (limited to the approved shared styling decisions)
- **The loading screen has no buttons or body text**, so UI-D1 to UI-D5 **aren't built in this stage**; they're applied when the Main Menu is built. **No shared style module is created and no screen layouts are settled now.**
- **How the decisions translate into Roblox** (recorded for later):
  - UI-D1: the button background colour `#1B2433`, transparency about 0.45–0.6;
  - UI-D2: a `UIStroke` outline in warm silver;
  - UI-D4: text colour `#F3EEE3`, a text shadow where needed;
  - UI-D5: minimum and maximum text sizes with `UITextSizeConstraint`, and safe areas with `ScreenInsets`;
  - UI-D3: dividers drawn with a fading `UIGradient`, so **no image is needed** for the tapered ends.
- **Font check (UI-D4), during production planning:** list Roblox's current fonts from Studio (read-only), then compare samples on a temporary test screen. **That is a Studio change and needs the user's permission** when it comes.

**5. Testing (LS Stage C, section 8):**
- logo readability at three sizes;
- halos around cut-outs, and the cloud and mist loop seams;
- the castle and spire on 4:3 and 21:9;
- LT2 slow connection with real images; LT9 devices; Reduced Motion;
- a memory check;
- a repeat of the regression suite;
- LT10 phone performance stays a real-device test.

**6. Approval gates: nothing happens without the user's yes**
1. ✅ Approve this plan (2026-12-12).
2. **Authorise generation** (uses the user's credits); Claude checks and reports the costs first.
3. Approve the master image.
4. **Permission to upload the test image.**
5. Approve the layers, logo and rune.
6. **Permission for the final uploads.**
7. **Authorise the code changes:** the image IDs, the glow layer and pulse values, the rune's size and position, and the ultrawide trim. These are the planned LS Stage B work, so they don't reopen Stage A.

✏️ *2026-12-12: **P-B7** above records an approved exception, a limited candidate technical test before gate 3. It **doesn't change these gates**, **doesn't approve the master** and **doesn't pass gate 4**. Its results are in **P-B8** (also not a gate pass). The sharpness question gate 4 was for is answered by P-B8 and P-B9: the background uses 2×2 tiles (the user, 2026-12-12)).*

**7. Main risks**
- **Sharpness and memory** (both ⚠️ unverified): settled by the test image, with tiling or smaller layers as the fallback. ✏️ *2026-12-12: settled: images are stored at 1024 px at most (P-B8); the background uses 2×2 tiles (P-B9), about 9.4 MB decoded (calculated).*
- **AI lettering:** handled by P-B1's fallback (L2).
- **Seamless loops and clean cut-outs:** the hardest parts for AI art. If the tree won't cut out cleanly, the master's quality comes first (LS-D32).
- **Moderation:** an image shows blank until Roblox approves it; the temporary background covers that.
- **Credits:** costs aren't known yet; checked at gate 2.

**LS Stage C: tests (section 8). LS Stage D: docs and closure (section 9).**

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
