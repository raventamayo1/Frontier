---
type: system
status: design
tags: [system, ui, main-menu, phase-2]
---
# 🏰 Main Menu (design specification)

Back to: [[Systems Index|Systems]] · [[00 Start Here]] · Related: [[Player Experience]] · [[Phase 2 Plan]] · [[UI Reference Library]] · [[Decisions]]

> **Status: 🎨 in design (started 2026-12-11).** The first screen built under the screen-by-screen approach ([[Player Experience#9. How screens get built]]): **1. design ← we are here** · 2. document · 3. architecture review · 4. implementation plan.
> Nothing is built. No code until the plan is approved.

Labels: ✅ **DECIDED** · 🧭 **DIRECTION** (intended, details may change) · ❓ **OPEN**.

## What it does
The first screen every player sees, new or returning. It sets FRONTIER's mood and leads into **Character Selection** ([[Player Experience#1. Player journeys]]).

## How the player uses it
1. The Main Menu appears.
2. They press **PLAY** → **Character Selection**.
3. Optionally: the **Settings** icon in a corner, or **Credits** through a secondary menu.

---

## Decisions ✅ (the user, 2026-12-11)
| # | Decision | Reference |
|---|---|---|
| MM-D1 | **Full-screen fantasy landscape background.** | [[Ref - Misty Castle Landscape Menu]] · [[Ref - Celestoria Sunlit Valley Title Screen]] · [[Ref - Titan Quest II Main Menu]] |
| MM-D2 | **FRONTIER logo centred near the top.** | [[Ref - The Bound Ones Play Button and Layout]] · [[Ref - Neva Minimal Centred Title Screen]] |
| MM-D3 | **PLAY button positioned similarly to Nimian Legends.** | [[Ref - Nimian Legends Start Button Positioning]] |
| MM-D4 | **A thin, elegant, outlined rectangular PLAY button with clearly visible PLAY text**, styled similarly to The Bound Ones. | [[Ref - The Bound Ones Play Button and Layout]] |
| MM-D5 | **Settings through a small corner icon.** | — |
| MM-D6 | **Credits through a secondary menu.** | — |
| MM-D7 | **Minimal interface, with PLAY as the only prominent option.** | [[Ref - The Bound Ones Play Button and Layout]] · [[Ref - Neva Minimal Centred Title Screen]] |
| MM-D8 | **Overall feel: peaceful, atmospheric and adventurous fantasy.** | all six references |
| MM-D9 | **Primary reference for layout and button styling: The Bound Ones. Reference for button positioning: Nimian Legends.** | — |

**Guiding visual direction (2026-12-12):** the Main Menu follows the same direction as the Loading Screen, [[Loading Screen]] **LS-D38**: the approved concept as the foundation, Neva for colour and atmosphere, Nimian Legends for immersion, and The Bound Ones for the interface (layout, thin outlined buttons, typography). It also shares FRONTIER's **recurring motif**, LS-D44: **a four-pointed star with thin horizontal lines**, already in the logo and the loading rune, used in the interface **naturally where it improves the design, never forced into every element** (🧭, decided when the UI is designed). The shared interface style is in [[UI Style]].

**Already decided elsewhere:**
- PLAY leads to **Character Selection**, for new and returning players alike ([[Player Experience]] §1).
- Never copy another game's art, logo or scenery; references are for ideas only ([[Game Design Document]] originality note, [[UI Reference Library]]).

## References
| Reference | What we take from it |
|---|---|
| [[Ref - The Bound Ones Play Button and Layout]] ⭐ | Layout, button style, PLAY as the only prominent option |
| [[Ref - Nimian Legends Start Button Positioning]] ⭐ | Where PLAY sits |
| [[Ref - Misty Castle Landscape Menu]] | Full-screen landscape, peaceful atmosphere |
| [[Ref - Titan Quest II Main Menu]] | Adventurous landscape; thin outlined buttons (supporting) |
| [[Ref - Celestoria Sunlit Valley Title Screen]] | Peaceful and adventurous mood, landscape |
| [[Ref - Neva Minimal Centred Title Screen]] | Centred logo, minimal interface |
| [[Ref - FRONTIER Background 2x Upscale Candidate]] | The Loading Screen's background candidate; its scenery stays behind the menu (LS-D23). Source: [[Ref - FRONTIER Gemini Background Draft 1]] |

---

## Open questions ❓
| # | Question | Notes |
|---|---|---|
| MM-Q1 | **Exact PLAY position.** The Bound Ones (layout reference) centres its button under the title; Nimian Legends (position reference) puts it on the left, below its title. With FRONTIER's logo centred, does PLAY sit left of centre (as in Nimian Legends), or somewhere else? | The two references differ here, so this needs the user's call. |
| MM-Q2 | **Button details:** angled corners or straight? see-through fill or outline only? colours? font? hover and press effects? | The Bound Ones' button has angled corners and a gold fill; only "thin, elegant, outlined, rectangular, clear text" is decided. |
| MM-Q3 | **Background type:** ✏️ *2026-12-12: motion tweaks A and B planned for when the menu is built (see To do).* ✅ *mostly answered 2026-12-11:* the Main Menu keeps the **Loading Screen's scenery** (the same layered, gently moving remake of the concept), because the loading screen turns straight into the menu ([[Loading Screen]] LS-D17, LS-D18, LS-D23). ❓ *Still open:* any Main Menu-specific change to the scene (for example, whether anything moves differently once the menu appears). | |
| ~~MM-Q4~~ | ~~The FRONTIER logo~~ ✅ **The same logo as the Loading Screen, based on the concept's logo** (silver serif lettering with a compass-star emblem; [[Loading Screen]] LS-D19, 2026-12-11). How it's produced and its exact colours and outline stay open there. | |
| MM-Q5 | **Settings icon:** which corner, and what Settings contains. | Roblox's own top-bar buttons take some corner space (see architecture). |
| MM-Q6 | **The secondary menu:** how is it opened, where is it, and what else is in it besides Credits? | |
| ~~MM-Q7~~ | ~~Loading: does the menu appear before the save is ready?~~ ✅ **No.** The [[Loading Screen]] stays up until the game, the menu's images **and** the save are all ready, so the Main Menu always appears complete and **PLAY always works straight away** ([[Loading Screen]] LS-D15, 2026-12-11). | |
| MM-Q8 | **Music and sound** on the menu. | The Loading Screen is silent for now, and **its sound is decided here, together with the menu's**, because the scenery carries straight on into the menu ([[Loading Screen]] LS-D24, 2026-12-11). |
| MM-Q9 | **Roblox's own interface** (chat, player list) on the menu: shown or hidden? | It's hidden during loading, and stays hidden through the hand-off until this question is answered ([[Loading Screen]] LS-D26, LS-D27, 2026-12-11). Roblox's menu button can never be hidden. |
| MM-Q10 | **The transition** from PLAY into Character Selection (fade, camera move…). | |
| MM-Q11 | **Phone, tablet and console layouts:** the same layout scaled, or adjusted per device? | |
| MM-Q12 | **Small extras** such as a version number. | Seen in Nimian Legends and Titan Quest II; not decided. |

---

## Architecture considerations (for step 3, not decided)
*Facts about the current project, plus points the architecture review must settle. Nothing here is a decision.*
- **Client-side screen.** The menu is UI on the player's device, built as a client Controller started by the existing Loader ([[Project Structure]]). Pressing PLAY only changes screens; anything that changes the save goes through the server (TD19), and the server never trusts client-sent values (TD14).
- **It replaces the placeholder loading screen.** [[Bugs]] L3 and [[DataController]] already say the Phase 2 menu replaces it. How the two fit together is MM-Q7.
- **Spawning must change.** Today [[SpawnService]] spawns the avatar as soon as the save is ready. With the menu, the avatar must stay out of the world until the player presses PLAY on the **Character Showcase** ([[Player Experience]] §5). That's a server change, planned with the screens that need it.
- **Character Selection needs character data** (names, races, levels, previews). How the client gets it (player attributes, or a request to the server through a checked remote) is decided when Character Selection is planned.
- **Roblox's top bar:** Roblox draws its own buttons along the top of the screen. A full-screen menu needs `ScreenGui.IgnoreGuiInset`, and the Settings icon (MM-Q5) must not clash with Roblox's buttons.
- **Different devices:** sizes in Scale with aspect-ratio constraints; phone notches (`ScreenInsets`); console controllers need the PLAY button selectable with a gamepad. Roblox's current guidance favours `UserInputService.PreferredInput` for switching prompts and UI by device (checked through the Roblox Studio best-practices tool, 2026-12-11).
- **Background choice (MM-Q3):** an uploaded image is simple but needs uploading and moderation; a 3D scene needs a built area and a scripted camera, and costs more to load on phones.
- **Logo and images** must be uploaded to Roblox as assets (moderated) before use.
- **Server Authority (TD1)** doesn't affect menu UI.

## Build status
| Component | What was built | Tests | Place version |
|---|---|---|---|
| — | Nothing yet (design stage) | — | — |

## Limitations and future dependencies
- **Depends on:** the logo (MM-Q4) and background art (MM-Q3); Character Selection (the next screen) for PLAY to lead anywhere.
- **Phase 2 scope:** see [[Player Experience#10. Effect on Phase 2 (noted, not acted on)]]. The [[Phase 2 Plan]] doesn't include this design yet.

## To do
- [ ] Answer MM-Q1 to MM-Q12.
- [ ] Architecture review (step 3).
- [ ] Implementation plan for approval (step 4).
- [ ] When the Main Menu is implemented: **replace the Loading Screen's temporary development hand-off** (scenery fades away to reveal the game) with the approved final transition: scenery and logo stay and keep moving, the rune fades out, and the menu fades in ([[Loading Screen]] R-D4, LS-D23).
- [x] Linked from [[Systems Index]] (2026-12-12).
- [ ] ✏️ *2026-12-12: explored further; the user chose direction "5 Golden morning" ([[Loading Screen]] LS-D52), which covers A and B below. **Built into the loading screen 2026-12-12 (session 30)**, so the menu inherits it.* **Scenery motion for a long stay on the menu** (assessed 2026-12-12; the user: **deferred until the Main Menu is built**, Loading Screen code unchanged until then). Players may stay 10–30 s or longer, so the scenery should feel gently alive throughout. Today: cloud wisps loop every 90 s, mist every 140 s (both seamless, checked with the seam at screen centre), mist breathes every 18 s all at once, the foreground is still (the tree is painted into the background), and the rune fades out on the menu (LS-D23).
  - **A. Mist breathing at two slightly different speeds** (for example about 11 s and 17 s), so the rhythm rarely repeats.
  - **B. Slightly stronger cloud wisps** (a little more visible, perhaps a slightly faster loop), **tested against the original**.
  - **How:** show **several visual variations side by side, compare them on screen, and refine gradually** from what the user likes; nothing is accepted automatically (the same process as the rune and logo).
  - **Optional future ideas, not planned:** C. a soft, slow sunlight glow on the left (not sun rays, LS-D32); D. gentle foreground movement (a grass or leaf cut-out, which needs new art).
