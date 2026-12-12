---
type: system
status: done
tags: [system, phase-1]
---
# 💾 Player Data & Saving

Back to: [[Systems Index|Systems]] · [[00 Start Here]] · Related: [[Roadmap]] · [[Races & Character Creation]] · [[Design Questions]]

## What it does
Makes everything about a player **survive leaving and rejoining**: their characters, races, rerolls, levels, items and gear. Every later system saves into this one, so it's built first (Phase 1).

---

## Confirmed architecture ✅ (decided 2026-12-10, [[Decisions]] D11)
- **One save per Roblox account**, stored under the key `User_<UserId>`.
- The save is split into **account-wide info** and a **list of characters**.
- **Each character has its own** race, rerolls, pity counter, level, XP, inventory and equipment.
- **Rerolls and pity are per character**, not shared.
- **Every new character gets its own free reroll.**
- **Players start with 1 character slot.** More slots can be added in a future phase.
- The rest of the game asks for "the character being played right now" and never has to deal with the list.

❓ **Still open (not decided):** how many slots players can eventually have · how extra slots are unlocked (levelling, quests, purchase) · whether any rewards are shared account-wide (e.g. titles, cosmetics). See [[Design Questions]] Q22.

### Save shape
```
User_<UserId>
├── version            which save format this is (for upgrades)
├── createdAt, lastPlayed
├── slotsUnlocked      1 for now
├── activeCharacter    which character is being played
└── characters         a list (empty until the player creates one in Phase 2)
    └── [1]
        ├── id, createdAt
        ├── race           empty until rolled (Phase 2)
        ├── rerolls        Phase 2 gives the free one at creation
        ├── pity           rollsSinceRare, rollsSinceEpic
        ├── level, xp      1 and 0
        ├── inventory      empty
        └── equipment      Weapon, Helmet, Chest, Legs, Accessory1, Accessory2 (all empty)
```
*Fields for later phases (e.g. a purchase history in Phase 8) are added when needed, through save versions.*

---

## Failure scenarios
✅ *All three are approved decisions.*
*Each case is a **separate** approved decision with its own behaviour **and its own message**. They're kept apart on purpose. All three messages are copied exactly from [[DataSettings]] (checked in Studio on 2026-12-10, place version 11).*

| Case | Message the player sees | In the game? |
|---|---|---|
| 1. Initial load failure | "We couldn't load your save. Your progress is safe. Please try rejoining." | ✅ Yes |
| 2. Locked by another server at join | "Your save is still open on another server. Please wait a minute and try rejoining." | ✅ Yes, since place version 11 (`LOCKED_MESSAGE`) |
| 3. Lock lost during play | "Your save was opened somewhere else, so this session was closed to protect your progress. Please try rejoining." | ✅ Yes |

### 1. Initial save loading failure ([[Decisions]] TD10)
- **When:** loading the save at join still fails after every retry (5 attempts, about 16–19 s).
- **What happens:** the player is **kept out of the game** and sees exactly:
  > **"We couldn't load your save. Your progress is safe. Please try rejoining."** (`LOAD_FAILED_MESSAGE`)
- **No temporary playable data, no character creation, and nothing is ever saved** for that session, so existing data can't be overwritten.
- **Tested:** D14 (removed after 18.9 s, existing save untouched) and U3 (loading text shown, then this exact message). See [[Tests - Phase 1 Component 3]] and [[Tests - Phase 1 Component 4]]. Re-tested after the TD11 change: X1, kept out after 17.5 s with this message unchanged ([[Tests - TD11 Locked Message]]).

### 2. Save locked by another server during initial loading ([[Decisions]] TD11)
- **When:** at join, the save is still checked out by another server (a lock less than 600 s old).
- **What happens:** we **wait and check again every 5 s for up to 30 s** (normally the old server finishes its leave-save within seconds). If it's still locked, the player is **kept out of the game** and sees exactly:
  > **"Your save is still open on another server. Please wait a minute and try rejoining."** ✅ *(approved 2026-12-10)*
- Like case 1: **no temporary playable data, no character creation, and nothing is saved** for that session. The other server's lock and the save are left untouched.
- ✅ **Implemented 2026-12-10** (place version 11): DataSettings has `LOCKED_MESSAGE`, and DataService uses it **only** when the initial load result is `Locked`. Every other load failure still uses the case 1 message.
- **History:** the Phase 1 plan ([[Decisions]] TD8) contained two wordings for this case: an early draft ("your save is still open on another server, please rejoin in a minute", see §3 below) and "the same applies" (the case 1 message), which Claude had proposed "since that's the same risk". The case 1 message was built. On 2026-12-10 the user chose a separate message, the one above.
- A lock **older than 600 s** counts as abandoned (a crashed server) and is taken over normally. That isn't a failure.
- **Tested:** S5a/S5b (`Locked`, no data handed out, other lock untouched), S6 (expired lock taken over), and a full join test (kept out after about 28–30 s with the case 1 message, which was the expected behaviour at the time; exact timing unrecorded). **New message tested 2026-12-10:** X2, kept out after 34.5 s with exactly this message, save untouched, other lock kept. Also X4: a lock that expires during the wait is taken over. See [[Tests - TD11 Locked Message]].

### 3. Session lock lost during gameplay ([[Decisions]] TD12)
- **When:** the player is already playing, and a save finds that another server has taken over their save's lock.
- **What happens:** this server **stops saving that player immediately and never writes again**, so it can't overwrite newer data. The session is closed with exactly:
  > **"Your save was opened somewhere else, so this session was closed to protect your progress. Please try rejoining."** (`LOCK_LOST_MESSAGE`, wording approved 2026-12-10)
- **Tested:** D11 (save refused `LockLost`, player removed, the other server's lock kept, value 99 never written), S7a/S7b. Re-tested after the TD11 change: X3 and X3b, message unchanged and 99 never written, even by the shutdown save ([[Tests - TD11 Locked Message]]).

### Related cases (not failures of the three above)
- **Save fails during play** (storage down): the player **keeps playing**, the last good save is kept, and the next save catches up (D10). Part of the approved plan (§3 Retries).
- **Corrupt save, or made by a newer game version:** the save is left untouched, the lock is released, and the player is kept out with the case 1 message (C9–C11 for the checks).
- **Player leaves while still loading:** the lock is released and nothing is changed (D3).
- **Final save fails or is refused when leaving:** the last good save is kept and the lock is released anyway, so the player can rejoin straight away ([[Bugs]] L1, fixed 2026-12-10). If storage is down, the release fails too and the lock expires after 10 minutes.
- **Crash while upgrading a save:** handled like a corrupt save: lock released, case 1 message, save untouched ([[Bugs]] L2, fixed 2026-12-10). Tests: [[Tests - L1 L2 Review Fixes]].

---

## Phase 1 implementation plan ✅ (approved 2026-12-10, [[Decisions]] TD8)
*Kept as the approved plan. Notes in* ✏️ *mark where the build differs from or updates the plan text.*

### 1. Scripts
| Where | Script | Job |
|---|---|---|
| ServerScriptService › Server › **Data** (new folder, server only) | `DataSettings` | Settings: save name, autosave interval (💡 180 s), lock expiry (💡 ~10 min), retry counts |
| | `SaveTemplate` | What a new save and a new character look like, plus the current save version |
| | `SaveMigrations` | The list of upgrade steps for old saves |
| | `SaveStore` | The only script that talks to Roblox's DataStores: loading, saving, retries, session lock |
| ServerScriptService › Server › Services | `DataService` | The manager: load on join, save on leave, autosave, shutdown save. Gives other systems "this player's save" and "their current character" |
| | `DataDebugService` | Test tools that **only work in Studio**. ✏️ *Replaced in Component 5 ([[Decisions]] TD16): instead of a service that runs on every server, the tools are Studio-only DataService test hooks plus `PlayerDataDebug` and the saved suite in ServerStorage. See [[Test Suite]].* |
| Player attribute | `DataStatus` | Set by DataService: "Loading" → "Ready". *(Changed 2026-12-10: an attribute instead of a Net RemoteEvent, same job with less code.)* |
| StarterPlayerScripts › Client › Controllers | `DataController` | Receives `DataStatus`. Prints it in Phase 1; Phase 2 turns it into the loading screen. ✏️ *As built (Component 4): it already shows a plain "Loading your save..." screen until Ready.* ✏️ *2026-12-11: **removed**; the [[Loading Screen]] (`ReplicatedFirst.LoadingScreen`) now watches `DataStatus` instead (R-D2). Note archived: [[DataController]].* |

- The save code lives in **ServerScriptService** because players can't see or change anything there.
- **No message lets a player change their own save.** Only the server changes saves.
- 💡 Remove the Phase 0 `ReadyCheck` test once `DataController` replaces it. ✏️ *Done in Component 4 (2026-12-10). History: [[ReadyCheck]] (archived).*

### 2. Saving and loading
1. **Join:** status "loading" → `SaveStore` reads the save **and** places our session lock in one step (`UpdateAsync`) → no save yet means a new one is made from the template → old saves are upgraded → missing fields are filled from the template → the save is kept in the server's memory → status "ready".
2. **Playing:** systems change the **in-memory copy only**. Nothing is saved on every change.
3. **Autosave:** every 💡 180 s, with a random start offset per player so servers don't all save at once. This also renews the lock.
4. **Leave:** a final save that also **releases the lock**, then the copy is removed from memory.
5. **Server shutdown:** `BindToClose` saves every player at once before the server closes.
- Every save passes `{UserId}` along so Roblox's automatic data deletion can find it.

### 3. Protection
- **Session lock:** a "checked out by server X at time T" note on the save. Other servers won't load it while it's checked out.
  - If it's still locked when a player joins, we retry for 💡 ~30 s (normally the old server finishes within seconds), then show "your save is still open on another server, please rejoin in a minute." ✏️ *Replaced: the approved message for this case is now "Your save is still open on another server. Please wait a minute and try rejoining." (2026-12-10). See Failure scenarios → 2 above.*
  - A lock that hasn't been renewed for 💡 ~10 min is treated as abandoned (crashed server) and can be taken.
  - If this server finds its lock was taken over, it **stops saving** that player and asks them to rejoin. ✏️ *See Failure scenarios → 3 for the exact message.*
- **Retries:** failed requests retry with growing waits (about 1 s, 2 s, 4 s… plus a little randomness), up to a limit.
- **Never save a save that failed to load.** This is the most important rule: it stops a blank save from overwriting a real one.
- **Newer-version guard:** an old server (from before an update) never saves over a save made by a newer version.
- **Sanity check before writing:** the save must have the right shape. Warn if it ever gets large.
- **Roblox's backups:** Roblox keeps older versions of every save, so a broken save can be restored in Creator Hub › Data Stores Manager.
- ✅ **If loading still fails after all retries (decided 2026-12-10): the player is kept out of the game.**
  - They see exactly: **"We couldn't load your save. Your progress is safe. Please try rejoining."**
  - **No temporary playable data, no character creation, and nothing is ever saved** for that session, so existing data can't be overwritten.
  - *Protecting player progress takes priority over letting a player in.*
  - The same applies when the save is still locked by another server after the wait. ✏️ *No longer true: since 2026-12-10 a locked save has its own message. See Failure scenarios → 2.*

### 4. Save versions and updates
- Every save stores a **version** number, and `SaveTemplate` holds the current one.
- **Adding a field:** fill it in from the template automatically on load. No migration step needed.
- **Renaming, moving or restructuring:** add a **migration step** ("version 1 → 2: do this"). Old saves run every step in order on load.
- **Rules:** never rename or remove a field without a migration · never reuse an old name for a new meaning · test every migration on a fake old save first.

### 5. Testing in Studio
In Studio, saves go to a **separate test save store** (`PlayerData_Studio`), so tests can never touch real players' saves.
✏️ *Built in Component 5 (2026-12-11): the saved suite plus a written manual checklist, see [[Test Suite]] and [[Tests - Phase 1 Component 5]]. Coverage: T1–T8, T10 and T12 ✅ · T9 partly (no real upgrade step exists yet; filling missing fields and refusing a missing step are tested) · T11 partly (the 2nd-character refusal is tested, a 2nd test character isn't). T2 also by R8, T4 by D13, T12 by U4. (Not the same as the decision labels TD1–TD16.)*

| # | Test | Passes when |
|---|---|---|
| T1 | New player | A new save is created and the status is "ready" |
| T2 | Persistence | Create a test character, set level 5 and add a test item, stop and Play again: all still there |
| T3 | Autosave | With a short test interval, "autosaved" prints repeatedly |
| T4 | Shutdown | Stopping the playtest saves |
| T5 | Load failure | A forced load failure shows the "couldn't load your save" message, the player can't enter or create a character, and the real save is untouched |
| T6 | Save failure | Forced save failures retry, then succeed, and nothing is lost |
| T7 | Session lock | A fake lock from "another server" blocks loading; a fake *expired* lock doesn't |
| T8 | Lost lock | When another server "steals" the lock, this server stops saving |
| T9 | Migration | A fake old-version save loads and is upgraded correctly |
| T10 | Newer version | A fake newer-version save is never overwritten |
| T11 | Slots | Making a 2nd character is refused (1 slot); a 2nd character added for testing saves and loads too |
| T12 | No cheating | No message lets the client change its save |

### 6. What you need to do
1. **Before building:** in Studio, go to *Home › Game Settings › Security* and turn on **Enable Studio Access to API Services**. Without it, saving can't work in Studio. ✏️ *Done 2026-12-10.*
2. Approve this plan. ✏️ *Done 2026-12-10.*
3. During testing, watch the **Output** window and tell me anything unexpected.
4. *Later (Phase 8, not now):* register `User_{UserId}` in *Creator Hub › Data Stores Manager › RTBF Deletion* so Roblox can delete a player's data automatically when they ask. This is a beta feature.

---

## Build status
| Component | What was built | Tests | Place version |
|---|---|---|---|
| ✅ 1 (2026-12-10) | [[TableUtil]] · [[DataSettings]] · [[SaveTemplate]] · [[SaveMigrations]] | 14/14 → [[Tests - Phase 1 Component 1]] | 5 |
| ✅ 2 (2026-12-10) | [[SaveStore]] (+ Bug #2 fix) | 19/19 SaveStore, 18/18 bad-data, 15/15 Component 1 → [[Tests - Phase 1 Component 2]] | 7 |
| ✅ 3 (2026-12-10) | [[DataService]] + [[SpawnService]] | 33/33 over 5 playtest sessions, plus Component 1 regression 14/14 → [[Tests - Phase 1 Component 3]] | 8 (9 after test-data cleanup) |
| ✅ 4 (2026-12-10) | `DataStatus` player attribute + [[DataController]] loading text. ReadyCheck and `ClientReady` removed. | U1–U5 + regression R0–R8 → [[Tests - Phase 1 Component 4]] | 10 |
| ✅ TD11 change (2026-12-10) | `LOCKED_MESSAGE` in [[DataSettings]], used by [[DataService]] for the `Locked` result only | X0–X4 + regression → [[Tests - TD11 Locked Message]] | 11 |
| ✅ L1–L2 fixes (2026-12-10, [[Decisions]] TD15) | [[DataService]]: lock released after a failed final save; upgrade crash caught; Studio-only `simulateUpgradeCrash` | L1a–d, L2a–b + regression → [[Tests - L1 L2 Review Fixes]] | 12 |
| ✅ 5 (2026-12-11, [[Decisions]] TD16) | Saved test suite ([[Test Suite]]): runner, 24 unit + 28 integration tests, `PlayerDataDebug`; DataService test hooks `captureKicks` and `setLockWaitTime` | Suite 52/52 · manual checklist C15/S15, R8, D13, D15, E1, U1–U4 · two-server L5c → [[Tests - Phase 1 Component 5]] | 16 |

- ✅ **Approved 2026-12-10:** the wording of `LOCK_LOST_MESSAGE` (shown if another server takes over a save mid-game): "Your save was opened somewhere else, so this session was closed to protect your progress. Please try rejoining."
- How the scripts connect: [[Architecture]].

## Limitations and future dependencies
- **Limitations:** [[Bugs]] → Known limitations L3, L4, L7–L9, L11 (L1, L2 and L10 resolved 2026-12-10; L5 and L6 resolved 2026-12-11). At closure ([[Decisions]] TD18): L11 accepted, with a live-server check planned before broader release; L7 deferred.
- **Later phases will need:**
  - Phase 2: character creation calls `DataService.createCharacter`; race rolls must call `saveNow` after rare results. The placeholder loading screen is already replaced by the [[Loading Screen]] (closed 2026-12-12); the main menu replaces SpawnService's "spawn straight away".
  - Any new save field: add it to [[SaveTemplate]]. Renames need a version bump plus a [[SaveMigrations]] step.
  - More character slots: ❓ open ([[Design Questions]] Q22).
  - Phase 8: register for automatic data deletion (L9).

## To do
- [x] Approve the Phase 1 plan (2026-12-10)
- [x] Decide what happens when loading fails (2026-12-10)
- [x] Turn on Studio Access to API Services (2026-12-10)
- [x] Build Phase 1 Components 1–5 (Component 5 done 2026-12-11, place version 16)
- [x] Pass tests T1–T12 (the saved suite + manual checklist, 2026-12-11; T9 and T11 partly, see §5)
- [x] Session locking across two real servers (L5c, 2026-12-11)
- [x] Component 5 Completion Review (2026-12-11, PASS WITH CONDITIONS; approved fixes applied and tested, [[Decisions]] TD17, place version 17)
- [x] The user's approval to close Phase 1 (2026-12-11, [[Decisions]] TD18). **Phase 1 is complete.**
- [x] Decide on, build and test review fixes L1–L2 (2026-12-10, place version 12)
- [x] Build and test the separate locked-save message (L10) (2026-12-10, place version 11)

## Sources
- Roblox: [Best practices for data stores](https://create.roblox.com/docs/cloud-services/data-stores/best-practices) · [Player data & purchasing sample](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing) (session locking, autosave 180 s) · [Error codes & limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits) (4 MB per save) · [Right to be forgotten](https://create.roblox.com/docs/cloud-services/data-stores/right-to-be-forgotten)

## Known bugs
*Log them in [[Bugs]].*
