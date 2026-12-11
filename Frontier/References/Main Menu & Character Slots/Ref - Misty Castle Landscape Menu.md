---
type: reference
source: main menu 1.jpg (provided by the user)
date added: 2026-12-11
tags: [reference, ui, main-menu]
---
# Ref — Misty Castle Landscape Menu

Back to: [[References Index|References]] · [[UI Reference Library]] · [[00 Start Here]] · Design: [[Main Menu]]

## Source
- Type: Image
- File / URL: `References/Media/main menu 1.jpg`
- Original game or creator (if known): ❓ not shown in the image. It looks like the main menu of *Hogwarts Legacy*, but that is **not confirmed**.

![[main menu 1.jpg]]

## What's in it
A full-screen painted landscape: a castle with many spires on a cliff, a misty lake, mountains and sun rays breaking through clouds. On the left, a plain text menu: NEW GAME, LOAD GAME (highlighted with a gold glow and a small spark), OPTIONS, CREDITS. No logo is visible.

## Study
- The **background does almost all the work**: soft mist, light rays and depth make it feel calm, mysterious and inviting.
- The menu is tiny plain text on the left, so it never blocks the view.
- The hover/selected effect (a gold glow) is the only decoration on the menu.

## How it would work in Roblox
### UI
- Background: an `ImageLabel` filling the screen (`ScaleType = Crop` so it fills any screen shape without stretching), or a real 3D scene viewed by the camera. ❓ Image vs 3D scene not decided.
### Style (art, lighting, sound)
- Mist and light rays: painted into an image, or in 3D with `Atmosphere`, fog and lighting effects. ❓ Not decided.
### Scripting ideas
- Client vs server: client-only.
- Rough approach: planned with the screen ([[Main Menu]]).

## Research
- Not researched further: the source isn't confirmed, and only the mood is being used.
- `ImageLabel.ScaleType` (Crop) fills the frame without stretching — [Roblox docs: ImageLabel](https://create.roblox.com/docs/reference/engine/classes/ImageLabel)

## Takeaways for Frontier
**Taking inspiration from (✅ decided):**
- A **full-screen fantasy landscape background**.
- The **peaceful, atmospheric** mood.

**Not decided or not using:**
- ❌ The text-list menu (New Game, Load Game, Options, Credits): FRONTIER has **PLAY as the only prominent option**, Settings as a corner icon, and Credits in a secondary menu.
- ❓ The gold hover glow: not decided.
- ❌ The castle or any part of this artwork: FRONTIER never copies another game's art.

## Related systems
- [[Main Menu]] · [[Player Experience]]
