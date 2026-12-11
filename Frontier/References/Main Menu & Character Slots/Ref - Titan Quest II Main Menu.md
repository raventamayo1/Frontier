---
type: reference
source: main menu 2.jpg (provided by the user)
date added: 2026-12-11
tags: [reference, ui, main-menu]
---
# Ref — Titan Quest II Main Menu

Back to: [[References Index|References]] · [[UI Reference Library]] · [[00 Start Here]] · Design: [[Main Menu]]

## Source
- Type: Image
- File / URL: `References/Media/main menu 2.jpg`
- Original game or creator (if known): *Titan Quest II* (logo and copyright line on screen: THQ Nordic / Grimlore Games, 2025).

![[main menu 2.jpg]]

## What's in it
A sunny Mediterranean bay with turquoise water, an ancient ship, cliffs and a temple. A dark, see-through vertical panel on the left holds the large metallic "TITAN QUEST II" logo and six stacked buttons: Play, Multiplayer (greyed out), Options, Credits, Changelog, Exit. A decorative frame runs around the screen, with a copyright line and version number along the bottom.

## Study
- A bright, detailed landscape gives a strong sense of place and adventure.
- Each button is a **thin outlined rectangle** with small decorative corner patterns; all buttons look the same, so nothing stands out more than Play.
- The dark side panel keeps text readable over a busy background.

## How it would work in Roblox
### UI
- Outlined buttons: `UIStroke` on a `TextButton`; corner patterns would need images.
- A see-through panel: a `Frame` with partial `BackgroundTransparency`, if text ever needs help standing out against a bright background. ❓ Not decided.
### Scripting ideas
- Client vs server: client-only.
- Rough approach: planned with the screen ([[Main Menu]]).

## Research
- *Titan Quest II* is the 2025 sequel to *Titan Quest*, published by THQ Nordic and developed by Grimlore Games (as shown in the screenshot's copyright line). Not researched further.

## Takeaways for Frontier
**Taking inspiration from (✅ decided):**
- A **full-screen fantasy landscape** with an **adventurous** feel.
- Thin outlined rectangular buttons (supporting evidence; FRONTIER's style follows **The Bound Ones**: [[Ref - The Bound Ones Play Button and Layout]]).

**Not decided or not using:**
- ❌ A side panel with six equal buttons: FRONTIER is **minimal, with PLAY as the only prominent option**.
- ❌ Exit, Multiplayer and Changelog buttons: not part of FRONTIER's menu (Credits goes in a **secondary menu**).
- ❌ The logo on the left: FRONTIER's logo is **centred near the top**.
- ❓ A decorative screen frame, a version number or a copyright line: not decided.

## Related systems
- [[Main Menu]] · [[Player Experience]]
