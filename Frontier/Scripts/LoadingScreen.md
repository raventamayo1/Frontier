---
type: script
script type: LocalScript
location: ReplicatedFirst.LoadingScreen
tags: [script, loading-screen]
---
# LoadingScreen

Back to: [[Scripts Index|Scripts]] · [[00 Start Here]] · System: [[Loading Screen]] · Plan: [[Loading Screen Plan]]

- **Type:** LocalScript (runs on each player's device)
- **Location in Studio:** `ReplicatedFirst.LoadingScreen`
- **Why here:** scripts in `ReplicatedFirst` run before anything else loads, so FRONTIER's screen replaces Roblox's default loading screen straight away. It's the one allowed exception to "one client starting point" ([[Decisions]] TD22).

## What it does
1. Builds the full-screen loading screen (`ScreenGui` named `LoadingScreen`), removes Roblox's default loading screen and hides Roblox's interface (menu button only).
2. Shows a sky gradient at once, then preloads the images (`PreloadAsync`). An image that fails is warned about in Output (`[LoadingScreen] Image didn't load…`) and the screen carries on.
3. Fades in the scenery, logo and rune (1 s), then runs the motion: the "Golden morning" atmosphere ([[Loading Screen]] LS-D52; all values in the `ATMOSPHERE` settings table) and the rune's pulse. Atmosphere: sky (stacked cloud wisps, a slower wider layer, a haze streak), four valley mist bands drifting and breathing out of step, two warm sun glows (the rune's glow image, tinted) swelling slowly, and 16 reused light specks drifting up through the sunlit side. With **Reduced Motion** on, all of it is still (warm glow steady, specks hidden) and the rune glows gently.
4. Waits for all of: the images, `game.Loaded`, the player's `DataStatus` = `"Ready"` (set by [[DataService]]; only read, never trusted, TD14), and the minimum time. Then sets the `LoadingComplete` attribute and hands over.
5. **Hand-off (temporary, [[Bugs]] L12):** the rune fades (0.6 s), then everything fades (1.2 s), Roblox's interface comes back, and the screen is removed. To be replaced by LS-D23 when the [[Main Menu]] exists.

## Settings at the top of the script
| Setting | Value | Meaning |
|---|---|---|
| `ASSETS` | image IDs | Background tiles, cloud wisps, mist, rune, logo ([[Assets Index]]). Logo `125428080534356`, rune lines `73190711464370` |
| `LOGO` | box, top 5.8%, width 46.7% | Logo size and place (LS-D43, P-B13) |
| `RUNE` | size, position, glow, pulse | The Celestial Radiant rune (P-B12) |
| `MIN_SECONDS` | 2.5 | Minimum time on screen (LS-D22) |
| `ARTWORK_HOLD_SECONDS` | 1 | Late artwork stays fully visible this long before the hand-off ([[Bugs]] #3) |

## Risks
- **Uploaded images** are Restricted and granted to FRONTIER. If one is removed or moderated, the screen still finishes, without that picture (LT6).
- **Slow image downloads** make the screen last longer (the art must fade in and be seen for 1 s). Normal Studio joins end at about 3.4 s.
- **The hand-off is temporary** (L12), marked `shortcut:` in the code.

## Depends on / used by
- **Uses:** the player's `DataStatus` attribute ([[DataService]]); `GuiService.ReducedMotionEnabled`.
- **Used by:** nothing; it runs by itself. It replaced [[DataController]] (archived).

## Tested
[[Tests - Loading Screen Stage A]] · [[Tests - Loading Screen Stage B and Validation]].
