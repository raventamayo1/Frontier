---
type: system
status: design
tags: [system, races, character-creation]
---
# 🧬 Races & Character Creation

Back to: [[Systems Index|Systems]] · [[00 Start Here]] · Related: [[Game Design Document]] · [[Design Questions]]

> **Status: 🗣️ Being designed together. Not to be built yet.**
> ✅ = confirmed by you · 💡 = Claude's suggestion · ❓ = still open

---

## 1. Confirmed decisions ✅ (2026-12-10)

### Character creation
- When you create a character, you **roll a random race**.
- You can **reroll your starting race**.
- You can **earn more rerolls by playing**.
- You can **buy more rerolls with Robux**.
### Reroll economy ✅ (decided 2026-12-10)
| Topic | ✅ Decision |
|---|---|
| **Free rerolls at creation** | **1**: a new character gets its first roll plus 1 free reroll |
| **Keep or swap** | **No choice: the new race always replaces the old one.** Every reroll is a real gamble, and you can lose a rarer race. *(Changed 2026-12-10, replacing "keep-or-swap".)* 💡 Suggestion, not decided: show a clear warning before rerolling away a Rare-or-better race. |
| **Rerolling later (R9)** | **Anytime, and progress is kept.** Only your race changes. Level, gear, quests and items all stay. |
| **Pity system** | **Tiered pity, capped at Epic:** a guaranteed **Rare or better** within N rolls, and a guaranteed **Epic or better** within a larger M rolls. **Legendary and Mythical are never guaranteed**, so they stay pure luck and exclusive. The pity counter carries over and is shown to the player. |
| **Earning rerolls** | **Level milestones**, **quests & achievements** (e.g. first major boss kills, discovering regions, story chapters), and **login / weekly rewards**. *(Not chosen: rerolls as monster drops.)* |
| **Trading** | **No.** Rerolls are **account-bound** and can't be traded or gifted. |
| **Selling** | **Singles + bundles** (e.g. 5 or 10 at a small discount). Before every purchase, the game shows each race's odds and your pity progress. |
| **Restricted countries** | Where Roblox restricts paid random items, **paid rerolls are hidden and blocked by the server**. Those players can still earn rerolls by playing. |

✅ **Pity rules (2026-12-11, [[Decisions]] D13):** development placeholders **N = 125** and **M = 500** (not launch values; changed from 75 / 300 on 2026-12-11). The guarantee gives **exactly** Rare or Epic, never Legendary or Mythical, with each race in that tier equally likely (a guaranteed Epic: Dragonkin or Wraith, 50% each). Rare-or-better resets the Rare counter; Epic-or-better resets both. Every roll counts toward pity, including a new character's very first roll.

⏸️ **Numbers still to decide (closer to launch, not assumed):** final pity thresholds N and M · which levels give rerolls · which quests and achievements give them · how often login rewards give them · Robux prices and bundle sizes.

✅ **Multiple characters (decided 2026-12-10):** rerolls and the pity counter belong to **each character**, not the account. Every new character gets its own free reroll. Players start with 1 character slot. ([[Player Data]], [[Decisions]] D11.) Slot counts and unlocks are still open ([[Design Questions]] Q22).

💡 **Tech note:** with pity, the "odds" shown before a purchase must reflect the guarantee when it's about to kick in (Roblox requires displayed odds to stay accurate). The shop UI will calculate this live.

### Race roll odds ✅ (decided 2026-12-10)
Every roll, whether the first one, an earned reroll or a paid reroll, uses these odds. **Within a tier, each race is equally likely.**

| Tier | Tier chance | ≈ 1 in | Races | Chance per race | ≈ 1 in |
|---|---|---|---|---|---|
| Common | **88.2134%** | 1.1 | Human, Elf, Orc | 29.4045% each | 3.4 |
| Uncommon | **10%** | 10 | Beastkin, Halfling, Dwarf | 3.3333% each | 30 |
| Rare | **1.3333%** | 75 | Dark Elf, Vampire | 0.6667% each | 150 |
| Epic | **0.3333%** | 300 | Dragonkin, Wraith | 0.1667% each | 600 |
| Legendary | **0.1%** | 1,000 | Celestial, Demonkin | 0.05% each | 2,000 |
| Mythical | **0.02%** | 5,000 | Hero | 0.02% | 5,000 |
| **Total** | **100%** | | | | |

- These are **your proposed odds**, with one change you approved: **Hero was lowered from 0.04% to 0.02%** so it stands clearly apart from each Legendary race (1 in 2,000). The 0.02% difference went to Common (88.1934% → 88.2134%).
- Rare or better: about **1.8% (1 in 55)** per roll.
- ✏️ *2026-12-11: Wraith joined the Epic tier ([[Decisions]] D8). The tier chances didn't change; Epic's 0.3333% is now shared by two races, so each Epic race is 1 in 600 (Dragonkin was 1 in 300). Each Epic race is still rarer than each Rare race (1 in 150) and more common than each Legendary race (1 in 2,000).*
- **Roblox rule:** the per-race chances above must be shown before every paid reroll (section 2).
- 💡 **Tech note for building:** store the odds as whole-number "weights" (e.g. out of 1,000,000) rather than decimals. That keeps the total exactly 100% with no rounding drift. Displayed per-race numbers will be rounded, so we'll make sure the shown odds still add up to 100%.

### Rarity structure
- **Races and equipment use the same rarity tiers:**

| Tier | Races |
|---|---|
| **Common** | Human, Elf, Orc |
| **Uncommon** | Beastkin, Halfling, Dwarf |
| **Rare** | Dark Elf, Vampire |
| **Epic** | Dragonkin, Wraith |
| **Legendary** | Celestial, Demonkin |
| **Mythical** | Hero |

- This is the **initial lineup**: 13 races. **No races are added or removed without discussing it first.**
- ✏️ *2026-12-11: **Wraith** added as the second Epic race ([[Decisions]] D8). **Dryad** (a nature race: regeneration, roots, vines) was considered and kept as a **reserved candidate** for a later update. Not added. If it's revisited, it needs conditional regeneration (Vampire stays the race that heals constantly) and a non-combat perk that isn't about gathering (Elf's Forager).*

### Race benefit framework (decided 2026-12-10)
| # | Decision ✅ |
|---|---|
| R1 | **Small, capped power edge.** Higher tiers are a *little* stronger overall, but mostly they're more unique and flashier. Gear still matters far more than race. *(The exact cap is 💡 around 5–10% for Mythical vs Common, not confirmed.)* |
| R2 | **Races use:** stat tilts + passive traits, **a racial active skill**, and non-combat perks + distinct looks. |
| R2b | **Every race has a racial active skill, scaled by tier.** Commons get simple, useful ones, and higher tiers get flashier, more unusual ones. |
| R2c | **No weapon affinity.** Races don't get bonuses with specific weapon types. *(This keeps races from turning into classes.)* |
| R3 | **Drawbacks mainly on higher tiers.** Commons are simple and drawback-free. From Rare up, bigger perks come with a clear trade-off. |
| R4b-tier | **Uncommon tier rule: Uncommons start with a 2nd passive trait from Lv 1** (Commons have 1). Still no drawbacks. *(Decided 2026-12-10)* |
| R4c-tier | **Rare tier rule: a signature mechanic + one clear drawback.** Same parts as Uncommon (including 2 traits), but the racial skill or passive is a playstyle-changing "signature mechanic", paired with a real trade-off. *(Decided 2026-12-10)* |
| R4d-tier | **Epic tier rule: the racial skill is a transformation.** Same parts as Rare (signature mechanic, drawback, 2 traits), but the racial skill is a short, dramatic "awakened form" with a long cooldown. Still **one racial button**, the same as every race. *(Decided 2026-12-10)* |
| R4e-tier | **Legendary tier rule: a constant aura + a heavier drawback.** Same parts as Rare, plus an aura that affects everyone nearby, balanced by a heavier drawback than Rare. *(Decided 2026-12-10)* |
| R4f | **Celestial and Demonkin are a mirrored pair:** the same structure with opposite effects, and mirrored drawbacks. *(Decided 2026-12-10)* |
| R4g-tier | **Mythical tier rule: a one-of-a-kind mechanic + a meaningful drawback.** No aura or transformation, but a mechanic no other race has. Total power at the very top of the small cap, never beyond it. Most of the "Mythical" feeling comes from uniqueness and prestige. *(Decided 2026-12-10)* |
| R13 | **Every race has the same hitbox.** Body size, wings and tails are cosmetic only and never make a race easier or harder to hit. *(Decided 2026-12-10)* |
| R14 | **No race ever affects loot:** monster drop chances, drop amounts, drop rarity or gold from monsters. Gathering perks (Elf's Forager, Dwarf's Prospector) are allowed, since they affect plants and ore, not monster drops. *(Decided 2026-12-10)* |
| R4 | **Racial perks unlock at milestone levels.** You start with your core trait, and more unlock as you level ("awakening"). *(Which levels is 💡 e.g. 10 / 25 / 50, not confirmed.)* |

---

## 2. Rules we have to follow (Roblox policy, not a design choice)
Buying a reroll with Robux gives a *random* result, so Roblox counts it as a **paid random item**, like an egg or a crate. Roblox requires:
- **Showing the exact % odds** of every race **before** each paid reroll.
- **Checking each player's country rules** (PolicyService). Where paid random items are restricted, the paid reroll must be hidden, or replaced with a non-random option or a free path.
  - 👍 Our **earned rerolls** already give a free path.
- Declaring it in the game's maturity questionnaire.

Source: Roblox paid random items: https://create.roblox.com/docs/production/monetization/paid-random-items
*This affects how the reroll shop is built later. It doesn't change any decision above.*

⚠️ **Something to discuss when we get to monetisation:** earlier I suggested "avoid selling power" ([[Design Questions]] Q18). Paid rerolls touch on that, so the race balance below decides how much it matters. If races are balanced, paid rerolls buy *variety and excitement*, not power.

---

## 3. Open questions ❓
**Race benefits (being discussed now):**
- ~~R1–R4~~ ✅ decided (see section 1).
- R1b. The exact power cap (💡 ~5–10%). Easier to tune once we can playtest.
- R4b. The exact milestone levels (💡 10 / 25 / 50).
- R5. The identity of each race, decided one at a time (see section 5).
- R12. Controls: which key the racial skill uses (ties into [[Design Questions]] Q6).
- ~~R13, R14~~ ✅ decided 2026-12-10 (see section 1).

**Parked until later:**
- ~~R6. Reroll odds per tier.~~ ✅ decided 2026-12-10 (see section 1).
- ~~R7. How many free rerolls, and how you earn more.~~ ✅ decided 2026-12-10
- ~~R8. Robux reroll pricing, and any pity or guarantee system.~~ ✅ structure decided 2026-12-10 (prices and pity numbers later)
- ~~R9. Can you reroll later in the game? What happens to your progress?~~ ✅ decided 2026-12-10
- ~~R10. Rarity colours (also used for gear).~~ ✅ decided 2026-12-11 ([[Decisions]] D12)
- R11. Which rarity tier(s) count as "top rarity" for weapon Signature abilities ([[Decisions]] D2e).

---

## 4. 💡 Claude's thoughts: how race benefits could work
*Everything in this section is a suggestion for discussion. None of it is decided.*

### The goal
Rolling a rare race should feel **exciting**, but a Common player should **never feel like they lost**. The trick most good RPGs use is called **"sidegrades, not upgrades"**: rarer races are **more unusual**, not simply **bigger numbers**.

### The tools ("levers") a race can use
| Lever | What it is | Example | Watch out for |
|---|---|---|---|
| **Stat tilt** | Small bonuses to some stats, sometimes with a small minus | Orc: +HP, −speed | Keep them small (a few %). Gear should matter more ([[Decisions]] D3). |
| **Passive trait** | Always-on special rule | Vampire: heals a little from damage dealt | Passives are easy to understand and fun to build around. |
| **Racial skill** | An active button with a long cooldown | Dragonkin: breath attack | Weapons already use 3–4 buttons, so this would add one more. |
| ~~**Weapon affinity**~~ | ❌ Not used (decision R2c) | | |
| **Non-combat perks** | Bonuses outside fighting | Dwarf: better at crafting or mining | A great way to make *Common* races appealing without combat power. |
| **Identity & looks** | Appearance, titles, auras, NPC reactions, lore | Celestial: glowing aura | Rarity is *seen* by others, which makes rare races feel special for free. |

### Ways to make rarity meaningful without breaking balance
1. **Rarity = uniqueness, not power.** Commons get simple, reliable bonuses. Higher tiers get stranger, flashier, more build-defining mechanics.
2. **Bigger perks come with trade-offs.** E.g. a Vampire is strong at night and weaker in sunlight. Rare races are *exciting to play*, not simply better.
3. **Visible prestige.** Higher-rarity races look more striking, so everyone can see you rolled something special.
4. **Total power stays close.** If there's any power edge, it's small and capped. A well-geared Human should beat a badly geared Hero.
5. **Gear stays king**, consistent with the decision that fixed stat growth plus gear is where power comes from.

### A possible per-tier "shape" (just a starting point)
| Tier | 💡 What a race at this tier might get |
|---|---|
| Common | Simple stat tilt + 1 simple passive |
| Uncommon | Stat tilt + 1 passive + a non-combat perk |
| Rare | Stat tilt + a stronger passive *with a drawback* |
| Epic | + a racial skill |
| Legendary | + a more unusual passive or skill, with a clear trade-off |
| Mythical | Unique mechanics nobody else has, still capped in raw power |

---

## 5. Race-by-race identity
We'll decide each race **one at a time**. Under the framework, each one gets: **theme · stat tilt · core passive · racial skill · milestone perks · weakness (Rare and up) · non-combat perk · look.**

| Race | Tier | Status | Agreed identity |
|---|---|---|---|
| [[#Human]] | Common | ✅ Decided 2026-12-10 | Adaptable all-rounder, leader and trader |
| [[#Elf]] | Common | ✅ Decided 2026-12-10 | Agile, evasive skirmisher and forager |
| [[#Orc]] | Common | ✅ Decided 2026-12-10 | Sturdy frontline brawler, dangerous when cornered |
| [[#Beastkin]] | Uncommon | ✅ Decided 2026-12-10 (perk 🟡 leading option) | Precise predator who hunts down the wounded |
| [[#Halfling]] | Uncommon | ✅ Decided 2026-12-10 | Lucky, slippery trickster who loves a good meal |
| [[#Dwarf]] | Uncommon | ✅ Decided 2026-12-10 | Stubborn underground fortress, at home in caves and dungeons |
| [[#Dark Elf]] | Rare | ✅ Decided 2026-12-10 | Arcane glass-cannon assassin who picks the fight |
| [[#Vampire]] | Rare | ✅ Decided 2026-12-10 | Aggressive lifestealer who survives by attacking |
| [[#Dragonkin]] | Epic | ✅ Decided 2026-12-10 | Mighty, slow, scaled powerhouse who transforms |
| [[#Wraith]] | Epic | ✅ Decided 2026-12-11 | Spirit-touched soul-binder who gathers souls and spends them to turn spectral |
| [[#Celestial]] | Legendary | ✅ Decided 2026-12-10 | Radiant protector: the aura shields allies |
| [[#Demonkin]] | Legendary | ✅ Decided 2026-12-10 | Infernal tormentor: the aura weakens enemies |
| [[#Hero]] | Mythical | ✅ Decided 2026-12-10 | Boss-slaying champion who rises to great challenges |

### Human
**Common · ✅ Decided 2026-12-10**
*The baseline race: adaptable all-rounders, natural leaders and traders. No weaknesses, works with any weapon, and very friendly to new players.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | Small even bonus to **every** stat | 💡 e.g. +2% each (number not final) |
| **Core passive** | **Quick Learner**: bonus XP from all sources | 💡 e.g. +5% (number not final) |
| **Racial skill** | **Rally**: a short buff for you and nearby allies, long cooldown | 💡 e.g. +10% damage for 8s (numbers not final) |
| **Milestone Lv 10** 💡 | Rally lasts longer | |
| **Milestone Lv 25** 💡 | New passive **Resilient**: recover from stuns and slows faster | 💡 e.g. 10% faster |
| **Milestone Lv 50** 💡 | Rally also heals allies a little | |
| **Weakness** | None (Common tier) | per R3 |
| **Non-combat perk** | **Silver Tongue**: better NPC merchant prices | 💡 e.g. buy 5% cheaper, sell 5% higher |
| **Look** | No special effects, but **the widest appearance customisation** of any race | |

*The milestone **perks** are decided. The milestone **levels** (10 / 25 / 50) are still 💡 (R4b). All numbers will be tuned during playtesting.*

### Elf
**Common · ✅ Decided 2026-12-10**
*Quick, graceful skirmishers who win by not getting hit. Elves get no weapon bonuses (R2c), so their identity comes from speed and evasion. They work with any weapon.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Agile**: bonus to movement speed and attack speed | 💡 exact stats and numbers come with the Stats system (Phase 1) |
| **Core passive** | **Fleet-footed**: your evasive move (dodge or roll) recovers faster | Depends on the evasion design ([[Design Questions]] Q8) |
| **Racial skill** | **Wind Step**: a quick dash in any direction that also removes slows, long cooldown | |
| **Milestone Lv 10** 💡 | Wind Step goes further | |
| **Milestone Lv 25** 💡 | New passive **Counterstep**: your next hit after a dodge deals bonus damage | Rewards skilful dodging |
| **Milestone Lv 50** 💡 | Wind Step gets **2 charges** (use it twice in a row) | |
| **Weakness** | None (Common tier) | per R3 |
| **Non-combat perk** | **Forager**: extra yield when gathering plants, herbs and wood | |
| **Look** | Pointed ears, a taller and slimmer build, nature-inspired hair and skin palettes (silver, pale gold, forest green). No special effects. | |

*Saved for later: stealth ("Moonlight Veil") was kept off Elf on purpose, as it may suit **Dark Elf** better. Hidden-object spotting ("Keen Senses") is free for another race.*

### Orc
**Common · ✅ Decided 2026-12-10**
*Tough frontline brawlers who stand in the fight, take hits, and get more dangerous when cornered. A natural protector in co-op. Works with any weapon.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Sturdy**: bonus to max HP and defence | 💡 exact numbers come with the Stats system |
| **Core passive** | **Bloodrage**: deal more damage the lower your HP is | 💡 e.g. up to +15% near death |
| **Racial skill** | **War Cry**: pull nearby enemies' attention onto you and take less damage for a few seconds, long cooldown | Protector role in co-op, survival tool solo |
| **Milestone Lv 10** 💡 | War Cry lasts longer | |
| **Milestone Lv 25** 💡 | New passive **Unstoppable**: resist knockback and stagger | |
| **Milestone Lv 50** 💡 | **Last Stand**: once per long cooldown, survive a killing blow with 1 HP | Pairs with Bloodrage: at 1 HP you hit hardest |
| **Weakness** | None (Common tier) | per R3 |
| **Non-combat perk** | **Pack Mule**: extra inventory or carrying space | Links to the Inventory system (Phase 2) |
| **Look** | A larger, broader build, tusks, green, grey and brown skin palettes, plus tribal markings and scars. No special effects. | ✅ Cosmetic only, with a normal hitbox (R13). |

*Still free for other races: "Ground Slam", "Intimidating".*

### Beastkin
**Uncommon · ✅ Decided 2026-12-10** (non-combat perk not final)
*Precise predators: leap onto prey, strike vital spots, finish off the wounded, feed, then move on to the next. A strong solo hunter, built for FRONTIER's monster-farming loop.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Predator**: bonus to critical hit chance and crit damage | 💡 numbers come with the Stats system |
| **Core passive** | **Scent of Blood**: deal more damage to enemies below 30% HP | The mirror of Orc's Bloodrage: the *enemy's* HP, not yours |
| **2nd trait (Uncommon)** | **Battle Hunger**: heal a little on each kill | |
| **Racial skill** | **Pounce**: leap onto a target and briefly stun it, long cooldown | An opener, unlike Elf's escape dash |
| **Milestone Lv 10** 💡 | Pounce reaches further | |
| **Milestone Lv 25** 💡 | New passive **Rend**: critical hits make enemies bleed briefly | Pairs with the Predator crit stats |
| **Milestone Lv 50** 💡 | If a Pounced enemy dies within a few seconds, **Pounce's cooldown resets**, so you can chain through a pack | |
| **Weakness** | None (Uncommon tier) | per R3 |
| **Non-combat perk** | 🟡 **Leading option, not final: Tracker.** Nearby rare and elite monsters are shown, never with higher drop chances. | ❓ It depends on the HUD: you're **open to a compass** but **unsure about a minimap**. Final once the HUD is decided ([[Design Questions]] Q19). |
| **Look** | **Choose an animal type** at creation (e.g. wolf, fox, cat, bear, rabbit): ears, tail, fur patterns. **Cosmetic only.** | |

### Halfling
**Uncommon · ✅ Decided 2026-12-10**
*Small, cheerful and lucky. Hits just seem to miss them, big monsters struggle to land a blow, and they fight dirty with a handful of dust. Cosy folk who love a good meal.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Lucky**: a small chance to completely avoid an incoming hit | Passive, unlike Elf's active dodge. 💡 numbers come with the Stats system |
| **Core passive** | **Small Target**: take less damage from area attacks | Strong against big monsters and bosses |
| **2nd trait (Uncommon)** | **Hearty**: a bonus to all healing received | |
| **Racial skill** | **Dust in the Eyes**: nearby enemies' attacks miss for a few seconds, long cooldown | The only "control" racial skill so far |
| **Milestone Lv 10** 💡 | Dust in the Eyes covers a wider area | |
| **Milestone Lv 25** 💡 | New passive **Lucky Streak**: after avoiding a hit, your next attack deals bonus damage | |
| **Milestone Lv 50** 💡 | Blinded enemies also take extra damage from you **and your allies** | Co-op payoff |
| **Weakness** | None (Uncommon tier) | per R3 |
| **Non-combat perk** | **Home Cook**: food you cook or eat gives stronger or longer buffs | Depends on a future food or cooking system |
| **Look** | Short stature, curly hair options, rosy faces, cosy travelling clothes, optional bare feet. **Size is cosmetic only, with the same hitbox as everyone else.** | |

*Deliberately not used: **loot luck**. Because rerolls can be bought with Robux, a race with better drops would make paid rerolls pay-to-win in our most important system.*

### Dwarf
**Uncommon · ✅ Decided 2026-12-10**
*Stubborn miners and smiths who get the most out of good armour, shrug off poison and fire, and are at their best underground. A living fortress that hits back.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Ironclad**: a little more from equipped armour (helmet, chest, legs) | 💡 e.g. +5% to armour stats. Grows with your gear but stays a small %. |
| **Core passive** | **Deep Delver**: a small damage and defence bonus in caves and dungeons | Trade-off: no bonus in open areas or towns. Needs zones tagged as "underground" (World system). |
| **2nd trait (Uncommon)** | **Stout**: resistance to poison, burning and bleeding | The only race resisting damage over time so far |
| **Racial skill** | **Stoneform**: turn to stone for a few seconds, taking massively reduced damage but unable to move or attack | Protects only you (unlike Orc's War Cry) |
| **Milestone Lv 10** 💡 | Stoneform lasts longer | |
| **Milestone Lv 25** 💡 | New passive **Grudge**: bonus damage to the last enemy that hit you | Adds some offence |
| **Milestone Lv 50** 💡 | **Shatter**: when Stoneform ends, the stone bursts, damaging and staggering nearby enemies | Defence turns into a payoff |
| **Weakness** | None (Uncommon tier) | per R3 |
| **Non-combat perk** | **Prospector**: extra ore and stone when mining | The mining twin of Elf's Forager |
| **Look** | Short and broad, braided hair and beard options, metal jewellery, rune tattoos, earthy palettes. **Size is cosmetic only, with a normal hitbox.** | |

*Still free for other races: "Master Smith" (cheaper crafting), "Stonesense" (hidden ore and passages), "Hammer Toss", "Hearty Brew".*

### Dark Elf
**Rare · ✅ Decided 2026-12-10**
*Arcane shadow assassins: deadly when they choose the fight, fragile if caught in the open. Signature mechanic: **short, controlled stealth**.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Arcane**: faster cooldowns on weapon abilities | Works with every weapon |
| **Core passive** | **Ambush**: bonus damage on your first hit against an enemy that isn't targeting you | |
| **2nd trait** | **Darkvision**: see clearly in darkness, and nearby hidden or invisible enemies are revealed | |
| **Racial skill (signature)** | **Shadowmeld**: turn invisible, and enemies lose track of you. Your attack out of stealth deals bonus damage. Long cooldown. | **Safeguards (all ✅):** ① **hard cap of ~3s**, which nothing (milestones included) can extend · ② **breaks instantly** on attacking or taking damage · ③ **no interacting while hidden** (no looting, chests, NPCs or pickups). *Bosses are affected normally, within these limits.* |
| **Drawback** | **Frail**: lower max HP than other races | 💡 e.g. −8% (number not final) |
| **Milestone Lv 10** 💡 | Shadowmeld's cooldown is shorter | |
| **Milestone Lv 25** 💡 | New passive **Shadow Mark**: after an Ambush hit, that enemy takes extra damage from you for a few seconds | |
| **Milestone Lv 50** 💡 | Leaving Shadowmeld **resets the cooldown of one weapon ability** | Ties stealth to the weapon kit and the Arcane theme |
| **Non-combat perk** | **Shadow Broker**: access to secret black-market vendors selling unique cosmetics, dyes and rare consumables. **No power gear.** | Depends on the NPC and shop systems |
| **Look** | Pointed ears, dusky skin (ash grey, deep violet, midnight blue), white or silver hair, optional glowing eyes, **faint shadow wisps around the hands**. The first race with a visual effect. | |

*Light Sensitivity was deliberately not used, so it stays available for **Vampire**.*

### Vampire
**Rare · ✅ Decided 2026-12-10**
*Elegant predators who survive by attacking. They heal from the damage they deal, and other healing barely works on them. Signature mechanic: **lifesteal**.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Predatory**: a bonus to raw damage | More damage means more lifesteal |
| **Core passive (signature)** | **Bloodthirst**: heal for a small % of all damage you deal | Unlike Beastkin's Battle Hunger (heal on kills only) |
| **2nd trait** | **Creature of the Night**: a small damage and speed bonus at night and in dark places | Needs a day/night cycle ([[Design Questions]] Q20). Until then, dark places only. |
| **Racial skill** | **Blood Drain**: latch onto a nearby enemy for a couple of seconds, dealing damage and healing for much of it. Long cooldown. | The emergency heal |
| **Drawback** | **Blood-bound**: healing from potions, food and allies is weaker for you | 💡 e.g. −30% (number not final). Works everywhere, with no world dependency. |
| **Milestone Lv 10** 💡 | Blood Drain heals more | |
| **Milestone Lv 25** 💡 | New passive **Mist Step**: your dodge briefly turns you to mist, so you can pass through enemies | Slight overlap with Elf's dodge theme, accepted |
| **Milestone Lv 50** 💡 | **The Blood-bound drawback is halved**: you overcome the curse | |
| **Non-combat perk** | **Mesmerise**: special dialogue options with some NPCs, unlocking extra side-quests and lore. **Never better loot.** | Depends on the quest system |
| **Look** | Pale skin palettes, fangs, optional red eyes, elegant gothic clothing, and a **faint crimson mist when lifesteal heals you** | The effect also shows the mechanic working |

*🧪 **Playtest checks** (reviewed 2026-12-10, design kept as is): ① lifesteal from **area-of-effect** hits could make Vampire nearly unkillable when farming groups. 💡 Possible fix: weaker lifesteal from area hits, or a heal-per-second cap. ② Vampire may be the strongest Rare compared with Dark Elf (its drawback only bites when not attacking, and is halved at Lv 50). Watch this in testing.*

*Not used: Sunlight Weakness (needs a day/night cycle and could make Vampires avoid daytime zones). "Blood Drain" heals; "Mist Form" (an active escape) is still free.*

### Dragonkin
**Epic · ✅ Decided 2026-12-10**
*Descendants of dragons: mighty, scaled and tough, but heavy and slow. Their signature is a dramatic transformation into a draconic form. They glide on their wings outside combat.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Dragonblood**: a small bonus to both damage and max HP | |
| **Core passive** | **Dragon Scales**: a small flat damage reduction on every hit | Tough but slow (pairs with Heavy) |
| **2nd trait** | **Fire-blooded**: hits have a small chance to set enemies on fire (a little damage over time) | Kept small, since Dragonblood already adds damage |
| **Racial skill (transformation)** | **Draconic Ascension**: for ~10s, wings and scales flare, you gain damage and defence, and your weapon attacks burn. Weapon abilities still work. Long cooldown. | 💡 e.g. 2–3 min cooldown (number not final) |
| **Drawback** | **Heavy**: slightly slower movement, and your dodge recovers more slowly | The opposite of Elf |
| **Milestone Lv 10** 💡 | Ascension lasts longer | |
| **Milestone Lv 25** 💡 | **Dragon's Breath**: while transformed, press the racial button again to breathe a cone of fire | Still one racial button |
| **Milestone Lv 50** 💡 | The Heavy drawback **doesn't apply while transformed** | |
| **Non-combat perk** | **Glide**: glide down from heights on your wings, and take no fall damage | Not flying, so you can't skip terrain upward |
| **Look** | Scale patches, horns, a tail, **small folded wings** (they open for Glide and Ascension), slit eyes. Colour themes: ember red, gold, obsidian, jade, frost. A faint heat shimmer. **Wings and scales flare dramatically during Ascension.** | ✅ Wings and tail cosmetic only, with a normal hitbox (R13). |

### Wraith
**Epic · ✅ Decided 2026-12-11**
*A living people born with one foot in the spirit world. Wraiths bind the souls of their enemies, grip them with a deathly chill, and spend that stolen soul-strength to become fully spectral. A spirit can't be held for long, but it's easily pushed around. Signature mechanic: **gathering and spending soul charges**.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Origin** | **Living and spirit-touched, not undead** | They eat, heal and use potions normally. Celestial's Holy Light doesn't treat them as undead |
| **Stat tilt** | **Unbound**: stuns, slows, roots and knockdowns on you wear off faster | No race has this as a passive (Elf's Wind Step only clears slows when used) |
| **Core passive (signature)** | **Soulbind** *(working name)*: your hits mark **one enemy at a time** (a new target moves the mark). Damage you deal to it fills **soul charges**, and killing it gives one bonus charge. Charges have **no power while held**; they're spent by Wraith Form. | 💡 e.g. a cap of about 5 charges (number not final). Works against bosses (contribution is by damage, [[Decisions]] D5). Unlike Demonkin's Soul Harvest (a passive buff from kills) |
| **2nd trait** | **Grave Chill**: your marked enemy attacks and moves slightly slower | Bosses are affected less. Single-target only, unlike Demonkin's area effects. 💡 numbers not final |
| **Racial skill (transformation)** | **Wraith Form**: become fully spectral. Spends **all** soul charges when it starts, and each charge adds time. In form: **immune to slows, roots and stuns**, and **part of your damage ignores enemy defence**. Usable with 0 charges (shorter). Long cooldown. | 💡 e.g. about 4 s plus about 1 s per charge (numbers not final). Staggers and knockdowns still apply (Unbound shortens them), so being unstoppable stays Hero's (Heroic Stand). No other race ignores defence |
| **Drawback** | **Unanchored**: knockbacks and pushes move you further | Mirrors Unbound: you can't be held, but you're easily moved. 💡 numbers not final |
| **Milestone Lv 10** 💡 | **Deeper Well**: you can hold more soul charges | Longer Wraith Forms |
| **Milestone Lv 25** 💡 | **Grave Tide** *(working name)*: entering Wraith Form chills enemies near your marked target too (a small area) | |
| **Milestone Lv 50** 💡 | **Last Breath**: once every few minutes, a fatal hit leaves you at 1 HP and starts a short Wraith Form for free | No healing, just survival. 💡 cooldown not final |
| **Non-combat perk** | **Speaker for the Dead**: see and talk to wandering spirits, for hidden lore, ghost side-quests, titles and cosmetics. **Never power gear.** | Depends on the quest system. Vampire's Mesmerise works on the living; this works on the dead |
| **Look** | Ashen or pale-blue skin palettes, **soft teal-glowing eyes**, hair that drifts as if underwater, and edges that fray into pale mist when moving. **Soul charges show as small orbiting motes** (one per charge), with a faint thread to your marked enemy. **Wraith Form:** translucent and glowing teal, but **always clearly outlined**. | Teal is a colour no other race uses. Never harder to see than other races (that would be partial stealth). Normal hitbox (R13) |

*All exact numbers are subject to playtesting. Not used and still free: **Soul Leap** (the mark jumping to the nearest enemy on a kill; dropped) and **"Mist Form"**. "Soul Harvest" belongs to Demonkin.*

*🧪 **Playtest checks:** ① defence-ignore against heavily armoured bosses may need a cap · ② crowd-control stacking: Grave Chill and Grave Tide combined with Halfling's Dust in the Eyes in groups · ③ Last Breath plus healers could make Wraiths very hard to kill, so check its cooldown · ④ Unanchored near ledges: make sure maps don't punish it unfairly.*

### Celestial
**Legendary · ✅ Decided 2026-12-10** · mirrored with [[#Demonkin]]
*Radiant beings of holy light who protect rather than destroy. Their Halo aura shields everyone near them, and their Sanctuary is a moment of holy healing. They deal slightly less damage, except against undead and demons, where Holy Light makes up for it.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Divine**: a bonus to max HP and to all healing you *do* | |
| **Core passive (signature aura)** | **Halo**: you and nearby allies take slightly less damage. **Damage reduction only, no healing.** | Deliberately no regen, so **Vampire stays the race that heals constantly** |
| **2nd trait** | **Holy Light**: bonus damage against undead and demonic monsters | Gives Celestials favourite monsters to hunt |
| **Racial skill** | **Sanctuary**: a circle of holy light for a few seconds, where you and allies inside heal and take less damage. Long cooldown. | Celestial's only big healing, an occasional moment |
| **Drawback (heavier)** | **Gentle Hand**: you deal slightly less damage | 💡 **~−5%**, softened from −10% at your request (number not final). Doesn't shrink with level. |
| **Milestone Lv 10** 💡 | The Halo reaches further | |
| **Milestone Lv 25** 💡 | Sanctuary also removes harmful effects (debuffs) from those inside | |
| **Milestone Lv 50** 💡 | You and allies inside your Sanctuary take even less damage | Still no extra healing |
| **Non-combat perk** | **Lightbringer**: you softly glow, lighting up dark caves and dungeons for you and allies | |
| **Look** | Luminous skin (pearl, gold, soft silver), glowing eyes, a **floating halo**, **faint feathered wings of light**. The Halo aura shows as a soft golden ring on the ground. | Cosmetic wings, normal hitbox |

*🧪 **Playtest check:** damage reduction can **stack** in groups (Halo + Sanctuary + Dragon Scales + War Cry…). 💡 We may need a cap on total damage reduction so groups can't become nearly immune.*

### Demonkin
**Legendary · ✅ Decided 2026-12-10** · mirrored with [[#Celestial]]
*Infernal beings who hurt rather than protect. Their Dread aura makes nearby enemies easier to kill for everyone, their Hellgate burns and weakens foes, and each kill feeds them. They hit harder, but they're easier to hurt.*

| Part | ✅ Decision | Mirrors Celestial's… |
|---|---|---|
| **Stat tilt** | **Infernal**: a bonus to damage and to all damage-over-time effects (burns, bleeds, poisons) | Divine |
| **Core passive (signature aura)** | **Dread**: nearby enemies take slightly more damage from everyone. No direct damage of its own (not free area damage). | Halo |
| **2nd trait** | **Soul Harvest**: each kill gives a small damage buff that stacks a few times, then fades | Holy Light |
| **Racial skill** | **Hellgate**: a circle of hellfire for a few seconds, where enemies inside burn and deal less damage. Long cooldown. | Sanctuary |
| **Drawback (heavier)** | **Reckless**: you take slightly more damage | Gentle Hand. 💡 **~+5%**, the same size as Gentle Hand (number not final) |
| **Milestone Lv 10** 💡 | The Dread aura reaches further | Halo reaches further |
| **Milestone Lv 25** 💡 | Hellgate also removes enemies' buffs | Sanctuary removes debuffs |
| **Milestone Lv 50** 💡 | Enemies inside your Hellgate take even more damage | Allies in Sanctuary take less |
| **Non-combat perk** | **Intimidating**: monsters well below your level flee instead of attacking | Lightbringer |
| **Look** | Horns, skin with **glowing ember cracks** (crimson, charcoal, deep violet), glowing eyes, a tail, **faint wings of smoke and embers**. The Dread aura shows as a **dark red ring** on the ground. | Radiant look. Cosmetic wings, normal hitbox. |

*🧪 **Playtest check:** "takes more damage" effects can **stack** in groups (Dread + Hellgate Lv 50 + Dark Elf's Shadow Mark…), mirroring the damage-reduction stacking concern. 💡 We may need a cap on total vulnerability.*

### Hero
**Mythical · ✅ Decided 2026-12-10**
*The rarest roll in FRONTIER: an ordinary-looking person destined for greatness. Heroes grow stronger against great foes and weaker against easy ones. They're built to slay bosses, not to farm faster. Signature mechanic: **Rise to the Challenge**.*

| Part | ✅ Decision | Notes |
|---|---|---|
| **Stat tilt** | **Champion**: a balanced bonus to HP, damage and defence | Works with any weapon and role |
| **Core passive (signature)** | **Rise to the Challenge**: bonus damage and defence against **bosses, elites and higher-level monsters** | One-of-a-kind. Doesn't speed up easy farming. |
| **2nd trait** | **Undaunted**: take less damage when surrounded by several enemies | |
| **Racial skill** | **Heroic Stand**: for ~6s you can't be staggered or knocked down and deal more damage, and nearby allies get a smaller share. Long cooldown. | |
| **Drawback** | **Burden of Destiny**: deal less damage to monsters **far below your level** | The mirror of the signature. Stops paid rerolls from buying faster grinding. |
| **Milestone Lv 10** 💡 | Heroic Stand lasts longer | |
| **Milestone Lv 25** 💡 | New passive **Second Wind**: a burst of healing when you drop below 25% HP, long cooldown | A one-off burst, so it doesn't compete with Vampire's constant lifesteal |
| **Milestone Lv 50** 💡 | **Two perks** (your choice): ① the Burden of Destiny drawback is **halved**, and ② Rise to the Challenge gets **stronger against bosses** | Hero is the only race with two Lv 50 perks, which fits the Mythical tier |
| **Non-combat perk** | **Heroic Quests**: an exclusive chain of Hero side-quests and story moments. Rewards are lore, titles and cosmetics, **never power gear**. | Depends on the quest system |
| **Look** | Looks like an ordinary person (wide customisation like Human), optional golden eyes, and a **brief golden glint** only when Rise to the Challenge kicks in | Understated "chosen one" |

**Prestige extras (no power):**
- ✅ **Server-wide announcement** when someone rolls Hero ("A Hero has been born!"). On the roller's server only at first ([[Decisions]] D14).
- ✅ **NPC recognition**: some NPCs greet and react to you as "the Hero".
- 🟡 **Unique name colour**: *maybe*. It depends on how names, titles and any leaderboards are shown ([[Design Questions]] Q21).
- ❌ No constant signature visual effect (the golden glint only shows the mechanic working).

*🧪 **Playtest check:** Hero has the most boss-focused power (signature + Lv 50 boost + Heroic Stand). Watch boss balance and the boss contribution share, so Heroes don't trivialise bosses for everyone else.*

## To do
- [x] Decide the race benefit framework (R1–R4) (2026-12-10)
- [x] Decide each race's identity (R5): all 12 done 2026-12-10; Wraith (13th) done 2026-12-11
- [x] Decide the general rules R13 (same hitbox) and R14 (no race affects loot) (2026-12-10)
- [ ] Tune all 💡 numbers in playtesting, and run the 🧪 playtest checks
- [x] Reroll odds (R6) (2026-12-10)
- [x] Reroll economy structure (R7–R9) (2026-12-10)
- [ ] Later: reroll numbers (final pity N/M, reroll levels, login frequency, Robux prices, bundles). Development placeholders N = 125, M = 500 set 2026-12-11 (D13).
- [x] Rarity colours (R10) (2026-12-11, D12)
- [ ] Later: Signature tiers (R11)
