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
- File / URL: `References/Media/Loading Screen references/main menu buttons style 1.jpg` (moved by the user, 2026-12-12)
- Original game or creator (if known): a game called *The Bound Ones* (title shown on screen). ❓ Developer and platform not confirmed (a web search found nothing for it).

![[main menu buttons style 1.jpg]]

## What's in it
A dark title screen: two large wooden puppeteer hands hang over a dim stage with strings, candles and a red rug. The title "The bound ones" sits centred in the upper third in a cream serif font. Below it, centred, is one highlighted **Play** button, then two plain text options, **Setting** and **Exit**, stacked underneath.

## Study
- **One clear main action.** Play is the only option drawn as a button; the others are small plain text, so the eye goes straight to Play.
- **The Play button:** a short rectangle with a **thin gold outline**, slightly **cut (angled) corners**, a **dark, see-through gold fill**, and **large, clearly readable serif small-caps text**. It feels elegant rather than chunky.
- **Centred, symmetrical layout:** title, then button, all on the centre line. Lots of empty space around them.
- The background is dark and low-contrast, so the cream and gold text stands out.

## Detailed study (2026-12-12, for the Main Menu design session)
*Measured on the 1280 × 769 image. Hover and press states can't be seen in a still image; anything about them is marked as an inference.*

**Layout and hierarchy**
- **One vertical axis.** Title, Play, Setting and Exit are all centred on the same line; nothing sits off to the side.
- **Three clear levels:** the title (about 68% of the width, letters about 9.5% of the screen height) ≫ Play (the only boxed item) ≫ Setting and Exit (plain text).
- **Generous, even rhythm.** About 12% of the screen height between the title and Play, then about 11% between each option. The menu uses only the middle half of the screen.

**The Play button**
- **Small and wide:** about 15% of the screen width and 6.6% of its height (roughly 3.7 : 1). It's modest next to the title; it wins through treatment, not size.
- **A double frame:** an outer gold line, a **thin dark gap**, then the fill. The gap makes it look inlaid and precise rather than flat.
- **Only two corners are cut**, diagonally opposite (top-left and bottom-right); the other two are square. This gives a sense of direction and avoids the generic "rounded rectangle" look. The gold line has **small breaks near the square corners**, like a crafted bracket.
- **Fill:** a muted, dark olive-gold (about RGB 86, 72, 37), nearly solid. It's darker and duller than the outline, so the outline and text do the shining.
- **Text:** cream, not pure white or gold. Classical serif **small caps**, with letters about half the button's height and plenty of space on both sides.

**Secondary options**
- Setting and Exit are **plain text, no box**, in the same font at about two-thirds of Play's size, in a near-white cream.
- *Inference:* the box probably marks the **selected or hovered** option rather than belonging only to Play, a common pattern that also works with keyboard or gamepad focus. Unconfirmed.

**Typography and colour**
- **One font family throughout** (a high-contrast classical serif in small caps), in three sizes only.
- **A narrow palette:** cream text, one gold accent, a dark olive fill and a darkened background. Nothing competes.
- The background is darkened around the menu (vignette and low contrast), so the interface needs no panel behind it.

**Why it works**
- **Restraint:** one decorative idea (the cut-corner gold frame), used once.
- **Readable instantly:** a clear order of importance, lots of empty space, and high contrast against a quiet background.
- **Cohesive:** the title, button and options share one font, one colour family and one axis, so they read as one designed object.

### Principles to carry into FRONTIER (suggestions, not decisions)
- **One emphasised action, everything else quieter.** The highlight could also show focus or hover.
- **A crafted frame** (inlay gap, cut corners, broken line) instead of a plain box, in FRONTIER's own form. For example, echo the **logo's compass-star** or the **rune's diamond** instead of copying the bracket shape.
- **Few sizes, one font family, a narrow palette.** FRONTIER already has the logo's warm silver, the rune's amber and cream-white.
- **⚠️ A key difference:** FRONTIER's background is **bright and busy** (a sunlit valley), not dark. The reference's contrast comes from its dark scene, so FRONTIER would need its own way to keep text readable: a soft local shadow or vignette behind the buttons, a more solid fill, or stronger text shadow. This is the main thing to test with variations.
- **Placement is still open.** The Bound Ones centres the menu; the earlier decision points to Nimian Legends' left-of-centre position (MM-Q1). The study supports comparing **both** on FRONTIER's scenery.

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
