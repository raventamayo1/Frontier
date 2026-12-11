---
type: reference
source: main menu buttons style 1.jpg (provided by the user)
date added: 2026-12-11
tags: [reference, ui, main-menu]
---
# Ref — The Bound Ones: Play Button and Layout

Back to: [[References Index|References]] · [[UI Reference Library]] · [[00 Start Here]] · Design: [[Main Menu]]

> ⭐ **Primary reference for the Main Menu's layout and button styling** (the user's decision, 2026-12-11).

## Source
- Type: Image
- File / URL: `References/Media/main menu buttons style 1.jpg`
- Original game or creator (if known): a game called *The Bound Ones* (title shown on screen). ❓ Developer and platform not confirmed (a web search found nothing for it).

![[main menu buttons style 1.jpg]]

## What's in it
A dark title screen: two large wooden puppeteer hands hang over a dim stage with strings, candles and a red rug. The title "The bound ones" sits centred in the upper third in a cream serif font. Below it, centred, is one highlighted **Play** button, then two plain text options, **Setting** and **Exit**, stacked underneath.

## Study
- **One clear main action.** Play is the only option drawn as a button; the others are small plain text, so the eye goes straight to Play.
- **The Play button:** a short rectangle with a **thin gold outline**, slightly **cut (angled) corners**, a **dark, see-through gold fill**, and **large, clearly readable serif small-caps text**. It feels elegant rather than chunky.
- **Centred, symmetrical layout:** title, then button, all on the centre line. Lots of empty space around them.
- The background is dark and low-contrast, so the cream and gold text stands out.

## How it would work in Roblox
### UI
- The button: a `TextButton` (or `ImageButton`) with a `UIStroke` for the thin outline and a semi-transparent background colour. Angled corners would need an image (9-slice) because `UICorner` only makes rounded corners. ❓ Whether FRONTIER's button has angled corners or a fill is not decided.
- Sizes in **Scale** (not pixels) plus a `UIAspectRatioConstraint`, so the button keeps its shape on phones, tablets and PC.
### Layout / level design
- A full-screen `ScreenGui` (`IgnoreGuiInset = true`) holding the background, logo and button.
### Style (art, lighting, sound)
- Serif small-caps font; cream and gold on dark. FRONTIER's colours and font are not decided yet.
### Scripting ideas
- Services / instances: `ScreenGui`, `TextButton`, `UIStroke`, `UIAspectRatioConstraint`, `TweenService` for a hover or press effect.
- Client vs server: the menu is client-side only; pressing Play only moves the player to the next screen (Character Selection). Anything that touches the save goes through the server (TD19).
- Rough approach: a Main Menu controller on the client; its exact structure is planned with the screen ([[Main Menu]]).

## Research
- *The Bound Ones* couldn't be identified online (searched 2026-12-11); treat it as an unknown indie title.
- `UIStroke` draws an outline around UI objects or text — [Roblox docs: UIStroke](https://create.roblox.com/docs/reference/engine/classes/UIStroke)
- `ScreenGui.IgnoreGuiInset` lets a UI cover the area under Roblox's top bar — [Roblox docs: ScreenGui](https://create.roblox.com/docs/reference/engine/classes/ScreenGui)

## Takeaways for Frontier
**Taking inspiration from (✅ decided):**
- The overall **layout**: centred title near the top, minimal interface.
- The **Play button style**: a thin, elegant, outlined rectangle with clearly visible PLAY text.
- **PLAY as the only prominent option.**

**Not decided or not using:**
- ❌ The dark puppet-theatre scene: FRONTIER uses a **full-screen fantasy landscape** instead.
- ❌ "Setting" as a text option: FRONTIER's Settings is a **small corner icon**.
- ❌ An **Exit** button: not planned (players leave through Roblox's own menu).
- ❓ The angled corners, the gold fill, the exact colours and the font: not decided.
- ❓ Button position: The Bound Ones centres it; FRONTIER's **position follows Nimian Legends** instead ([[Ref - Nimian Legends Start Button Positioning]]).

## Related systems
- [[Main Menu]] · [[Player Experience]]
