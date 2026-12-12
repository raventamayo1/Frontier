---
type: reference
source: Frontier gemini generated upscayl 2x.png (Upscayl 2.15, Digital Art model, made by the user)
date added: 2026-12-12
tags: [reference, loading-screen, scenery]
---
# Ref — FRONTIER Background 2× Upscale Candidate

Back to: [[References Index|References]] · [[00 Start Here]] · Design: [[Loading Screen]] · Plan: [[Loading Screen Plan]]

> ⭐ **The selected background candidate** ([[Loading Screen Plan]] P-B6, the user, 2026-12-12). **A candidate only, not the approved master** (gate 3 not passed). **Tested in Studio under P-B7** (results in P-B8, 2026-12-12): uploaded as Restricted Image `76660760485218`; **gate 4 is still not passed.**

## Source
- Type: Image (an upscale of [[Ref - FRONTIER Gemini Background Draft 1]])
- File / URL: `References/Media/Frontier gemini generated upscayl 2x.png`
- **2688 × 1512 PNG, 4,159,957 bytes**. SHA-256 `C9F4683DAE01D7A341CB7ED001590CC7CFDB5C05BCDDCF94552E7CEAADDDE537`. A byte-identical copy is in `Pictures\Upscayl output\`.
- Made with: **Upscayl 2.15**, **Digital Art** model, 2×.

![[Frontier gemini generated upscayl 2x.png]]

## What's in it
The same scene as Draft 1 at twice the size.

## Study
*(Claude's comparison, 2026-12-12: eight matching areas at matching size.)*
- **Better than the original:** crisp castle spires, a more defined rock, very clean clouds, sky and mist. **No repeating patterns, smears or distortions.** Overall colour unchanged (about 2 levels out of 255).
- **Trade-off, accepted by the user:** some painted brushwork flattened. The castle windows turn into flat stone blocks, the leaves into cut-out shapes, and the snow into flat patches.
- The user prefers its look as **less obviously AI-generated**.
- On a 1920-wide screen it's shown slightly shrunk, which hides much of the flattening.

## How it would work in Roblox
### UI
- The likely source for the **background plate** (P-B4): an `ImageLabel` in the existing scene frame, fitted by the Stage A cover fit.
### Style (art, lighting, sound)
- ✅ **Measured in P-B8 (2026-12-12): Roblox stores this image at 1024 × 576**, not 2688 × 1512, so the 2× upscale gains nothing in Roblox. Desktop screens show it noticeably softer than the source; phones show no visible loss ([[Bugs]] L15).
- ✅ Framing confirmed: on 21:9 the spire touches the top when centred; on 4:3 the castle margin is tight and the arches are cut.
- ✅ **Decided (the user, 2026-12-12): shown as 2×2 tiles** (four 1344 × 756 tiles, each stored at 1024 × 576), clearly sharper and seamless ([[Loading Screen Plan]] P-B9). Tile files and IDs: [[Assets Index]].

## Research
- In Upscayl **versions 2.9.9 to 2.11.5**, "Digital Art" was Real-ESRGAN's anime model ("realesrgan-x4plus-anime") — [Upscayl model list (v2.11.5)](https://github.com/upscayl/upscayl/blob/v2.11.5/common/models-list.ts)
- ⚠️ **Not independently verified for Upscayl 2.15:** later versions renamed the file to `digital-art-4x`. The name "Digital Art" and the file size (about 8.7 MB) match the same model, so it's **very likely, but not confirmed**, to be the same model.
- Real-ESRGAN licence: BSD 3-Clause, no restriction on output images — [Real-ESRGAN_LICENSE.txt](https://github.com/upscayl/upscayl/blob/main/Real-ESRGAN_LICENSE.txt)
- Remacri, Ultramix and Ultrasharp are labelled non-commercial in Upscayl — [Upscayl interface text (en.json)](https://github.com/upscayl/upscayl/blob/main/renderer/locales/en.json)
- Full findings: [[Loading Screen Plan]] P-B6.

## Takeaways for Frontier
- ⭐ The working background candidate.
- ✅ Stored at 1024 × 576 per image in Roblox (P-B8), so it's used as 2×2 tiles (P-B9).
- ⚠️ Still needs, per P-B6: gate 4, calm-area edits (lower-left flowers, rune ground), and the clouds and tree decision.
- ❌ Not to be used with the non-commercial Upscayl models.

## Related systems
- [[Loading Screen]] · [[Loading Screen Plan]] · [[Main Menu]]
