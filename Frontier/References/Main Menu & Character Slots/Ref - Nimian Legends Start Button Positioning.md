---
type: reference
source: main menu button positioning.jpg (provided by the user)
date added: 2026-12-11
tags: [reference, ui, main-menu]
---
# Ref — Nimian Legends: Vandgels, Start Button Positioning

Back to: [[References Index|References]] · [[UI Reference Library]] · [[00 Start Here]] · Design: [[Main Menu]]

> ⭐ **Reference for where the PLAY button sits** (the user's decision, 2026-12-11).

## Source
- Type: Image
- File / URL: `References/Media/main menu button positioning.jpg`
- Original game or creator (if known): *Nimian Legends: Vandgels*, a mobile open-world fantasy game by solo developer Robert Kabwe (Protopop Games).

![[main menu button positioning.jpg]]

## What's in it
A bright, sunlit sky above clouds and mountains, with a huge stone sword on the right and a creature's claw reaching through the mist. On the left: the title "NIMIAN LEGENDS / VANDGELS" in large dark lettering, and under it one **START** button. A small version number sits in the bottom-left corner.

## Study
- **Position:** the single button is on the **left side**, **below the title**, roughly in the lower-left part of the screen. That leaves the centre and right free for the scenery.
- Only one action on screen, so there's nothing to decide: press Start.
- The button itself is chunky: a dark filled slab with a light stone-like frame.
- The scene is big, bright and adventurous; snow or dust particles drift across it.

## How it would work in Roblox
### UI
- Position the button with **Scale** values (for example a share of the screen's width and height) and an `AnchorPoint`, so it stays in the same relative place on every screen size.
- ❓ Mobile check needed: the left side near the bottom is where a phone's thumb rests, which is good for tapping, but notches and safe areas need testing (`ScreenGui.ScreenInsets`).
### Layout / level design
- Title and button on one side, scenery on the other, so the background stays visible.
### Style (art, lighting, sound)
- Drifting particles add life to a still background. ❓ Not decided for FRONTIER.
### Scripting ideas
- Services / instances: `ScreenGui`, `TextButton`, `UIAspectRatioConstraint`.
- Client vs server: client-only layout.
- Rough approach: planned with the screen ([[Main Menu]]).

## Research
- *Nimian Legends: Vandgels* is a mobile open-world fantasy adventure by Robert Kabwe, the sequel to *Nimian Legends: BrightRidge*; open beta around 2019 — [App Store listing](https://apps.apple.com/app/id1234134376) · [TouchArcade](https://toucharcade.com/2019/01/28/nimian-legends-vandgels-beta-test/)
- `ScreenGui.ScreenInsets` controls whether UI avoids notches and system bars — [Roblox docs: ScreenGui](https://create.roblox.com/docs/reference/engine/classes/ScreenGui)

## Takeaways for Frontier
**Taking inspiration from (✅ decided):**
- **Where the PLAY button sits**, similar to this screen.
- A single main action.

**Not decided or not using:**
- ❌ The chunky stone-framed button: FRONTIER's button style comes from **The Bound Ones** ([[Ref - The Bound Ones Play Button and Layout]]).
- ❌ The left-aligned title: FRONTIER's logo is **centred near the top**.
- ❓ The exact position values, and how a left-side button sits with a centred logo: open (see [[Main Menu]]).
- ❓ The version number in the corner, drifting particles: not decided.
- Never copy its scenery or creatures; FRONTIER makes its own art.

## Related systems
- [[Main Menu]] · [[Player Experience]]
