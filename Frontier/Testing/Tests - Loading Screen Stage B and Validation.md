# Tests: Loading Screen, Stage B (artwork) and final validation

Back to: [[Loading Screen]] · [[Loading Screen Plan]] · [[Test Records]]
**Dates:** 2026-12-12 · **Run by:** Claude in Roblox Studio (FRONTIER, place 118778212853006) and the user (real phone, normal Roblox client, after a private test publish) · **Data store:** Studio tests used `PlayerData_Studio`; the user's live play used their own save in `PlayerData` (the owner playing their own private game, not a test of other players' data).
**Result: ✅ passed. Loading Screen phase closed 2026-12-12.** Full measurements are in [[Loading Screen Plan]] P-B10 to P-B14.

| Test | Result | Where |
|---|---|---|
| LT1 normal load | ✅ completes after 2.5 s with cached images, about 3.4–3.5 s on a Studio join | P-B14 |
| LT2 slow connection | ✅ after the [[Bugs]] #3 fix: 3G simulation 3.1 s; images 8 s late fade in fully and stay 1.1 s | P-B14 |
| LT3–LT5 slow save, failed load, locked save | ✅ in Stage A; the loading logic for these didn't change in Stage B, and the regression covers the server side. Not rerun live with the final art | [[Tests - Loading Screen Stage A]] |
| LT6 missing image | ✅ warnings, screen still completes | P-B14 |
| LT7 Reduced Motion on | ✅ forced on in a test copy: scenery still, rune steady, glow 70–100% | P-B14 |
| LT8 Reduced Motion switched mid-screen | ✅ in Stage A; not rerun with the final art | [[Tests - Loading Screen Stage A]] |
| LT9 devices | ✅ 16:9, 21:9, 4:3 (iPad), iPhone 14 in the Device Simulator; sizes unchanged after the fix | P-B12 to P-B14 |
| LT10 real phone | ✅ **reported by the user**: everything looked good. Frame rate not measured on the phone (Studio: 171 fps) | P-B14 |
| LT11 respawn after hand-off | ✅ in Stage A; not rerun | [[Tests - Loading Screen Stage A]] |
| LT12 regression | ✅ 72/72 (287.8 s) after the fix | P-B14 |
| L16 in the normal client | ✅ **reported by the user**: no zoom | P-B14, [[Bugs]] L16 |
| Font licence | ✅ GPL v2+ with font exception; our use permitted | P-B14 |

## Not tested
- Frame rate measured on a real phone (the user's visual check only).
- Other real devices (only the user's phone and computer).
- LT3–LT5, LT8 and LT11 live with the final artwork (they passed in Stage A with unchanged logic).
