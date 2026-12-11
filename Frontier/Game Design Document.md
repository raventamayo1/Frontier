# 📘 Game Design Document — Frontier

Back to: [[00 Start Here]] · Related: [[Systems Index|Systems]] · [[References Index|References]] · [[Design Questions]] · [[Decisions]] · [[Roadmap]]

*✏️ Renamed from "Game Idea" on 2026-12-10. This is the game design document: what the game is and how it plays. Approved decisions in full: [[Decisions]]. How the code is built: [[Architecture]].*

> **Legend:** ✅ **Confirmed** = you decided it. 💡 **Suggestion** = Claude's idea, not decided yet. ❓ **Open** = still to discuss (see [[Design Questions]]).
> Nothing becomes ✅ unless you say so.

## Elevator pitch ✅
**FRONTIER** is a large, interconnected fantasy MMORPG on Roblox. You explore a living world of towns, wilderness, dungeons and boss lairs. You hunt specific monsters for their unique drops, level up, and work your way into stronger gear. You play mostly solo, and can team up with others for the hardest content.

## Genre & inspirations ✅
- **Genre:** Traditional fantasy MMORPG. Not a simulator or clicker.
- **Inspired by:** The *atmosphere and world-building* of **Sword Art Online**: a vast world that feels alive and dangerous, with other players in it.
- 💡 **Originality note:** we take SAO's *feeling*, not its content. Frontier gets its own world, place names, lore, characters and look. No Aincrad, Kirito, "Link Start" and so on. This keeps the game safe on Roblox and gives it its own identity.

## Core gameplay loop ✅
1. **Explore** the world and discover new locations.
2. **Hunt** monsters and collect their unique drops.
3. **Gear up** with weapons, armour, accessories and crafted items.
4. **Level up** and meet the level requirements for stronger gear.
5. **Push further** into harder zones, dungeons, quests and bosses, then repeat.

## Player goals
- **Short-term (minutes):** kill a monster, get a drop, finish a quest step. ✅
- **Mid-term (a session):** farm a specific monster for a specific item, clear a dungeon, gain levels. ✅
- **Long-term (weeks):** reach endgame zones, beat major bosses, collect rare and boss-exclusive gear. ✅

## Setting & style
- **World:** One massive, interconnected fantasy world. ✅
  - **Structure ✅ (2026-12-10):** the overworld is one seamless streamed place, built in self-contained regions. Dungeons and boss arenas are separate instanced places.
  - Places: towns, villages, inns, blacksmiths, merchants, forests, caves, dungeons, monster territories, boss areas. ✅
  - The world should feel **alive**: NPCs, other players, monsters with territories. ✅
- **Art style:** ❓
- **Mood / music:** ❓

## Key features

### Character creation & races ✅ (2026-12-10)
Full details: [[Races & Character Creation]]
- New characters **roll a random race**. You can reroll your starting race, **earn more rerolls** by playing, or **buy them with Robux**.
- **Roll odds ✅:** [[Decisions]] D9 (full table in [[Races & Character Creation]]). ✏️ *The numbers used to be repeated here; now they live in one place.*
- **Reroll economy ✅:** 1 free reroll at creation, the new race always replaces the old one, reroll anytime and keep progress, pity up to Epic only, earned from levels, quests and logins, account-bound, sold as singles + bundles. Exact numbers and prices ❓ later. ([[Decisions]] D10)
- **Characters ✅:** one save per account, holding a list of characters. Each character has its own race, rerolls, pity, level, inventory and gear. Players start with **1 slot**. More slots may come later (how many, and how they unlock, is ❓ open). ([[Decisions]] D11)
- **13 races** in the initial lineup, sorted into rarity tiers (no additions or removals without discussion). ✏️ *Wraith added as the second Epic race on 2026-12-11 ([[Decisions]] D8).*
- **All 13 races are designed ✅ (the original 12 on 2026-12-10, Wraith on 2026-12-11).** Each has a stat tilt, passive(s), a racial skill, milestone perks, a non-combat perk and a look. Higher tiers add: a 2nd trait (Uncommon+), a signature mechanic and a drawback (Rare+), a transformation (Epic), an aura (Legendary), and a one-of-a-kind mechanic (Mythical). Higher-rarity races get only a **small, capped** power edge.

### Rarity ✅ (2026-12-10)
- **One rarity system for both races and equipment:** Common → Uncommon → Rare → Epic → Legendary → Mythical.
- Colours ❓. Which tiers give weapons a Signature ability ❓.

### Combat ✅
- Traditional MMORPG combat with **cooldowns**.
- **Several weapon types.**
- **Three unique abilities per weapon** (the skills belong to the weapon).
- **No classes ✅ (2026-12-10):** your equipped weapon decides your playstyle.
- **Per-item abilities ✅ (2026-12-10):** each individual weapon has its own abilities, so a rare sword can have different or stronger skills than a basic one.
- **Abilities unlock with player level ✅ (2026-12-10).**
  - Ability 1 unlocks at the weapon's equip level, and abilities 2 and 3 a set number of levels later. Each item can override this. 💡 Default offsets: +0 / +5 / +10, not yet confirmed.
  - Locked abilities show greyed out with a padlock and "Unlocks at Lv X".
- **Signature (4th) ability ✅ (2026-12-10):** every boss-exclusive weapon, and the top rarity weapons, have a 4th ability. It's a flashy, long-cooldown move unique to that weapon, and it unlocks at the item's level +15 (can be overridden). Which rarity tiers count is ❓ until rarities are decided.
- **Evasive movement**, possibly a **combat roll**. (Exact form ❓)
- **Monster-specific abilities and behaviours.**
- **Boss encounters with meaningful mechanics.**
- ❓ Is there a basic attack as well as the 3 abilities? Controls, camera, lock-on: see [[Design Questions]].

### Equipment ✅
Six slots:
1. Weapon
2. Helmet
3. Chest Armour
4. Leg Armour
5. Accessory 1
6. Accessory 2

- **Weapons** have their own skills (the 3 abilities above).
- **Accessories** give **passive bonuses** or **unique active abilities**.
- Every item has a **level requirement**. You can *own* an item before you reach that level, but you can't *equip* it until you do.
- **Rarity tiers ✅:** Common, Uncommon, Rare, Epic, Legendary, Mythical (the same as races).
- ❓ Fixed or random stats, upgrading or enhancing.

### Monster drops ✅ (top priority feature)
- Every monster type has **its own loot table**: materials, weapons, armour, accessories, **rare drops**.
- **Bosses** have **exclusive rewards**.
- Players should have reasons to **farm particular monsters repeatedly** for particular items.
- **Personal loot ✅ (2026-12-10):** every qualifying player gets their own private roll.

### Progression ✅
- Character **levels** from experience.
- **Fixed stat growth per level ✅ (2026-12-10).** Gear is what really sets players apart.
- Stronger equipment unlocks as you level.
- **Quests** and **discovering locations**.
- **Crafting materials** exist. (How crafting works ❓)

### Multiplayer ✅
- **Mainly solo progression**, with **optional co-op** for harder content.
- **Boss contribution requirement:** a player must deal *enough damage* to qualify for boss rewards and XP, so inactive players get nothing.
  - **Rule ✅ (2026-12-10):** deal at least a set **% of the boss's max HP**, tuned per boss.
  - **Future ✅:** support actions (healing etc.) should also be able to count, so the system must be built to allow it.

## Target players
- **Solo, co-op or PvP:** Solo-first, optional co-op. ✅ PvP ❓
- **Age / audience:** ❓
- **Server size:** ❓

## Monetisation (optional)
- **Race rerolls can be bought with Robux ✅**, as singles + bundles, with odds and pity progress shown before buying. Prices ❓ later. Roblox's paid random item rules apply: odds must be shown before buying, and there's a country check. See [[Races & Character Creation]].
- Everything else ❓ not discussed yet.

## Development philosophy ✅
- The developer is a **complete beginner**. Claude explains *what* it's doing, *why*, and *how each system works*.
- Build **one system at a time**, properly. **Maintainable and expandable** comes before fast.
- **No major design decisions without discussing first.** Confirmed decisions and suggestions are always labelled.

## Open questions
→ All tracked in [[Design Questions]].
