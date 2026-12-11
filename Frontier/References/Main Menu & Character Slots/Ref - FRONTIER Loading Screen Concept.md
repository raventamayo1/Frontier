---
type: reference
source: Main menu loading screen.png (generated concept, provided by the user)
date added: 2026-12-11
tags: [reference, ui, loading-screen]
---
# Ref — FRONTIER Loading Screen Concept

Back to: [[References Index|References]] · [[UI Reference Library]] · [[00 Start Here]] · Design: [[Loading Screen]]

> ⭐ **The visual inspiration for the Loading Screen** (the user's decision, 2026-12-11). **A reference only, not a final game asset.**

## Source
- Type: Image (an AI-generated concept made for FRONTIER)
- File / URL: `References/Media/Main menu loading screen.png`
- Original game or creator (if known): a generated concept discussed with the user; not taken from another game.

![[Main menu loading screen.png]]

## What's in it
Four versions of the same bright fantasy scene, labelled 1–4: a sunlit valley with green meadows, a river and lake in morning mist, snowy mountains, a tall castle on a hill to the right, ruined stone arches and a tree on the left, and blue sky with soft clouds. A silver "FRONTIER" logo with a compass-star emblem sits centred near the top. Each version shows a different loading indicator at the bottom centre:
1. a thin golden progress bar;
2. a **small glowing golden runic symbol** (a diamond-shaped star);
3. a simple golden circular ring;
4. three small golden dots.

## Study
- Bright, warm and peaceful: natural greens, soft blues and golden sunlight, with mist adding depth.
- Very little UI: only the logo and one small indicator, so the scenery carries the mood.
- The gold indicator stands out against the greens and blues without being loud.

## How it would work in Roblox
### UI
- A full-screen `ScreenGui` (`IgnoreGuiInset = true`) with a background, the logo, and the indicator.
- The pulsing rune: an `ImageLabel` whose transparency or glow is animated with `TweenService` (repeating, reversing).
### Style (art, lighting, sound)
- "Drifting clouds, moving mist, swaying foliage" from a still painting needs separate layers (for example sky, clouds, mist and foreground as separate images that move slowly), or a real 3D scene. ❓ Not decided ([[Loading Screen]] LS-Q3).
### Scripting ideas
- Client vs server: client-only display. When loading ends depends on the server's `DataStatus` attribute (see [[Loading Screen]]).
- Images must be uploaded to Roblox and loaded before they can show (`ContentProvider:PreloadAsync`).

## Research
- `TweenService` animates UI properties smoothly, including repeating and reversing — [Roblox docs: TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService)
- `ContentProvider:PreloadAsync` loads images before they're shown — [Roblox docs: ContentProvider](https://create.roblox.com/docs/reference/engine/classes/ContentProvider)

## Takeaways for Frontier
**Taking inspiration from (✅ decided):**
- A **bright fantasy landscape** with natural greens, soft blues and warm sunlight.
- The **logo centred near the top**.
- **Version 2: the small glowing golden runic symbol** at the bottom centre.
- **Minimal**: no extra text or UI.

**Not decided or not using:**
- ❌ Versions 1, 3 and 4 (progress bar, ring, dots): not chosen.
- ✅ The logo: ✏️ *2026-12-11: FRONTIER's logo is based on this one (silver serif lettering, compass-star emblem), remade cleanly as its own image ([[Loading Screen]] LS-D19).*
- ✅ The scenery and composition: ✏️ *2026-12-11: the final artwork will be a close high-resolution remake of this scene, made in separate layers ([[Loading Screen]] LS-D18). This image itself is still not used in the game.*
- ❌ The labels and the dark caption bars: they're only there to compare the four versions.

## Related systems
- [[Loading Screen]] · [[Main Menu]] · [[Player Experience]]
