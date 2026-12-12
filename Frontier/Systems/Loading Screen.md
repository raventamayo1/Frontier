---
type: system
status: complete
tags: [system, ui, loading-screen, phase-2]
---
# ⏳ Loading Screen (design specification)

Back to: [[Systems Index|Systems]] · [[00 Start Here]] · Related: [[Player Experience]] · [[Main Menu]] · [[Player Data]] · [[DataController]] · [[UI Reference Library]] · [[Decisions]]

> **Status: ✅ COMPLETE, phase closed on 12 December 2026** ([[Loading Screen Plan]] P-B14). Built as `ReplicatedFirst.LoadingScreen` ([[LoadingScreen]]) with the final artwork, tested in Studio, on a real phone and in the normal Roblox client, and published in a private test build. The first screen players meet when FRONTIER starts; it was designed **before the Main Menu** (the user's decision, 2026-12-11).
> Still open, not blocking: the temporary hand-off until the [[Main Menu]] exists ([[Bugs]] L12).

Labels: ✅ **DECIDED** · 🧭 **DIRECTION** (intended, details may change) · ❓ **OPEN**.

## What it does
Covers the screen while FRONTIER gets ready (the game loading on the player's device, and the player's save loading on the server), then hands over to the **Main Menu**. It's also the first impression of FRONTIER's look.

## Where it sits in the journey
**Loading Screen → Main Menu → Character Selection → …** ([[Player Experience#1. Player journeys]])
- The Player Experience journeys start at the Main Menu; this screen comes before it. *(The Player Experience note isn't updated yet; see To do.)*

---

## Decisions (the user, 2026-12-11)
### Overall appearance
| # | | Status |
|---|---|---|
| LS-D1 | **Minimal and elegant.** | ✅ DECIDED |
| LS-D2 | **A bright fantasy landscape**, not a dark background. | ✅ DECIDED |
| LS-D3 | **Peaceful scenery** with natural greens, soft blues and warm sunlight. | 🧭 DIRECTION (the palette and scene details are refined with the art) |
| LS-D4 | **Atmospheric**, and consistent with FRONTIER's fantasy MMORPG identity. | ✅ DECIDED |

### Layout
| # | | Status |
|---|---|---|
| LS-D5 | **FRONTIER logo centred near the top.** | ✅ DECIDED |
| LS-D6 | **A small, glowing, golden runic symbol near the bottom centre** (version 2 of the concept). | ✅ DECIDED |
| LS-D7 | **No unnecessary text, tips or extra UI elements.** | ✅ DECIDED |

### Animation
| # | | Status |
|---|---|---|
| LS-D8 | **Subtle movement in the scenery**, such as drifting clouds, moving mist and gently swaying foliage. | 🧭 DIRECTION (which elements move, and how, depends on LS-Q3) |
| LS-D9 | **The runic symbol stays still and gently pulses** between brighter and dimmer golden light. | ✅ DECIDED |
| LS-D10 | **No flashy particles or distracting effects.** | ✅ DECIDED |

### Loading behaviour
| # | | Status |
|---|---|---|
| LS-D11 | **Brief.** | 🧭 DIRECTION: the screen can only be as short as loading allows; see LS-Q1, LS-Q2 and LS-Q7 |
| LS-D12 | **Moves on to the Main Menu when loading is complete.** | ✅ DECIDED (what "complete" means: LS-D15) |
| LS-D13 | **No lengthy intro cinematic.** | ✅ DECIDED |
| LS-D15 | **"Loading complete" means both:** the game and the Main Menu's images are loaded on the player's device **and** the server says the player's save is `Ready`. They load at the same time, so the screen waits for whichever finishes last. *Why:* the Main Menu always appears complete and PLAY always works straight away; any save-loading failure (TD10, TD11) happens during the loading screen, never on the menu; the existing rule that nobody gets in before `Ready` stays as it is. (Answers LS-Q1, 2026-12-11; options considered: device only, save only, both.) | ✅ DECIDED |
| LS-D16 | **Long or failed loads keep today's behaviour:** only the pulsing rune is shown, however long loading takes (no extra text, LS-D7). If loading fails, the player is kept out through **Roblox's kick box with the agreed messages** (TD10: storage keeps failing, after about 16–19 s · TD11: save open on another server, after about 30 s). The Phase 1 failure handling is unchanged. *Why:* keeps "no text" fully, reuses tested behaviour, and the affected cases are rare; the pulsing rune shows the game hasn't frozen. *Known trade-off:* in those rare cases a player may wait up to about 30 s with no explanation. **Revisit if playtesting shows players leaving during slow loads** (the option considered then: a quiet message that appears only after a delay). Leaving during loading is always safe (D3). (Answers LS-Q2, 2026-12-11; options considered: keep as is, a quiet message when slow, failures shown on the loading screen.) | ✅ DECIDED |
| LS-D17 | **The scenery moves using layered images:** the background is split into a few see-through layers (for example sky, clouds, mist, foreground foliage) that move very slowly and subtly (clouds slide, mist drifts and fades, foliage leans gently). *Why:* it shows quickly, works before the game world has loaded, is light on phones, gives full control over how subtle the movement is, and matches the painted concept. *Trade-off:* the art must be made in separate layers. Which layers move, and how, is refined with the art (LS-D8 stays a DIRECTION). (Answers LS-Q3, 2026-12-11; options considered: layered images, a 3D scene, a video, one still image with a slow pan.) | ✅ DECIDED |

### Reference
| # | | Status |
|---|---|---|
| LS-D14 | The generated concept is the **visual inspiration**: [[Ref - FRONTIER Loading Screen Concept]]. It's a **reference, not a final game asset**. ✏️ *2026-12-11: the concept image itself still isn't used in the game, but the final artwork is now a close remake of it (LS-D18).* | ✅ DECIDED |
| LS-D18 | **Agreed visual direction for the artwork** (LS-Q4): a **high-resolution remake based closely on the concept**, keeping its scene and composition as much as possible, **not a different interpretation**. The concept stays the **primary visual reference**. Keep: the **peaceful green valley and lake** · the **distant castle and mountains** · the **foreground tree and natural framing** · the **soft morning sunlight and atmospheric mist** · the overall **colours, lighting and peaceful fantasy atmosphere**. Made **specifically for FRONTIER as separate, transparent layers** so the **clouds, mist and foliage** can be animated independently (LS-D17). The **golden runic symbol is a separate UI element** (so it can pulse on its own) and the **FRONTIER logo is separate** too. *Still open:* how the artwork is produced, and the individual layers (LS-Q4). | ✅ DECIDED |
| LS-D19 | **The FRONTIER logo is based on the concept's logo:** silver serif lettering with the compass-star emblem, remade cleanly as its own image (separate from the scenery, LS-D18). The **same logo is used on the Main Menu** ([[Main Menu]] MM-Q4). *Why:* it was designed alongside the scenery, so the screen stays consistent; the compass star suits a game about exploring. *Still open:* how it's produced, and its exact colours and outline or shadow (it must stay readable against the bright sky, checked on phones). ✏️ *2026-12-12: the design details are now decided in LS-D40 (typography), LS-D41 (emblem), LS-D42 (colour) and LS-D43 (placement). **How it's produced is still open** (the production plan).* (Answers LS-Q5, 2026-12-11; options considered: based on the concept, a new design, a placeholder first.) | ✅ DECIDED |
| LS-D20 | **The runic symbol's shape comes from the concept** (version 2): a four-pointed diamond star with thin lines running out to each side, golden and glowing. Its **exact size, colour, pulse speed and brightness range are tuned while building**, by looking at it on screen. (Answers LS-Q6, 2026-12-11; options considered: concept shape with details tuned later, concept shape with fixed numbers now, a new design.) | ✅ DECIDED |
| LS-D22 | **A short minimum display time:** the screen stays up for **at least a short time** (around 2–3 seconds was the example discussed), or longer if loading needs it. The **exact length is tuned while building**. No maximum: it stays as long as loading takes, and failures end as in LS-D16. *Why:* the logo and scenery are always seen and the start feels calm, while staying brief (LS-D11); real-device loading usually takes a few seconds anyway. (Answers LS-Q7, 2026-12-11; options considered: no minimum, a short minimum, a fixed longer showing.) | ✅ DECIDED |
| LS-D23 | **The transition: the same scenery carries on into the Main Menu.** When loading is complete, the **background layers and the logo stay exactly where they are** (still moving gently); only the **rune fades out**, while the Main Menu's own elements (PLAY button, Settings icon) fade in. The loading screen simply becomes the Main Menu. **This also means the Main Menu's background is this same scene** ([[Main Menu]] MM-Q3). *Why:* seamless and calm, the logo never moves (both screens centre it near the top), and one artwork serves both screens. *Until the Main Menu is built:* the hand-off is "the rune fades out and the scenery stays"; exactly what's shown at that point is settled in the implementation plan. (Answers LS-Q8, 2026-12-11; options considered: fade through black, cross-fade, same scenery.) | ✅ DECIDED |
| LS-D24 | **Silent for now:** no music or sound on the loading screen. Because the scenery carries on into the Main Menu (LS-D23), sound is **decided once, for both screens, together with the Main Menu** ([[Main Menu]] MM-Q8). (Answers LS-Q9, 2026-12-11; options considered: silent for now, nature ambience, a music track, both.) | ✅ DECIDED |
| LS-D25 | **Replace Roblox's default loading screen as early as possible.** Players see **FRONTIER's loading screen straight after the Roblox app's joining screen** (which no game can replace), never Roblox's default in-game loading screen followed by ours. This needs code that runs very early (from `ReplicatedFirst`), before FRONTIER's usual start-up system exists: **additional architecture work, to be reviewed properly before implementation** (the user accepts this). A **simple temporary background** while the artwork loads is acceptable, **provided the change into the real artwork looks clean**. (Answers LS-Q10, 2026-12-11; options considered: replace early, keep Roblox's default first.) | ✅ DECIDED |
| LS-D26 | **Roblox's own interface is hidden during loading, as far as Roblox allows:** chat, player list, backpack and the other parts a game can hide. **Roblox's menu button stays visible**, because Roblox always keeps it (so players can leave, report or change settings). *Why:* matches "no unnecessary UI elements" (LS-D7). (Answers LS-Q11, 2026-12-11; options considered: hide what we can, leave it shown.) | ✅ DECIDED |
| LS-D27 | **After the hand-off**, Roblox's interface **stays hidden until the Main Menu's design decides otherwise** ([[Main Menu]] MM-Q9), so nothing pops up during the transition. (Suggested by Claude with LS-Q11; not separately confirmed by the user.) | 🧭 DIRECTION |
| LS-D28 | **The same look and movement on every device** (phones, tablets, PC, console), in landscape. The background **fills the screen without stretching** (trimming a little off the edges on different screen shapes), and the **logo and rune stay inside the safe central area** so they're never cut off or hidden by a notch. *Why:* one design to build and test, and the movement is very light. **Testing must confirm it runs smoothly on a modest phone.** (Answers LS-Q12, 2026-12-11; options considered: same everywhere, lighter on phones, separate layouts.) | ✅ DECIDED |
| LS-D29 | **Respect Roblox's Reduced Motion setting:** when a player has it switched on, the **scenery stays still** and the **rune pulses more gently**. Everyone else sees the full movement. How a game reads the setting is confirmed in the architecture review. (Answers LS-Q12b, 2026-12-11.) | ✅ DECIDED |
| LS-D30 | **The loading screen appears only when joining the game, for now.** Returning to Character Selection from gameplay doesn't reload anything, so its look is designed with Character Selection; moving between places is decided only if FRONTIER ever uses several places. (Answers LS-Q13, 2026-12-11; options considered: joining only, also on returning to Character Selection, also for place moves.) | ✅ DECIDED |
| LS-D31 | **The artwork and logo are AI-made from the concept** (the ForgeGUI image tools connected to this project, using the user's credits). A clean high-resolution version of the concept's scene is made first, then each layer with see-through backgrounds (hidden areas filled in), and the logo the same way. **Every result is reviewed with the user before anything is uploaded**, and each upload to Roblox needs the user's permission. **Fallback:** if the layers don't come out close enough to the concept within a few attempts, use **placeholder layers cut from the concept** so the build and tests aren't held up, and replace them later without code changes. (Answers the production part of LS-Q4 and LS-Q5, 2026-12-11; options considered: AI-made layers, made by hand, placeholders first.) | ✅ DECIDED |
| LS-D32 | **The 7-layer plan is approved** (see "Layer plan" below): sky, clouds, far landscape, mist, valley, foreground ground, foreground tree. **Movement:** clouds drift slowly sideways; mist drifts the opposite way and subtly changes density; the foreground tree sways very gently; **all scenery movement is off with Reduced Motion on** (LS-D29). The tree stays its own layer **only if it extracts cleanly with transparency**; otherwise **master artwork quality comes first**. Logo and rune stay separate; **no sun rays**. (Answers the layer part of LS-Q4, 2026-12-11.) | ✅ DECIDED |
| LS-D33 | **Logo readability is judged when the logo is made.** Start with the **elegant silver lettering and a subtle soft dark shadow**, close to the concept. Once generated, it's **shown over the background at desktop and phone sizes**; only if the lettering isn't readable enough do we **try a thin dark outline**. **The logo must not become visually heavy just for readability.** (Answers the logo colours and outline part of LS-Q5, 2026-12-11; options considered: soft shadow, thin outline, judge when made.) | ✅ DECIDED |
| LS-D34 | **The rune is an AI-made image**, generated from the concept's version-2 rune with a see-through background, and reviewed with the user like the logo. Its soft golden glow is either baked in or a second image behind it (settled in the architecture review); the pulse changes how see-through the images are. Size, speed and brightness are still tuned in Roblox (LS-D20). **Fallback:** if the AI version comes out uneven, build it in Roblox from simple shapes. (2026-12-11; options considered: AI-made image, built in Roblox.) ✏️ *2026-12-12: the open glow question is answered by LS-D47 (a separate glow image behind crisp lines).* | ✅ DECIDED |
| LS-D21 | **Pulse rules** (suggested by Claude with option A; ✏️ confirmed by the user on 2026-12-12, together with LS-D49): **slow and calm** (one full bright-dim-bright cycle takes a couple of seconds) · **never disappears** (still clearly visible at its dimmest) · **never flashes** (well below the speed that counts as flashing, for players sensitive to light). | ✅ DECIDED |
| LS-D35 | **Horizontal composition for different screen shapes** (Stage B design, the user, 2026-12-12). The scenery stays a **close, high-resolution remake of the approved concept** (LS-D18). The one change: **the castle moves slightly inward**, so the **whole landmark sits inside the middle 75% of the width** (aim: about **60%–82%**; it was about 71%–92%) and stays **fully visible on 4:3 screens**.<br>• **Castle:** its **design, scale and visual importance stay the same**. The move is the **smallest adjustment** that achieves this.<br>• **Ruined arches and sun glow:** moved **only as much as** the composition and balance need.<br>• **Foreground tree and rock:** stay edge framing and **may be cropped** on narrower screens.<br>• **The space the castle leaves on the right:** filled by **naturally continuing the existing hills, forest and distant mountains**, with **no new landmarks or features**. The aim is that the adjustment looks as if it was always part of the original composition.<br>• **No redesign or reinterpretation.**<br>*Why:* the user's rule that important elements stay inside the middle 75% of the width, so they're visible on every screen shape (Stage A, LT9: 4:3 screens trim about 12.5% from each side). The exact position is checked when the master image is reviewed. The **ultrawide (height) question is handled separately**. (Options considered: nudge the landmarks inward, keep the concept's framing exactly.) | ✅ DECIDED |
| LS-D36 | **Calm areas for the interface.** The scenery keeps **calm, low-detail areas where interface elements sit**: the **sky behind the logo stays relatively plain**, the **ground behind the rune stays low in detail**, and the **lower-left stays reasonably calm**. *Why:* the logo and rune stay readable without making them visually heavy (LS-D33). Every reviewed reference with a bright background places its text over a darker or calmer area. A calm lower-left **keeps the Main Menu's PLAY position open**; this **does not decide** [[Main Menu]] MM-Q1. (The user, 2026-12-12.) | ✅ DECIDED |
| LS-D37 | **The castle stays generic.** The castle is a **generic, unnamed landmark**, with **no banners, crests, flags or faction symbols**. *Why:* it avoids locking in world names, places or lore that haven't been approved. Whether it later becomes a real place in the game is a separate world-design question. It's also kept **visibly original**: none of the reference castles are copied (one reference, "main menu 1", shows a well-known commercial game's castle). (The user, 2026-12-12.) | ✅ DECIDED |
| LS-D38 | **Guiding visual direction.** FRONTIER's visual direction combines **four inspirations, none copied exactly**:<br>• **The approved concept: the foundation.** The scenery and identity (valley, lake, castle, mountains, morning mist, warm sunlight) and its **detailed painted style**, which is **kept as it is** (LS-D18).<br>• **Neva ([[Ref - Neva Minimal Centred Title Screen]]): colour and atmosphere only.** Softer, more harmonious colours. Smooth, beautiful sky gradients. Gentle warm sunlight and glow. Distant mountains fading naturally into haze. A peaceful, beautiful fantasy atmosphere. **It doesn't change the painting style:** no simplifying or flattening.<br>• **Nimian Legends ([[Ref - Nimian Legends Start Button Positioning]]): immersion.** The feeling of looking into a living fantasy world, carried by light and haze. Its falling particles and strong glare are not used (LS-D10).<br>• **The Bound Ones ([[Ref - The Bound Ones Play Button and Layout]]): the interface.** Menu and button layout, thin elegant outlined buttons, and the typography direction. How a thin outline stays readable over a bright scene is settled in the UI styling step.<br>*Why:* the user's preferred combination: Neva's and Nimian Legends' atmosphere and environmental quality, with The Bound Ones' clean, elegant, minimal UI. Also guides the [[Main Menu]]. (The user, 2026-12-12; options considered for Neva: colour and atmosphere only, also a simpler painting style.) ✏️ *2026-12-12: the interface side is developed in [[UI Style]].* | ✅ DECIDED |
| LS-D39 | **Ultrawide screens.** On screens wider than 16:9, **the scenery is trimmed mostly from the bottom instead of evenly**: the scene is pinned nearer the top, so the trim comes off the foreground grass, which is framing, and the **whole castle silhouette, including the tallest spire, stays visible**. The **artwork itself doesn't change**. It needs a small adjustment to how the scene is positioned, made during Stage B implementation, and the exact balance is tuned in the Device Simulator. **16:9 and 4:3 screens are unaffected.** The logo and rune are separate UI and are never trimmed. *Why:* on a 21:9 screen about 12% would otherwise be trimmed from the top, cutting off the spire's tip (about 9% from the top in the concept). (The user, 2026-12-12; options considered: recompose the castle lower, accept the spire crop, trim mostly from the bottom.) | ✅ DECIDED |
| LS-D40 | **Logo typography.** The lettering is **refined classical Roman capitals, based on the concept's logo** (LS-D19): **crisp serifs, even and elegant letter spacing** (slightly more open than the concept), and a **timeless fantasy MMORPG identity**. **No excessive decoration.** *Why:* it reads as fantasy without ornament, stays readable, and belongs to the same family of inscription-style capitals as The Bound Ones' typography (LS-D38), so the logo and future interface text match. (The user, 2026-12-12; options considered: refined classical capitals, a more decorative fantasy font.) | ✅ DECIDED |
| LS-D41 | **Logo emblem, a simplified compass star.** A **simplified version of the concept's compass-star emblem**:<br>• **Keep** the **four-pointed star**.<br>• **Keep** the **vertical needle**, **shortened below the lettering**.<br>• **Keep** the **thin horizontal lines** running out to either side.<br>• **Reduce or remove** the finer **ring and diagonal details** only where needed for readability at smaller sizes.<br>**It must still clearly read as a compass or celestial navigation symbol.** It must not be simplified so far that it loses that identity. Lines stay thick enough to remain visible on a phone. *Why:* the concept's finest details become faint single-pixel lines or vanish at phone size; a compass suits a game about exploring. (The user, 2026-12-12; options considered: the full concept emblem, a simplified version.) | ✅ DECIDED |
| LS-D42 | **Logo colour.** **A softer, warmer silver**, like polished or brushed metal **rather than heavy chrome**. It has **subtle warm highlights from the morning sunlight** (from the left, as in the scene), **cool blue-grey shadows**, and the **soft dark shadow for readability** (LS-D33; a thin outline only if needed). **Gold is reserved for the loading rune.** *Why:* it ties the logo into Neva's warm glow and the morning light (LS-D38) without turning gold, avoids a plastic chrome look, and keeps the gold rune distinctive. (The user, 2026-12-12; options considered: cool chrome silver, a softer warmer silver.) | ✅ DECIDED |
| LS-D43 | **Logo placement and proportions.**<br>• **Centred near the top** (LS-D5).<br>• **Lettering about 35–40% of the screen width.**<br>• The **whole logo, including the side lines, inside the middle 75% of the width** (LS-D35).<br>• **Enough space below Roblox's top bar.**<br>• The **vertical needle doesn't reach too far down** towards future interface elements, such as the Main Menu's PLAY button.<br>The exact numbers are **tuned on screen** and checked at desktop 16:9, 4:3 tablet and phone sizes (LS-D33). The same position on the Main Menu, where the logo never moves (LS-D23). (The user, 2026-12-12.) | ✅ DECIDED |
| LS-D44 | **FRONTIER's recurring visual motif.** **A four-pointed star with thin horizontal lines** becomes a **recognisable recurring visual identity across FRONTIER**: already in the **logo** (LS-D41) and the **loading rune** (LS-D20), and **eventually in the interface**, for example buttons and dividers. It is **used naturally where it improves the design, never forced into every UI element.** *Why:* it ties every screen together and echoes the thin lines the user likes in The Bound Ones and Neva. Marked 🧭 because how it appears in the interface is decided when the UI is designed. (The user, 2026-12-12.) ✏️ *2026-12-12: the interface side is developed in [[UI Style]].* | 🧭 DIRECTION |
| LS-D45 | **The rune's detailed shape.** The concept's rune (LS-D20), **harmonised with the logo** (LS-D44):<br>• **Kept:** the **hollow diamond** (the **main focus**), the **vertical axis line**, the **inner crosshair** and the **side lines**.<br>• **Harmonised with the logo's emblem** (LS-D41): the **same line thickness**, and **side lines that taper and finish the same way** as the logo's, so both clearly belong to the same visual family.<br>• **Secondary details:** the inner crosshair and the centre detail **stay subtle and may soften at smaller screen sizes**. The diamond outline and side lines always read first.<br>• **Centre detail:** a **tiny four-pointed star instead of a plain dot**, provided it **stays subtle and doesn't make the rune busy**.<br>• The rune keeps **its own identity as a loading symbol**. It is **not a miniature copy of the logo**.<br>*Why:* a visible family link to the logo while each keeps its own role. It also fits the thin-outline direction for the interface (LS-D38). (The user, 2026-12-12; options considered: the concept's rune as is, a small copy of the logo's star, the concept's rune harmonised with the logo.) | ✅ DECIDED |
| LS-D46 | **The rune's gold colour.** **A warm honey gold**, rich and leaning slightly towards amber: a **near-white warm core** along the lines, a **honey-gold main colour** and a **deeper amber glow**.<br>**Starting colours, tuned on screen while building (LS-D20):** core `#FFE9B0` · main `#F2C25B` · glow `#E59A2E`.<br>**The priority is strong readability through brightness contrast** against the **darker green-grey ground** behind it (LS-D36), **without looking excessively bright, neon or flashy**. Brightness, not just colour, carries the contrast, which also helps colour-blind players.<br>*Why:* it complements the warm morning scenery and stays **clearly distinct from the cool silver logo** (LS-D42). (The user, 2026-12-12; options considered: bright saturated yellow-gold, warm honey gold, pale champagne gold.) | ✅ DECIDED |
| LS-D47 | **The rune's glow.** The glow is a **separate image behind crisp rune lines** (answering the glow question left open in LS-D34):<br>• **The glow carries most of the pulse.** The **lines stay crisp and dim only slightly**, so the rune **never disappears** (LS-D21).<br>• **The glow's strength and colour are tuned in Roblox** (starting from LS-D46's amber) **without regenerating the artwork**.<br>• **Reduced Motion** (LS-D29): the **lines stay steady**, and the glow uses a **gentler pulse**.<br>• **Shape:** a **soft diamond-shaped haze that follows the rune**, not a large circular light. It should look as if **the rune itself is emitting light, not like a spotlight behind it**.<br>*Why:* independent control of the glow, crisp lines at every size, and it matches the Stage A structure (a glow piece behind the diamond). (The user, 2026-12-12; options considered: baked in, a separate glow image, both.) | ✅ DECIDED |
| LS-D48 | **The rune's size and position.** **Starting proportions, based on the concept** (the Stage A size was a placeholder):<br>• **Diamond height: about 10–12% of the screen height.**<br>• **The whole rune, including the side lines: about 14–16% of the screen width**, as measured on a 16:9 screen.<br>• **The size follows the screen height**, so it **doesn't grow too large on ultrawide screens** or shrink too small on phones.<br>• **The rune's lines are at least about 2 pixels thick on phones.**<br>• **Position:** moved up from Stage A's 93% to **about 88–90% down the screen**, to stay inside phones' **safe area and clear of the home-indicator bar** (LS-D28).<br>These are **starting proportions to tune and check in the Device Simulator**, not fixed pixel sizes. *Why:* at Stage A's size (about 7% of the height, about 28 px on a phone), the diamond and its details weren't recognisable enough on phones. At about 11%, a typical phone shows a diamond of about 40–45 px. (The user, 2026-12-12; options considered: keep the Stage A size, the concept's proportions, bigger than the concept.) | ✅ DECIDED |
| LS-D49 | **The rune's pulse.** **A calm, clear breath**, following the pulse rules (LS-D21) and the glow structure (LS-D47). **Starting values, tuned by eye while building:**<br>• **Normal:** a full cycle of **about 3 s** (about 1.5 s brighter, 1.5 s dimmer). **Glow strength about 40–100%.** **Line brightness about 88–100%**, clearly visible throughout.<br>• **Movement:** **smooth easing**, slowing naturally at the brightest and dimmest points, like breathing, with no sudden changes.<br>• **Reduced Motion** (LS-D29): a full cycle of **about 5 s**, **glow about 70–100%**, **lines completely steady**.<br>**The pulse must be noticeable enough** that players can tell the game is **still loading during a long wait** (LS-D16), while staying **calm, elegant and never flashy**. One pulse every 3 seconds is far below the speed treated as flashing.<br>*Why:* very subtle pulses can look frozen during a long load, and fast ones feel flashy. (The user, 2026-12-12; options considered: very subtle, about 4 s; a calm clear breath, about 3 s; noticeable, about 1.5 s.) | ✅ DECIDED |
| LS-D50 | **The rune is drawn locally, "Celestial Radiant".** **This changes how LS-D34 makes the rune** (an AI image) **to a locally drawn one** (the user, 2026-12-12). LS-D45 to LS-D49 still apply in full.<br>• **Made from exact geometry** by `Assets/LoadingScreen/Rune/rune_variations.py`: perfectly symmetrical, crisp, no credits. Line thickness, star shape, dots and sparkles are **settings**, so the rune can be matched to the logo later by changing numbers and redrawing.<br>• **Chosen in two rounds**, compared on a live Studio capture of the loading screen at the planned size and position: four styles (Minimal, Ornate, Ancient, Celestial) → **Celestial**; three refinements (Slender, Radiant, Bold) → **Radiant**.<br>• **Radiant:** a long-rayed centre star with longer diagonal rays (an 8-ray burst), sparkles at all four tips, a small sparkle above each side line, and a loose 4-dot constellation along the side lines; medium line thickness; honey gold with a near-white core.<br>• **Two images:** gold lines (1024 × 614) and a white glow taken from the lines' own shape (512 × 307), tinted amber in Roblox (LS-D47).<br>• **Known trade-off:** at phone size the small sparkles and dots become tiny specks (LS-D45 allows secondary details to soften on small screens). *Why:* the strongest focal point and the most "celestial" feel, while the diamond, axis and side lines stay clear at every size. | ✅ DECIDED |
| LS-D51 | **The logo is drawn locally, "Crest A3 Fine detail".** **This changes how P-B1 makes the logo** (AI attempts first) **to a locally drawn one**, chosen the same way as the rune (the user, 2026-12-12). LS-D19, LS-D33 and LS-D40 to LS-D44 still apply.<br>• **Made by** `Assets/LoadingScreen/Logo/logo_concepts.py`: the lettering is set in a real font, and the compass star, ring, lines and needle are exact geometry. Sizes, weights and details are **settings**, so it can be adjusted by changing numbers and redrawing.<br>• **Chosen in three rounds** on a live Studio capture of the loading screen (Radiant visible) at the planned size and position: five concepts (Crest, Inscription, Horizon, Compass Seal, Celestial) → **Crest**; five Crest variations (Classic, Royal, Sleek, Sturdy, Starlit) → **Classic**; three refinements (Stronger, Balanced, Fine detail) → **Fine detail**.<br>• **A3 Fine detail:** classical capitals in **Accanthis ADF Std** (an open-licence font that ships with Roblox) with a **22% larger F and R**; a **compass star with eight rays** (four long, four shorter diagonals) inside **a ring plus a fainter inner ring**; a **horizontal line along the letter tops**, with a small gap where it meets the ring and **diamond tips**; a **needle that keeps its width through the word**, then tapers to a point below it. Warm brushed silver from the left, cool blue-grey shadows, a soft dark shadow, plus a tight soft shadow around the emblem so its thin lines stand off the pale sky (LS-D33: no outline).<br>• **One image** (1024 × 342, transparent, shadow included), the whole logo about **47% of the width and 28% of the height** of a 16:9 screen, top edge about 6% down, needle ending about 32% down. The lettering is 38% of the width (LS-D43).<br>• **Known trade-off:** at phone size the inner ring merges into the outer ring (the user accepted it; the star, line and needle stay clear). *Why:* the closest to the concept's logo, with the most "compass instrument" detail. | ✅ DECIDED |
| LS-D52 | **Atmosphere direction chosen: "5 Golden morning"** (the user, 2026-12-12), an optional improvement for long viewing on the Main Menu. Out of five directions explored on the real scenery in a throwaway test copy, the user preferred the combination, each part turned down: (1) clearer, faster cloud wisps (55 s loop) plus a slower layer and soft haze streaks; (2) four mist bands at different depths, drifting in alternating directions and breathing out of sync (7/9/13/15 s); (3) a warm sun glow swelling over about 12 s, plus a wider slower glow; (4) specks of light drifting up through the sunlit foreground. It uses only images already uploaded. Foreground sway and moving the painted clouds were ruled out (they need new cut-out art). Recordings and stills: `Assets/LoadingScreen/Atmosphere exploration/` (videos kept locally, not in Git). **Not built yet:** the approved screen is unchanged until the user approves building it in. Supersedes the deferred tweaks A and B in [[Main Menu]] To do. | ✅ BUILT 2026-12-12 (session 30): in `ReplicatedFirst.LoadingScreen` as the `ATMOSPHERE` settings, place version 34; tested at 16:9, wide, tablet and phone, Reduced Motion, late/missing images, regression 72/72 ([[Tests - Loading Screen Stage B and Validation]]). Not published yet. **Accepted by the user** after watching it in Studio (2026-12-12). |

**Already decided elsewhere (unchanged):**
- If the save can't be loaded, the player is kept out with the agreed message ([[Decisions]] TD10), and a save open on another server gets its own message (TD11). Today Roblox's kick box shows these messages.
- Never copy another game's art (GDD originality note).

---

## Open questions ❓
*One at a time, in any order you like. None of these are answered.*

| # | Question | Why it matters |
|---|---|---|
| ~~LS-Q1~~ | ~~What does "loading complete" mean?~~ ✅ **Both device and save** (LS-D15, 2026-12-11). Also answers [[Main Menu]] MM-Q7. | |
| ~~LS-Q2~~ | ~~Long or failed loads~~ ✅ **Keep today's behaviour:** rune only, then Roblox's kick box with the agreed messages (LS-D16, 2026-12-11). | |
| ~~LS-Q3~~ | ~~How the scenery moves~~ ✅ **Layered images** (LS-D17, 2026-12-11). | |
| LS-Q4 | **The background art.** ✅ *Visual direction decided:* a close high-resolution remake of the concept, in separate layers (LS-D18, 2026-12-11). ❓ *Still open:* **how the artwork is produced** (who or what makes it) and **the individual layers** (how many, what each contains, which ones move and how). | Uploaded images must pass Roblox moderation. Roblox's image resolution limit to be confirmed in the architecture review. |
| ~~LS-Q5~~ | ~~The logo~~ ✅ **Based on the concept's logo** (LS-D19, 2026-12-11). How it's produced and its exact colours and outline stay open. | Also answers [[Main Menu]] MM-Q4. |
| ~~LS-Q6~~ | ~~The runic symbol~~ ✅ **The concept's shape; size, colour, speed and brightness tuned while building** (LS-D20), following the pulse rules in LS-D21. | |
| ~~LS-Q7~~ | ~~Shortest and longest display time~~ ✅ **A short minimum, length tuned while building; no maximum** (LS-D22, 2026-12-11). | |
| ~~LS-Q8~~ | ~~The transition to the Main Menu~~ ✅ **The same scenery carries on; only the rune fades out** (LS-D23, 2026-12-11). | Also answers most of [[Main Menu]] MM-Q3. |
| ~~LS-Q9~~ | ~~Music or sound~~ ✅ **Silent for now; decided later with the Main Menu** (LS-D24, 2026-12-11). | |
| ~~LS-Q10~~ | ~~Roblox's own loading screen~~ ✅ **Replace it as early as possible**, with a clean change from a simple temporary background into the artwork (LS-D25, 2026-12-11). | Where the code lives is settled in the architecture review. |
| ~~LS-Q11~~ | ~~Roblox's own interface~~ ✅ **Hidden as far as Roblox allows; the Roblox menu button always stays** (LS-D26, 2026-12-11). | After the hand-off: LS-D27 and [[Main Menu]] MM-Q9. |
| ~~LS-Q12~~ | ~~Devices~~ ✅ **The same everywhere** (LS-D28, 2026-12-11). | |
| ~~LS-Q12b~~ | ~~Roblox's Reduced Motion setting~~ ✅ **Respected: still scenery, gentler rune** (LS-D29, 2026-12-11). | |
| ~~LS-Q13~~ | ~~When else does it appear?~~ ✅ **Only when joining, for now** (LS-D30, 2026-12-11). | |

---

## Layer plan ✅ (approved by the user, 2026-12-11; LS-D32)
*Proposed by Claude, approved as is. All speeds and sizes are tuned while building (like the rune, LS-D20).*

**Approval conditions (LS-D32):** keep all seven layers separate, **including the foreground tree, provided it can be extracted cleanly with transparency**. If separating it becomes impractical, **the quality of the master artwork comes first**; don't force the separation. **Sun rays are left out.** The logo and rune stay separate assets.

**How the art would be made (LS-D31):** first one **master image**: a clean, high-resolution remake of the concept's version 2 scene, with no logo, rune, captions or frame. The user approves it as close enough to the concept. Every layer is then cut from that master, with hidden parts filled in, so the layers match each other.

| Layer (back to front) | Contains | Movement | See-through? |
|---|---|---|---|
| L1 Sky | Blue sky, warm sun glow on the left | Still | No (it's the back) |
| L2 Clouds | The soft white clouds | **Drifts slowly sideways** in a seamless loop | Yes (and must tile left-to-right so the loop never shows a seam) |
| L3 Far landscape | Snowy mountains and the castle on its hill | Still | Yes, above the skyline |
| L4 Mist | The morning mist over the lake and valley | **Drifts slowly sideways** (opposite to the clouds) and gently thickens and thins | Yes (and must tile left-to-right) |
| L5 Valley | Meadows, lake, river, mid-distance trees, ruined arches | Still | Yes, above the hills |
| L6 Foreground ground | The grassy slope, flowers, rock on the right | Still | Yes, above the ground |
| L7 Foreground tree | The tree and branches framing the top-left | **Sways very gently** (a slight lean back and forth) | Yes |

**Separate UI pieces (not part of the scenery):**
- **Logo** (LS-D19): its own see-through image, centred near the top.
- **Rune** (LS-D20): its own see-through image at the bottom centre. A soft glow image behind it could carry the pulse. That's a build detail.
- **Temporary background** (LS-D25): a plain sky-coloured gradient made in code, so **no image is needed** for it. It shows only until the art has loaded, then the art fades in over it.

**Rules for the movement** (from LS-D8, LS-D10, LS-D29):
- Only three things move (clouds, mist, tree). Everything moves slowly, with nothing sudden.
- Example starting points, all tuned on screen: a full cloud loop takes about a minute or more, the mist moves even slower, and the tree leans about a degree over a few seconds.
- **With Reduced Motion on:** all seven layers are still, and the rune pulses more gently.

**Sizes:** 16:9 at the highest resolution Roblox accepts (confirmed in the architecture review). The cloud and mist layers are wider so they can loop.

**Decided:** approved as is, with no sun-ray layer (LS-D32).

## How it fits the existing loading and save systems
*Facts checked on 2026-12-11 (docs, and the live Studio code read-only), plus points the architecture review must settle. Nothing here is decided.*

### What exists today
- **[[DataController]]** (client Controller, `StarterPlayerScripts.Client.Controllers`) makes a full-screen `ScreenGui` named `LoadingScreen` (`IgnoreGuiInset = true`, `DisplayOrder = 100`, `ResetOnSpawn = false`) with plain text **"Loading your save..."** on a dark background. It's marked `shortcut:` as a placeholder ([[Bugs]] L3).
- It shows the screen **until the player's `DataStatus` attribute is `"Ready"`** (also while the attribute hasn't arrived yet), and hides it after that.
- **[[DataService]]** (server) sets `DataStatus` to `"Loading"` at join and `"Ready"` once the save is loaded. The server never reads it back, so a client changing it changes nothing (TD14, test U4).
- **Failed loads:** DataService keeps the player out with the agreed messages (TD10, TD11) through Roblox's kick box. Nothing is ever saved for that session.
- **[[SpawnService]]** spawns the avatar as soon as the save is ready.
- `ReplicatedFirst` is empty, and nothing replaces Roblox's own loading screen today.
- **Normal load time** in Studio tests: the save was ready in about 0.5–1 s. A failing load takes about 16–19 s before the message; a save locked by another server waits up to about 30 s ([[Player Data]]).

### What the new screen changes (for the architecture review)
- **It replaces the placeholder.** [[Bugs]] L3, [[DataController]] and [[Player Data]] say "the Phase 2 main menu replaces it". With this design, the **Loading Screen** replaces it and then hands over to the Main Menu. Those notes will need a wording update when this screen is built (not changed now).
- **Where the code lives:** keep it in DataController, or give it its own client Controller? And should part of it run from `ReplicatedFirst` so it appears before Roblox's own screen ends (LS-Q10)?
- **Keep the safety rule:** the screen must still never let a player in before the server says `Ready`, and failed loads must still end with the agreed messages.
- **The avatar must not appear behind it.** Today's spawn-on-Ready would put the avatar in the world behind the loading screen and menu. The decided flow keeps the avatar out until PLAY on the Character Showcase ([[Player Experience]] §5), which is a server change planned with the screens that need it.
- **Its own images must load first.** The logo, background and rune are uploaded images; they need to be loaded (`ContentProvider:PreloadAsync`) before the screen appears complete, and should be small so the loading screen itself doesn't take long to load.
- **Animation cost:** a gently pulsing rune is cheap (`TweenService`). Moving scenery costs more, depending on LS-Q3.
- **Server Authority (TD1)** doesn't affect this screen.

---

## Architecture review ✅ (approved by the user 2026-12-11, with R-D1 to R-D4)
*Checked against the current Roblox docs (create.roblox.com, read 2026-12-11) and the live Studio code (read-only). ✅ = confirmed in the docs or code. 💡 = Claude's proposal. ✔️ = decided by the user. Nothing is built.*

### Review decisions (the user, 2026-12-11)
| # | Decision |
|---|---|
| **R-D1** (R-Q1) | **A separate `ReplicatedFirst` startup script is allowed as a documented technical exception** to "one client starting point". Its responsibility is **limited to starting the Loading Screen early and handing over cleanly to FRONTIER's existing startup system** (`Client.Main` and the Loader). Nothing else goes in it. To be recorded as a TD in [[Decisions]] during implementation. |
| **R-D2** (R-Q2) | **Remove the obsolete "Loading your save..." placeholder UI from [[DataController]]** when the new system is built. **All existing server-side save readiness, failure handling and player safety logic is preserved, not removed or weakened**: DataService's `DataStatus`, the TD10/TD11 kick messages, locking and retries, SpawnService's spawn-on-Ready, and TD14 (the server never trusts the client's copy). DataController only holds that placeholder, so the empty Controller goes with it. |
| **R-D3** (R-Q3) | **One test image will be prepared** and used to assess sharpness in Roblox Studio before the final layer size is chosen. **No upload without the user's explicit permission**: Claude asks first, every time, and never uploads automatically. |
| **R-D4** (R-Q4) | **Option 2, as a temporary development-only hand-off.** Until the Main Menu exists, after the rune fades out, the scenery and logo fade away to reveal the game (and Roblox's interface returns) so gameplay testing can continue. **This does not replace or change the approved final transition (LS-D23):** scenery and logo stay visible and keep moving, the rune fades out, and Main Menu elements fade in. It must be **clearly documented** (a `shortcut:` comment in code, this spec, [[Bugs]]) and **replaced by the LS-D23 transition when the Main Menu is implemented**. |

### A. Where the code lives
- ✅ Roblox's documented way to replace its default loading screen is a **LocalScript in `ReplicatedFirst`** that builds the screen and calls `ReplicatedFirst:RemoveDefaultLoadingScreen()`. Anything the script uses (here: the screen and its images) **must also sit in `ReplicatedFirst`**, or it can arrive late. Note from the docs: if anything is in `ReplicatedFirst`, Roblox removes its default screen after a few seconds anyway.
- ✅ That script runs **before** `Client.Main` and the Loader exist, so it can't be a normal Controller.
- 💡 **Proposal:** one new LocalScript, `ReplicatedFirst.LoadingScreen`, plus a `ScreenGui` (the layers, logo and rune) next to it. It works on its own: it uses only Roblox services, and no FRONTIER modules.
- ✔️ **A second client starting point, as a documented exception (R-D1).** `Client.Main` says it's "the ONLY client script". The loading screen can't be started from it, so this is an exception limited to starting the Loading Screen early and handing over to the existing startup system. `Client.Main`'s comment gets updated to mention it.
- ✔️ **[[DataController]]'s placeholder UI is removed (R-D2).** The new screen watches the same `DataStatus` attribute itself, so DataController has nothing left to do, and it goes. It has no tests of its own. Its note is marked as replaced. **No server-side readiness, failure or safety logic changes.**

### B. When loading is "complete" (LS-D15, LS-D22)
✅ The screen finishes when **all four** of these are true:
1. **its own images are loaded:** `ContentProvider:PreloadAsync()` waits until they're downloaded;
2. **the game has loaded:** `game:IsLoaded()` / `game.Loaded`;
3. **the save is ready:** the player's `DataStatus` attribute is `"Ready"`;
4. **the minimum time has passed** (LS-D22).

- ✅ **The safety rule is unchanged.** The server decides when the save is ready. The client only *reads* `DataStatus` (TD14), so a cheating client can't skip loading into anything that matters.
- ✅ `PreloadAsync` never errors: an image that fails to load is just reported. 💡 If an image fails, the screen still finishes when the save is ready (it would show the temporary background instead of that layer), so a broken image never traps a player.

### C. Failures and long loads (LS-D16)
- ✅ The existing failure messages use Roblox's kick box, which **always appears on top of any game UI**. Nothing in the server code changes.
- ✅ Long loads: the screen simply stays (rune pulsing) until Ready or the kick. The existing timings (failed load about 16–19 s, locked save up to about 30 s) are unchanged.

### D. Images
- ✅ **Upload limit:** images must be **smaller than 8000×8000 pixels** (Roblox Assets API docs).
- ❓ **How sharp they look in-game is not confirmed.** Roblox may shrink large images when they're shown, and the docs I could read don't state the limit. ForgeGUI's own limit is 2048 for textures. ✔️ **R-D3:** prepare **one test image**, check how sharp it looks in Studio at desktop size, then pick the final layer size. **Uploading it needs the user's explicit permission first.**
- ✅ **Fill without stretching:** `ImageLabel.ScaleType` can crop to fill instead of stretching. 💡 All seven layers sit inside **one 16:9 "scene" frame** that's scaled to cover the screen, so they always stay lined up with each other on every screen shape (LS-D28).
- 💡 **Seamless cloud and mist loops:** two copies of the layer side by side slide along, then jump back invisibly. This only works if the image's left and right edges match, which is the hardest part for AI art (already flagged as the main art risk).
- ⚠️ ✅ **Transparency edges:** the docs warn that see-through pixels become black on upload, which can leave **dark halos** around cut-out layers. 💡 The prepared layers need their edge colours filled outward before upload. ForgeGUI's image preparation outputs straight (unmultiplied) transparency. To be checked on the first test image.
- ✅ **Moderation:** an image shows blank until Roblox approves it. 💡 That's covered by the temporary background (LS-D25) and point B.
- 💡 **Shadow and glow:** baked into the logo and rune images, which is simplest and looks closest to the concept. The rune's pulse fades the image's transparency.

### E. Movement and Reduced Motion (LS-D29, LS-D32)
- ✅ Roblox's loading-screen guide animates with **`TweenService`**: cheap, smooth, and with no per-frame code.
- 💡 **Clouds:** an endless sideways slide. **Mist:** a slow slide the other way, plus a gentle back-and-forth fade. **Tree:** a slow back-and-forth tilt of about 1°, pivoting at its base. **Rune:** a back-and-forth fade within the LS-D21 rules.
- ✅ **Reduced Motion:** `GuiService.ReducedMotionEnabled` is `true` when the player has Roblox's **Reduce Motion** setting on. A game can read it and notice when it changes. 💡 When it's on, the scenery tweens don't run and the rune uses a smaller, slower pulse. When it changes mid-screen, the screen follows.

### F. Hiding Roblox's interface (LS-D26, LS-D27)
- ✅ `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All, false)` hides chat, player list, backpack and the rest. **The Roblox menu button stays**, as expected.
- 💡 Don't use `SetCore("TopbarEnabled", false)`: the docs say it changes how the screen's top area responds to clicks, and it isn't needed.
- 💡 Hidden at the very start. In the **final** design it's **not switched back on** at the hand-off (LS-D27); the Main Menu decides. In the **temporary development hand-off (R-D4)**, it comes back when the game is revealed, so gameplay testing works normally.

### G. The hand-off (LS-D23) while there's no Main Menu
- ✅ Today, the avatar spawns as soon as the save is ready ([[SpawnService]]). It would be in the world **behind** the scenery.
- ✔️ **Temporary development-only hand-off (R-D4):** after the rune fades out, the scenery and logo **fade away to reveal the game**, and Roblox's interface comes back. It's marked `shortcut:` in code and listed in [[Bugs]] until the Main Menu replaces it.
- ✔️ **The final transition is unchanged (LS-D23):** scenery and logo stay and keep moving, the rune fades out, and the Main Menu elements fade in.
- 💡 The script keeps the hand-off in **one clearly named place in code**. When the Main Menu is built, only that part changes from "fade everything away" to "keep the scenery and let the menu fade in", on the same `ScreenGui`, without redoing the rest.

### H. Risks
| Risk | How it's handled |
|---|---|
| AI layers don't loop seamlessly or don't match each other | Master image first, then cut layers from it (LS-D32); placeholder fallback (LS-D31) |
| Images blurry in-game | Test image first, uploaded only with permission (R-D3) |
| The temporary hand-off gets forgotten and ships | `shortcut:` comment, listed in [[Bugs]], and a to-do on the Main Menu (R-D4) |
| Removing the placeholder weakens loading safety | Only client UI is removed; the server code is untouched; the full regression suite checks it (R-D2) |
| Dark halos around cut-out layers | Edge fill before upload; checked on the test image |
| Moderation delay or rejection | Temporary background; the screen still finishes (B) |
| A second client starting point drifts from the architecture | Limited to the loading screen, and recorded as a TD (R-Q1) |
| Players see geometry before the screen covers it | The script is the first thing to replicate and removes Roblox's screen only after ours is showing |
| Slow on a weak phone | Only tweens; checked with the Device Simulator and a performance look |

### I. Testing (planned in detail in the implementation plan)
- **Normal load:** check the screen appears first, Roblox's default screen is gone, it stays at least the minimum time, ends only after Ready, and the temporary hand-off reveals the game with Roblox's interface back (R-D4).
- **Slow load:** use Roblox's network simulator (slow connection), and a Studio-only server delay before Ready. The screen must keep pulsing and never let the player in early.
- **Failed and locked loads:** use the existing Studio-only failure paths. The kick message must appear correctly over the new screen.
- **An image fails to load or is pending moderation:** the screen must still finish.
- **Reduced Motion:** on before joining, and switched mid-screen.
- **Devices:** use the Device Simulator at phone, tablet and desktop sizes. The logo and rune must stay in the safe area, and the scenery must fill without stretching.
- **Regression:** the full existing test suite must still pass (data, saving and spawning are unchanged).

### Effect on existing architecture
- **New:** `ReplicatedFirst.LoadingScreen` (LocalScript and ScreenGui), and the uploaded images.
- **Removed (R-D2):** the DataController placeholder UI (and the now-empty Controller).
- **Comment updated:** `Client.Main` ("the ONLY client script"), to point at the R-D1 exception.
- **Docs updated during implementation:** a new TD in [[Decisions]] for R-D1, [[Bugs]] (L3 closed and the R-D4 temporary hand-off added), [[DataController]] and [[Player Data]] wording.
- **Unchanged:** DataService, SpawnService, saving, locking and retries, the server, Component 1 (still not accepted), and the roadmap.

---

## References
| Reference | What we take from it |
|---|---|
| [[Ref - FRONTIER Loading Screen Concept]] ⭐ | Bright landscape, centred logo, version 2's glowing golden rune, minimal UI |
| [[Ref - FRONTIER Gemini Background Draft 1]] | First Gemini scenery test (1344 × 756), source of the candidate |
| [[Ref - FRONTIER Background 2x Upscale Candidate]] ⭐ | Selected background candidate (2688 × 1512; stored by Roblox at 1024 × 576, P-B8). Not the approved master |
| [[Ref - FRONTIER Background 3x Upscale Comparison]] | Comparison only, not used |

## Build status
| Component | What was built | Tests | Place version |
|---|---|---|---|
| **Stage A** (2026-12-11): code with drawn stand-ins | `ReplicatedFirst.LoadingScreen` (new LocalScript): screen first, Roblox's screen removed, Roblox's UI hidden, temporary sky gradient with a clean veil fade, 7 stand-in layers in one 16:9 cover frame, stand-in logo and rune, cloud, mist and tree motion, rune pulse, Reduced Motion, the four completion conditions, `LoadingComplete` hand-over attribute, temporary development hand-off (L12). `DataController` removed (R-D2). `Client.Main` comment updated. **No server script changed.** | [[Tests - Loading Screen Stage A]]. ✅ **Accepted by the user on 11 December 2026.** | Not published (Studio only) |
| **LS Stage B, part 1** (2026-12-12): real background | The approved master as **2×2 tiles** replaces the drawn sky, landscape, valley, ground and tree. LS-D39 ultrawide trim (20% from the top). Cloud-wisp and mist layers wired in, waiting for their uploads. Logo and rune still stand-ins. Loading and safety logic unchanged. | Play at 16:9, 21:9, 4:3; regression 72/72 ([[Loading Screen Plan]] P-B10) | Not published (Studio only) |
| **LS Stage B, part 2** (2026-12-12): motion layers | Cloud wisps and mist images in `ASSETS`; they drift (wisps left, mist right) and the mist breathes. | Isolated test, then live at 16:9, 21:9, 4:3; 171 fps; regression 72/72 (P-B11) | Not published (Studio only) |
| **LS Stage B, part 3** (2026-12-12): the rune | "Celestial Radiant" lines and glow images; a `RUNE` settings table (size, position, glow colour, pulse); a separate pulse that starts after the fade-in | Live at 16:9, 21:9, 4:3 and phone; pulse and Reduced Motion measured; regression 72/72 (P-B12) | Not published (Studio only) |
| **LS Stage B, part 4** (2026-12-12): the logo | "Crest A3 Fine detail" image; a `LOGO` settings table (box, top edge, shape) | Live at 16:9, 21:9, 4:3 and phone; regression 72/72 (P-B13) | Not published (Studio only) |
| **LS final validation** (2026-12-12) | Font licence checked; slow-connection tests; fix for late artwork ([[Bugs]] #3, `ARTWORK_HOLD_SECONDS`) | Late, missing and normal loads, Reduced Motion, four aspect ratios; regression 72/72; real phone and normal client ✅ reported by the user (P-B14) | Saved as version 33, then **published by the user as a private test build** |

## To do
- [x] All design questions LS-Q1 to LS-Q13 answered (2026-12-11). Production details still open: see the next line.
- [x] Architecture review: the early (`ReplicatedFirst`) code for LS-D25, and the temporary background and its clean change into the artwork.
- [x] While building: tune the rune's size, colour, pulse speed and brightness (LS-D20), confirm the pulse rules (LS-D21), and tune the minimum display time (LS-D22).
- [x] How the artwork and logo are produced: AI-made from the concept, placeholder fallback (LS-D31, 2026-12-11).
- [x] Layer plan approved (LS-D32, 2026-12-11).
- [x] Logo readability approach decided (LS-D33, 2026-12-11).
- [x] How the rune is made: AI-made image (LS-D34, 2026-12-11). **All design and production decisions are now settled.**
- [x] Architecture review approved by the user, with R-D1 to R-D4 (2026-12-11).
- [x] Implementation plan approved in [[Loading Screen Plan]] (2026-12-11), with P-Q1 = B (no server changes at all).
- [x] Stage A (code with drawn stand-ins) built, tested and **accepted on 11 December 2026**.
- [x] LS Stage B (artwork): done 2026-12-12; final validation passed and **phase closed** (P-B14). History: Design decisions LS-D35 to LS-D49 recorded; candidate background chosen ([[Ref - FRONTIER Background 2x Upscale Candidate]]) and tested (P-B8: Roblox stores it at 1024 × 576, [[Bugs]] L15). ✅ **The background uses 2×2 tiles** to get around that limit (P-B9, decided by the user 2026-12-12). ✅ **Master approved (gate 3) and the real background built into the screen** (P-B10). ✅ Cloud wisps and mist added (P-B11). ✅ **Rune built in and tested**: locally drawn "Celestial Radiant" (LS-D50, P-B12). ✅ **Logo built in and tested**: locally drawn "Crest A3 Fine detail" (LS-D51, P-B13). **All Stage B artwork is now in.** Open follow-ups are listed in [[Loading Screen Plan]].
- [x] When the logo is generated: show it over the background at desktop and phone sizes (LS-D33). Done 2026-12-12: live at 16:9, 21:9, 4:3 and phone (P-B13).
- [ ] After playtesting: check whether players leave during slow loads (LS-D16 revisit point).
- [x] Architecture review (step 3), then an implementation plan for approval (step 4).
- [x] (Done 2026-12-12, P-B14.) When allowed: add the Loading Screen to the journeys in [[Player Experience]], link this note from [[Systems Index]], and update the "replaced by the main menu" wording in [[Bugs]] L3, [[DataController]] and [[Player Data]].
- [ ] Then return to the [[Main Menu]] (next screen; not started).
