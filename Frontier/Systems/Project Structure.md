---
type: system
status: done
tags: [system, phase-0]
---
# 🏗️ Project Structure & Conventions (Phase 0)

Back to: [[Systems Index|Systems]] · [[00 Start Here]] · Related: [[Design Questions]]

> **Status: ✅ Built and tested 2026-12-10** (saved as place version 4).
> ✅ = confirmed · 💡 = Claude's suggestion · ❓ = needs your decision

## What it does
Phase 0 adds no gameplay. It sets the **rules and folders** every later system follows: where scripts go, how they talk to each other, and how they're named.
**Why first:** FRONTIER will end up with hundreds of scripts. If each one is put together differently, the game gets hard to change and easy to break. If they all follow one pattern, adding the 50th monster or the 200th item is routine.

---

## 1. Big choices (✅ decided 2026-12-10)

### A. Server Authority mode
Roblox has a newer setting where **the server runs the real game**. Your computer only *predicts* what happens, so the game still feels instant, and the server corrects it if needed.
- **Pros:** blocks speed hacks, fly hacks and teleport hacks out of the box, which matters a lot for an MMO with farming and loot. Combat feels responsive. Roblox recommends it for combat games.
- **Cons:** it's newer, and gameplay code must follow stricter rules (combat logic goes in special "simulation" modules that run on both server and client). Roblox Tools aren't fully supported, so weapons will be models welded to the character instead (we'd likely do that anyway).
- **Why decide now:** it changes how combat, movement and abilities are written. Switching later would mean rewriting them.
- ✅ **ON from day one.** I write the tricky parts and explain them. You'd need to flip one setting in Studio yourself (Workspace → AuthorityMode → Server), because scripts aren't allowed to change it.

### B. Where the code lives
- **Option 1, inside Studio only:** I write scripts straight into Studio through the connection we set up. Studio's own version history is the backup, and each script is documented in Obsidian.
- **Option 2, files on your PC, synced into Studio (a tool called Rojo + Git):** the professional setup, with full history of every change and easy undo. But it means extra tools to install and learn.
- ✅ **Option 1: inside Studio only.** It's simpler while you learn. We can move to Option 2 later without rewriting anything.

---

## 2. Folder layout in Studio ✅
```
ReplicatedStorage            ← seen by server AND players
└─ Shared
   ├─ Config                 ← game-wide numbers (max level, XP curve…)
   ├─ Data                   ← content definitions: Items, Abilities, Monsters (Phase 2+)
   ├─ Simulation             ← combat/movement logic run on both sides (if Server Authority)
   ├─ Inputs                 ← InputContexts / InputActions (keyboard, controller, mobile)
   ├─ Util                   ← small shared helpers
   └─ Net                    ← one module that creates and hands out all RemoteEvents

ServerScriptService          ← server only, players can't see it
└─ Server
   ├─ Main (Script)          ← the ONLY server script: starts every Service
   └─ Services               ← DataService, StatsService, InventoryService, CombatService…

ServerStorage                ← server-only assets
└─ Monsters, LootTables, BossArenas…

StarterPlayer.StarterPlayerScripts
└─ Client
   ├─ Main (LocalScript)     ← the ONLY client script: starts every Controller
   └─ Controllers            ← UIController, CameraController, AbilityBarController…

StarterGui                   ← screen UI (HUD, inventory, equipment)
```

## 3. How the code is organised ✅
- **Services (server) and Controllers (client).** Each system is one **ModuleScript** that does one job, e.g. `DataService` saves and loads and `StatsService` handles XP and levels.
- **One starter script per side** (`Main`) loads every Service or Controller in a set order. *Why:* one place to see what runs, no guessing which script starts first, and no "it works sometimes" timing bugs.
- **Data is separate from logic.** Items, abilities, monsters and loot tables are **lists of data**, not code. Adding a new sword means adding an entry, not new scripts. (This is how per-item abilities and Signature abilities stay manageable.)
- **The server is the boss.** Players' computers can *ask* ("equip this sword"). The server *checks* (do they own it? are they high enough level?) and only then does it. Never trust the client.
- **All network messages are made in one place** (`Net`), so we always know every way the client can talk to the server.

## 4. Naming rules ✅
| Thing | Style | Example |
|---|---|---|
| Modules, scripts, folders | PascalCase | `InventoryService` |
| Variables, functions | camelCase | `maxHealth`, `getLevel()` |
| Constants | UPPER_SNAKE | `MAX_LEVEL` |
| Item / monster / ability IDs | lower_snake strings | `"wolf_fang_sword"` |
| Remote events | Verb + Noun | `RequestEquip`, `LootDropped` |
| Save data keys | `User_<UserId>` | `User_123456` (✅ Roblox's recommended format, so player data can be deleted automatically if a player asks) |

## 5. Code style ✅
- Each script starts with a **header comment**: what it does, what it depends on, and its matching Obsidian note.
- **Beginner-friendly comments** that explain *why*, not just *what*.
- **Typed Luau** (`--!strict`), so Studio catches mistakes like typos before you even press Play.
- Small functions with clear names. No copy-pasted code.

## 6. Documentation rule ✅ (from the vault rules)
- Every system → a note in `Systems/`. Every script → a note in `Scripts/`.
- Every session → update [[Changelog]], [[Bugs]] and [[00 Start Here]].
- ✏️ *Since 2026-12-10:* every finished component also gets a test record in `Testing/` and updates [[Architecture]] and [[Decisions]] (see [[Development Rules]] step 8).

---

## 7. What Phase 0 was planned to build (✅ approved and built 2026-12-10)
1. Workspace settings: **you** set Workspace → AuthorityMode → Server (this also turns on StreamingEnabled and the other settings it needs). I check them afterwards.
2. Create the folder layout above.
3. `Main` scripts for the server and the client that load Services and Controllers.
4. `Net` and `Config` modules.
5. A tiny **test Service and Controller** that print "Server ready" / "Client ready". *Why:* proves the structure works before real systems go in.
6. Playtest in Studio, check the Output window, then save.
7. Notes in `Scripts/` for each script.

**Done when:** pressing Play shows both "ready" messages with no errors, and every script has an Obsidian note.

## To do
- [x] Decide A (Server Authority: ON) and B (inside Studio only)
- [x] Approve the folder layout, naming rules and code style
- [x] Build Phase 0 (2026-12-10)

## Build notes (what actually got built)
- **Added a shared [[Loader]] module** (`Shared.Util.Loader`). Both Main scripts were going to contain identical code, which breaks our no-copy-paste rule, so that code lives in one place. (Small implementation detail, not a design change.)
- Scripts: [[Server Main]], [[Client Main]], [[Loader]], [[Net]], [[Config]], [[ReadyCheck]].
- Workspace checked: AuthorityMode = Server ✅ and StreamingEnabled = true ✅. Scripts can't read the other 4 settings, but Roblox turns them on automatically along with AuthorityMode.
- Empty folders are ready for later phases: `Shared/Data`, `Shared/Simulation`, `Shared/Inputs`, `ServerStorage/Monsters`, `LootTables`, `BossArenas`.
- Playtest Output matched what we expected (see [[ReadyCheck]], now archived, and [[Tests - Phase 0 Project Setup]]).
- ✏️ *2026-12-10 (Phase 1 Component 4):* the ReadyCheck test scripts were deleted from Studio, and their note moved to the Archive.

## Sources
- Roblox: Server authority model: https://create.roblox.com/docs/projects/server-authority
- Roblox: Input Action System: https://create.roblox.com/docs/input/input-action-system
- Roblox: Data store keys with user IDs (right to be forgotten): https://create.roblox.com/docs/cloud-services/data-stores/right-to-be-forgotten
