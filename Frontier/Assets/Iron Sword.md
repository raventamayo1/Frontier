# 🗡️ Iron Sword

Back to: [[Assets Index]] · Related: [[Tools & Setup]] · [[Game Design Document]] (weapons)

**Status:** 🧪 Test asset (first model made through Blender MCP), saved 2026-12-10, **not exported** to Roblox yet.
**File:** `C:\Users\raven\Documents\Roblox game\Assets\Weapons\IronSword.blend`

## What it is
A simple low-poly fantasy iron sword: blade, crossguard, leather grip and pommel. **45 faces** in total, flat shaded so the facets show.

## Parts
Everything is in the Blender collection `IronSword`, parented to an empty named `IronSword` (its origin is where the grip meets the crossguard).

| Object | Shape | Faces | Material |
|--------|-------|-------|----------|
| `Sword_Blade` | Diamond cross-section, tapering to a point | 9 | DarkIron |
| `Sword_Crossguard` | Box | 6 | DarkIron |
| `Sword_Grip` | 8-sided cylinder | 10 | BrownLeather |
| `Sword_Pommel` | Low-poly ico sphere | 20 | DarkIron |

Size: about 1.02 m tall, 0.22 m across the crossguard.

## Materials (Principled BSDF)
| Material | Base colour (RGB) | Metallic | Roughness |
|----------|-------------------|----------|-----------|
| DarkIron | 0.24, 0.24, 0.26 | 1.0 | 0.38 |
| BrownLeather | 0.20, 0.10, 0.045 | 0.0 | 0.8 |

DarkIron started at 0.06 (nearly black) and was lightened so it reads as iron.

## Known limitations
- The .blend also still contains Blender's default **Cube, Light and Camera**. They aren't part of the sword; exclude them when exporting.
- The sword sits 3 m to the side of the world origin. Before export, its position and size will need setting for Roblox (Roblox uses studs, not metres). ❓ Not decided yet.
- Materials will look different in Roblox, which uses its own lighting and material system.

## Next steps (not started)
- ❓ Export to FBX and import into Studio, once the user asks.
