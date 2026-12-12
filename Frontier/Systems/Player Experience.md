---
type: system
status: planning
tags: [system, ui, player-experience, flow]
---
# 🧭 Player Experience & Screen Flow

Back to: [[Systems Index|Systems]] · [[00 Start Here]] · Related: [[Races & Character Creation]] · [[Player Data]] · [[Phase 2 Plan]] · [[Roadmap]] · [[Decisions]] · [[Design Questions]] · [[UI Reference Library]] · [[Main Menu]]

> **The central reference for FRONTIER's intended player experience and screen flow.** Written 2026-12-11 from the user's player-experience brief, plus decisions already in the vault.
> Nothing here is built. Each screen is still designed one at a time (see [[#9. How screens get built]]); this note keeps the bigger picture from getting lost meanwhile.

**Status labels used in this note**
| Label | Meaning |
|---|---|
| ✅ **DECIDED** | Confirmed by the user. Only changed by discussing it first. |
| 🧭 **DIRECTION** | The intended design, but details may still change while that screen is designed. **Counts as OPEN** until the screen's design is finalised. |
| ❓ **OPEN** | Not decided yet. Needs the user's input. |

*Not yet added to [[Systems Index]] or other notes (the user asked for existing documentation to stay unchanged at this stage).*

---

## 1. Player journeys

### New player ✅ DECIDED
**[[Loading Screen]] → Main Menu → Character Selection → Character Creation → Character Showcase → Gameplay**

### Returning player ✅ DECIDED
**[[Loading Screen]] → Main Menu → Character Selection → select an existing character → Character Showcase → Gameplay**

*✏️ 2026-12-12: the Loading Screen (built and closed) comes first in both journeys.*
- From Character Selection, returning players can also **Edit** or **Delete** their characters ✅ DECIDED.

### Coming back from gameplay ✅ DECIDED
- Players can **return to Character Selection** from the in-game menu, their current character is **saved safely**, and they can pick another character with **no switching cooldown** (see [[#7. In-game interface]]).

---

## 2. Character Selection and slots

### Slots
| | Status |
|---|---|
| **3 character slots** to start with | ✅ DECIDED |
| **Slot 1 is free** | ✅ DECIDED |
| **Slot 2** is unlocked permanently by **reaching a level requirement or buying it with Robux** | ✅ DECIDED |
| **Slot 3** is unlocked **only with Robux** | ✅ DECIDED |
| Slot unlocks are **account-wide and permanent** | ✅ DECIDED |
| Slot 2's **level requirement** | ❓ OPEN |
| Slot 2 and slot 3 **Robux prices** | ❓ OPEN |
| Whether the level requirement means "any one character reaches level X" or something else | ❓ OPEN |
| Whether more than 3 slots ever exist | ❓ OPEN |

*Fits [[Decisions]] D11 (one save per account: account-wide part + a list of characters; the save already has `slotsUnlocked`). This answers part of [[Design Questions]] Q22; what's still open there (titles or other rewards shared account-wide) stays open.*

### Each character ✅ DECIDED
- Has its **own progression, race, appearance, inventory and equipment** (matches D11, which already gives each character its own race, rerolls, pity, level, XP, inventory and equipment; **appearance is new** and not in the save yet).

### What the slots show
| | Status |
|---|---|
| **Occupied slot:** a **3D preview of the character** wearing their equipped armour and weapon, plus **name, race and level** | ✅ DECIDED |
| **Empty slot:** shows its **unlock requirement** | ✅ DECIDED |
| Exact card layout, sizes and styling | 🧭 DIRECTION (designed with the screen) |

### Actions on an existing character ✅ DECIDED
- **Play** · **Edit** · **Delete**.
- **Delete safeguards:** a clear **permanent-loss warning** → the player **types the character's exact name** → a **final confirmation**.
- What **Edit** can change: appearance (see §3). Whether the name can also be changed ❓ OPEN.

---

## 3. Character Creation and appearance customisation

### The screen
| | Status |
|---|---|
| An **immersive, full-screen character editor**, not a traditional Roblox menu | ✅ DECIDED |
| **Layout:** left = appearance categories and controls · centre = large 3D preview with live updates · right = race information, rarity rates and reroll controls · bottom = character name and creation controls | 🧭 DIRECTION |
| Appearance editing also happens in the **Main Menu's Edit Character flow**, never in the in-game Character section | ✅ DECIDED |

### Appearance options 🧭 DIRECTION
The list below is what's intended; the exact options are designed with the screen.
- Male / Female
- Face presets
- Hairstyles and hair colours
- Skin tones
- Eye colours
- General extras
- **Race-specific features and variations**, which **appear automatically depending on the assigned race** ✅ DECIDED (the behaviour; the actual features per race are OPEN).
  - *Already decided in [[Races & Character Creation]]: Beastkin choose an animal type at creation (cosmetic only). Other races' "Look" entries describe their appearance and may become options.*

### Presets and Randomise
- Players can pick from **randomised appearance presets** ✅ DECIDED.
- A **separate Randomise button** generates a completely new appearance ✅ DECIDED.
- How many presets, and what "randomised" covers (does it ever touch race features?) ❓ OPEN.

### Outfits
- **New characters** get the **same basic starting outfit**, whatever their race or gender ✅ DECIDED.
- **Existing characters** show their **currently equipped armour and weapon** ✅ DECIDED.
- What the starting outfit looks like ❓ OPEN.

---

## 4. Race assignment ✅ DECIDED
- Race is **assigned automatically and randomly by the server**. **Players never choose their starting race** ([[Decisions]] D7).
- The **first roll happens automatically**.
- **1 free reroll at creation**, used only if the player wants it (D10).
- The **first roll counts toward pity** (D13).
- Odds: D9. Pity limits: D13 (N = 125, M = 500, development placeholders). Rarity colours: D12.
- The race must be **saved safely** (through `DataService.updateCharacter`, TD19).
- **Rerolls are also available later during gameplay** (D10: "reroll anytime"); **how they're reached** ❓ OPEN.
- Where race info, rarity rates and reroll controls sit: the right side of the Creation screen 🧭 DIRECTION.
- When exactly the first roll happens (on opening Creation, or another moment) ❓ OPEN, tied to the exploit in §8.

---

## 5. Character Showcase ✅ DECIDED
Shown to **both new and returning characters** before they enter gameplay.
- The character with their **current appearance and equipped armour and weapon**.
- A **random stylish pose**.
- **Clean, sleek, visual-only:** the character centred against a **dark, neutral, studio-style background** with **subtle lighting**.
- **No** name, race, level or any other information.
- **One prominent PLAY button** and nothing else. Pressing PLAY moves into gameplay.
- It's a **presentation screen, not the spawn location**. The player's avatar enters the world only after PLAY.
- Which poses, how many, and how they're made (animations) ❓ OPEN.
- The transition from Showcase into gameplay (fade, camera move…) ❓ OPEN.

---

## 6. Screens at a glance
| Screen | Who sees it | Purpose | Overall status |
|---|---|---|---|
| Main Menu | Everyone | Entry point | ✅ in the flow · ✅ core design decided 2026-12-11 (landscape background, centred logo, one outlined PLAY button, Settings corner icon, Credits in a secondary menu) · details ❓ in [[Main Menu]] |
| Character Selection | Everyone | Pick, create, edit, delete characters; see slots | ✅ core decided · layout 🧭 |
| Character Creation | New characters | Appearance, auto race + reroll, name | ✅ core decided · layout and options 🧭 |
| Edit Character | Existing characters (from Selection) | Change appearance | ✅ exists · scope ❓ |
| Character Showcase | Everyone, before gameplay | Present the character, PLAY | ✅ decided · poses ❓ |
| Gameplay + in-game menu | Everyone | Play; Character, Inventory, Settings, Social, Return to Character Selection | 🧭 (later phases) |

---

## 7. In-game interface
- The in-game menu will **eventually** include: **Character · Inventory · Settings · Social · Return to Character Selection** 🧭 DIRECTION (built across later phases).
- The **Character** section covers character information, progression, equipped equipment, stats, attributes and racial abilities. **No appearance customisation** there ✅ DECIDED.
- **Return to Character Selection:** saves the current character safely and lets the player pick another, **no switching cooldown** ✅ DECIDED.
- Where in-game rerolls live ❓ OPEN (§4).

---

## 8. Open issues

### ⚠️ HIGH PRIORITY: free-reroll / deletion exploit ❓ OPEN
*Identified by Claude 2026-12-11. **No solution is decided or built.***
- **Backing out of Creation:** if the race is rolled when Creation starts but the character is only saved when the player confirms, a player could leave and start again to get a **new first roll and a new free reroll**, as many times as they like. Pity is **per character** (D11), so it would also start fresh.
- **Deleting and recreating:** the same thing through **Delete**: delete a character, create a new one, get a fresh roll and free reroll.
- **Why it matters:** it would make rare races much easier to get than the approved odds (D9) and the pity rules (D13) intend, and it affects what paid rerolls are worth (Phase 8).
- **Must be decided before** the Creation screen's server side is planned. Possible directions were mentioned in chat (keeping a draft character, or keeping the rolled race on the account until creation finishes); **none is chosen**.

### Other open questions ❓
| # | Question | Notes |
|---|---|---|
| O1 | **Naming rules:** unique or not? length? allowed characters? can names change? | Roblox requires filtering player-typed text. Linked to [[Design Questions]] Q21 (names above heads). The Delete check relies on the exact name. |
| O2 | **Slot 2 level requirement; slot 2 and 3 Robux prices** | Robux purchases follow Roblox's rules; monetisation is Phase 8 in the [[Roadmap]]. |
| O3 | **Appearance data:** which options exist, how they're stored in the save, and how race-specific features are kept when a race is rerolled | The save has no name, gender or appearance fields yet (SaveTemplate change, with tests). |
| O4 | **Showcase poses and animations** | How many, how they're made, random per visit or per character. |
| O5 | **Equipment previews before the gear system** | Armour and weapons arrive in Phase 4, so until then previews can only show the starting outfit. |
| O6 | **In-game reroll access** | D10 says reroll anytime; the screen or menu for it isn't decided. |
| O7 | ~~**Main Menu contents**~~ ✅ core design decided 2026-12-11 | Recorded in [[Main Menu]] (MM-D1 to MM-D9). Its remaining details are MM-Q1 to MM-Q12 there. |
| O8 | **Edit Character scope** | Appearance only, or name too? Can rerolls be used from Edit? |
| O9 | **What happens to a deleted character's data** | Removed permanently (as the warning says), and whether its slot simply becomes empty. Linked to the exploit above. |
| O10 | **When the first race roll happens** | Linked to the exploit above. |

---

## 9. How screens get built ✅ DECIDED
FRONTIER's player experience is built **one screen at a time**. For each screen:
1. **Discuss and finalise** its design.
2. **Document** the decisions in Obsidian (this note, then the screen's own note).
3. **Review** the relevant architecture and existing systems.
4. **Agree on an implementation plan** (then build and test under the [[Development Rules]]: explanation, risks and the user's approval before building).

*The brief's list of steps may have been cut off after step 4; anything after it isn't recorded here.*

---

## 10. Effect on Phase 2 (noted, not acted on)
- The [[Roadmap]]'s Phase 2 is "Main Menu, Character Creation & Race Rolls". This journey adds **Character Selection, the full appearance editor, the Showcase, Edit, Delete and character switching**, so **Phase 2 will likely need to grow or be split**. The user decides that later; the Roadmap is unchanged for now.
- [[Phase 2 Plan]] Components 2–4 were written before this journey and will need rewriting around these screens. Corrections proposed on 2026-12-11 (automatic first race, no create or roll button) are also not applied yet.
- **Component 1** (race data, roll engine, `updateCharacter`, character checks) is built and tested in Studio but **not accepted, documented or committed**. That's a separate pending decision.

## To do
- [ ] Design the Main Menu (next screen). *Started 2026-12-11: core decisions and open questions in [[Main Menu]].*
- [ ] Decide the free-reroll / deletion exploit before planning the Creation screen's server side.
- [ ] Answer O1–O10 as each screen is designed.
- [ ] Later: link this note from [[Systems Index]] and other notes, and resolve Q22 in [[Design Questions]], when the user allows changes to existing documentation.
