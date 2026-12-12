---
type: system
status: designing
tags: [system, ui]
---
# 🎨 UI Style (shared visual standard)

Back to: [[Systems Index|Systems]] · [[00 Start Here]] · Related: [[Loading Screen]] · [[Main Menu]] · [[Player Experience]]

## What it does
FRONTIER's **shared visual standard for the whole interface**: how buttons, outlines, fills, dividers and text look on every screen (Loading Screen, Main Menu, Character Selection, in-game). It applies the guiding visual direction ([[Loading Screen]] **LS-D38**) and the recurring star-and-lines motif (**LS-D44**) to the interface, so every screen feels like the same polished fantasy MMORPG. Individual screens decide their own layouts; this note decides how things look.

## How the player uses it
1. Players don't use it directly: they see it on every screen as one consistent, elegant style.

## Decisions
*Decision IDs UI-D1, UI-D2… Started 2026-12-12 during Loading Screen Stage B design. Mark anything not yet approved 💡 or ❓.*

| # | Decision | Status |
|---|---|---|
| UI-D1 | **Thin outline with a restrained, see-through dark fill.** FRONTIER's buttons use **one consistent style over bright and dark scenery alike**: a **thin, elegant outline** with a **subtle dark, see-through fill**.<br>• **The fill:** a **deep, cool blue-grey**, starting at about **`#1B2433`** and **roughly 40–55% opaque**, **tuned on screen** over both the brightest sky and a dark scene. **The scenery stays visible through it.**<br>• **Kept restrained:** buttons must **never look like solid, conventional Roblox panels**. They stay **elegant and part of the fantasy world**.<br>• The calm areas ([[Loading Screen]] LS-D36) still help: a button over a calmer area needs less fill.<br>*Why:* outline-only buttons lose readability over bright scenery, and one style works everywhere. The Bound Ones itself pairs its thin outline with a dark fill. The cool blue-grey matches the sky and the logo's shadows (LS-D42). (The user, 2026-12-12; options considered: outline only, outline with a dark see-through fill, outline with a soft haze behind.) | ✅ DECIDED |
| UI-D2 | **Outline colour: warm silver.** Button and interface outlines use the **same softer, warmer silver as the logo** ([[Loading Screen]] LS-D42). **Gold stays reserved for the loading rune**, which keeps it the **distinctive magical focal point**. The **dark blue-grey fill (UI-D1) provides the contrast** that silver outlines need over bright scenery.<br>**Not decided yet:** hover and selected-state styling. **A possible future refinement**, gold accents only for active or selected elements, is **noted, not approved**. It would need LS-D42 to be amended.<br>*Why:* the logo and interface match, and LS-D42 stays as it is. (The user, 2026-12-12; options considered: warm silver, gold, silver with gold accents for active elements.) | ✅ DECIDED |
| UI-D3 | **The star-and-lines motif in the interface: a small set of signature uses.** Following [[Loading Screen]] LS-D44 (used naturally, never forced), the motif appears only in these ways:<br>• **Dividers and title framing:** **thin horizontal lines with tapered ends** (the logo's line style), with a **tiny four-pointed star at the centre where space allows**.<br>• **The rune is FRONTIER's recognisable standard loading symbol.** This is a **direction for future interfaces**, applied when those screens are designed; it doesn't widen the current scope.<br>• **Buttons stay plain:** a thin outline and fill (UI-D1, UI-D2), **no stars or decorative extensions**.<br>• **At most one motif element per screen area.**<br>• **On small phone sizes, the tiny star can be dropped while the line stays.**<br>*Why:* the motif feels deliberate and special, and the interface stays clean and readable, in the spirit of The Bound Ones and Neva. (The user, 2026-12-12; options considered: a small set of signature uses, built into every button, no motif in the interface.) | ✅ DECIDED |
| UI-D4 | **Interface typography.**<br>• **Headings and button labels:** a **classical serif**, preferably **capitals with slightly open letter spacing**, **echoing the logo** ([[Loading Screen]] LS-D40) **without copying it**.<br>• **Body text:** a **highly readable, clean font**. The user **leans towards a sans-serif** for smaller text and phone readability. That's confirmed when the fonts are compared.<br>• **Colour:** a **warm off-white**, starting at about **`#F3EEE3`**, tuned on screen.<br>• **Shadow:** a **subtle dark shadow where needed** for readability.<br>• **The exact Roblox fonts stay undecided until production planning**, when the **currently available Roblox fonts are checked**, not taken from memory, and **compared on screen**.<br>• **Custom lettering images are reserved for the logo**, not ordinary interface text.<br>*Why:* interface text has to be real text in Roblox (it can change, scale and be translated later). A classical serif for short, prominent text keeps the fantasy character, and a clean font for small text keeps phones readable. (The user, 2026-12-12; options considered: a classical serif plus a readable body font, one serif for everything, lettering images for headings.) | ✅ DECIDED |
| UI-D5 | **Readability across phones, tablets and desktop.** **Shared styling and readability rules for every screen:** sizes **scale with the screen within sensible minimum and maximum sizes**, and every screen is checked against a **readability checklist**.<br>**Starting targets, verified on screen during production:**<br>• **Body text:** at least about **14 pixels** on phones.<br>• **Headings and button labels:** **comfortably larger** than body text.<br>• **Touch targets:** at least about **44 pixels tall**.<br>• **Maximum text size:** a cap, so text never becomes oversized on large monitors.<br>**Readability checklist:**<br>• **Contrast:** about **4.5 : 1 for normal text** and **3 : 1 for large text**, achieved over bright scenery by the warm off-white text, dark fill and shadow (UI-D1, UI-D4).<br>• **Safe areas:** important and interactive elements stay **inside the device safe area** and **clear of Roblox's top bar**.<br>• **Test screens:** a **phone**, a **4:3 tablet** and **16:9 desktop**, in the **Device Simulator**.<br>• **Console:** readability is a **future consideration**, handled when console support is designed.<br>These are **accessibility targets to verify on screen, not guaranteed final measurements**. **This decision sets shared styling and readability rules, not individual screen layouts.** Per-device layout changes for the Main Menu stay a separate question ([[Main Menu]] MM-Q11).<br>*Why:* unlimited scaling makes text too small on phones and too large on big monitors, and separate styling per device is much more work and goes against the same look everywhere ([[Loading Screen]] LS-D28). (The user, 2026-12-12; options considered: scale with no limits, scale within limits plus a checklist, separate styling per device.) | ✅ DECIDED |

## How it works (technical)
- Client side only (interface). Not built yet. Notes for later: thin outlines and see-through fills can be drawn directly in Roblox; shapes such as cut corners would need images.
- Server side / data saved / RemoteEvents: none.

## Scripts
- None yet.

## Build status
| Component | What was built | Tests | Place version |
|---|---|---|---|
| — | Nothing built yet (design only) | — | — |

## Limitations and future dependencies
- **Limitations:** none yet.
- **Later phases will need:** every screen's interface (Main Menu, Character Selection, in-game) follows this note.

## References
- [[Ref - The Bound Ones Play Button and Layout]] (interface style) · [[Ref - Neva Minimal Centred Title Screen]] (thin lines, colour) · [[Ref - Nimian Legends Start Button Positioning]] · [[UI Reference Library]]
- Origin: [[Loading Screen]] LS-D38 (guiding visual direction), LS-D44 (recurring motif), LS-D40–LS-D43 (logo), LS-D45–LS-D49 (rune).

## To do
- [x] UI styling design decisions complete (UI-D1 to UI-D5, 2026-12-12).
- [ ] **Production planning:** check the **currently available Roblox fonts** (not from memory) and **compare them on screen** to choose the heading and body fonts (UI-D4).
- [ ] Later, with the screens: hover and selected states, button shapes (for example cut corners), exact sizes.

## Known bugs
*Log them in [[Bugs]].*
