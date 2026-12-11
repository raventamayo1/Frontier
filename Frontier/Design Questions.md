# ❓ Design Questions

Back to: [[00 Start Here]] · Related: [[Decisions]] · [[Game Design Document]] · [[Systems Index|Systems]]

Decisions we still need to make **together**. Each one has Claude's 💡 suggestion. When you decide, add it to **[[Decisions]]** with the date, strike it through here, and update [[Game Design Document]].

**Numbering:** `Q` = open question (this note) · `D` / `TD` = approved decision ([[Decisions]]). ✏️ *2026-12-10: the numbers gained a Q or D so open question 10 and decision 10 can no longer be confused. The numbers themselves didn't change.*

## Needed early (they shape the foundation)
✅ All five answered on 2026-12-10: [[Decisions]] D1–D5.

### Follow-ups from those answers
- ✅ Ability unlock levels: decided 2026-12-10 (see [[Decisions]] D2c and D2d).
- 💡 **Default offsets: +0 / +5 / +10.** Not confirmed. The numbers are easy to change later.

## Needed before building combat
- **Q6.** **Controls:** abilities on keys 1/2/3 (+4 for Signature), or Q/E/R (+F)? Is there a basic attack on left-click? Does the game need **mobile and controller** support?
- **Q7.** **Camera:** free third-person, over-the-shoulder, or a lock-on target system?
- **Q8.** **Evasion:** a dodge roll on a cooldown, or a stamina bar?
- **Q9.** **Death penalty:** lose XP? Drop items? Respawn in town?
- **Q19.** **HUD navigation:** minimap, compass bar, both or neither? (You're open to a **compass** and unsure about a **minimap**.) This decides how the Beastkin "Tracker" perk would show monsters.
- **Q20.** **Day/night cycle:** does the world have one, and how long is a day? (Vampire's *Creature of the Night* trait uses it. Until then it only works in dark places.)
- **Q21.** **Names, titles and leaderboards:** how are player names and titles shown above heads? Will there be leaderboards? (You're unsure about leaderboards.) This decides whether Hero gets a unique name colour.
- **Q22.** ~~**Multiple characters**~~ ✅ the save structure is decided ([[Decisions]] D11). **Still open:** how many slots players can eventually have · how extra slots are unlocked (levelling, quests, purchase) · whether any rewards are shared account-wide (e.g. titles, cosmetics).

## Needed before building items
- **Q10.** ~~Rarity tiers~~ ✅ decided (see [[Decisions]] D6). ~~Rarity colours~~ ✅ decided 2026-12-11 ([[Decisions]] D12). Still open: **which tier(s) count as "top rarity"** for the Signature ability (D2e).
- **Q11.** **Fixed stats or random stats?** Does every "Wolf Fang Sword" have the same stats, or are stats rolled?
- **Q12.** **Upgrading:** can gear be enhanced with materials?
- **Q13.** **Crafting:** blacksmith recipes from monster materials?
- **Q14.** **Trading** between players, and a **currency** (gold)?

## Later
- **Q15.** **PvP:** none, duels only, or PvP zones?
- **Q16.** **Server size** and **party size**.
- **Q17.** **Art style:** low-poly stylised, or more realistic?
- **Q18.** **Monetisation:** cosmetics only? (💡 Avoid selling power. It hurts an RPG economy.) *Note: Robux race rerolls are now confirmed ([[Decisions]] D7), so how balanced races are decides how much this matters.*

## Races (being discussed now)
All race questions (R1–R11) live in [[Races & Character Creation]].

## Decided
➡️ **Moved to [[Decisions]] on 2026-12-10, word for word** (D1–D11).

### 💡 How Claude plans to build around the decisions (technical suggestions, not decided)
- **Abilities as reusable building blocks.** An ability like "Dash Slash" is written once, with settings for damage, range and cooldown. Each item picks its blocks and sets its own numbers. A new rare sword is then just a few lines of data, not new code.
- **"Contribution points" instead of raw damage.** For now, 1 damage = 1 point. Later, healing or tanking can also award points, and the boss reward check doesn't need rebuilding.
