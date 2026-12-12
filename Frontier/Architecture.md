# 🧩 Technical Architecture

Back to: [[00 Start Here]] · Related: [[Project Structure]] (folders, naming, code style) · [[Scripts Index|Scripts]] · [[Systems Index|Systems]] · [[Decisions]]

**How FRONTIER's code fits together right now.** Folder rules, naming and code style live in [[Project Structure]] and aren't repeated here. Each script's details are in its own note.
*Last checked against Studio: 2026-12-11, place version 17 (version 16 plus the Completion Review fixes: test code and comments only), read-only.*

## Big rules ✅
- **Server Authority is ON** ([[Decisions]] TD1). The server runs the real game.
- **Code lives in Studio only** ([[Decisions]] TD2).
- **The server is the boss.** Clients can ask, and the server checks. Nothing a client sends is trusted.
- **One Main script per side** starts everything through [[Loader]]: `Init` runs for every module first, then each module's `Start` runs in its own thread.

## What runs today
```
SERVER  (ServerScriptService.Server)
Main ── Loader ──► Services/
                    ├─ DataService ──► Data/SaveStore ──► Roblox DataStore
                    │      │              ├─ DataSettings
                    │      │              └─ SaveTemplate
                    │      ├─ Data/SaveMigrations ──► SaveTemplate, Shared/Util/TableUtil
                    │      ├─ Data/DataSettings, Data/SaveTemplate
                    │      └─ Shared/Config
                    └─ SpawnService ──► DataService

CLIENT
ReplicatedFirst.LoadingScreen   (runs first; the loading screen only; TD22 exception)
                    └─ waits for game.Loaded and the player's DataStatus = "Ready", then hands over
StarterPlayerScripts.Client: Main ── Loader ──► Controllers/   (none yet; DataController removed 2026-12-11)

SHARED  (ReplicatedStorage.Shared)
Config · Net (no remotes yet) · Util/Loader · Util/TableUtil
```
*Arrows mean "requires" (uses). Checked with a Studio script search on 2026-12-10.*

| Rule | Why |
|---|---|
| **In the game, only DataService uses SaveStore**, and only SaveStore touches DataStores. Studio-only test and debug tools in `ServerStorage` may also use SaveStore, for checks ([[Decisions]] TD16, the D12 exception). | One door into player data (tests D12, C15/S15). |
| **Other systems get player data only from DataService** (`getSave`, `getActiveCharacter`…). | Saving stays safe and in one place. |
| **Only DataSettings contains the real store name `PlayerData`.** | Studio can't reach real saves by accident (test C15). |

## How the server and players talk
| Channel | Direction | Used for | Trust |
|---|---|---|---|
| `Net` RemoteEvents | none yet | Phase 2 adds the first ones (e.g. race rolls). The Phase 0 `ClientReady` remote was removed 2026-12-10. | Every future remote must be checked by the server ([[Decisions]] TD7: the roblox-dev security checklist may be used as a reference). |
| Player attribute `DataStatus` | server → client | `"Loading"` → `"Ready"` | The server never reads it back, so a client changing it changes nothing (test U4). |
| Kick message | server → client | Three separate messages: load failed, save locked at join, lock lost during play ([[Player Data]] → Failure scenarios). | — |

## Player data flow (summary)
Full details in [[Player Data]].
1. **Join:** DataService sets `DataStatus = "Loading"`. SaveStore loads the save and places the session lock in one step, then SaveMigrations upgrades it. The player is marked `Ready`, and SpawnService spawns the avatar.
2. **Playing:** changes stay in memory. Autosave runs every 180 s, staggered.
3. **Leave:** a final save releases the lock.
4. **Shutdown:** `BindToClose` saves everyone.
5. **Failures:** three separate cases, see [[Player Data#Failure scenarios]].

## Studio-only parts (never in the live game)
- `ServerStorage.DataTestBridge`, created by DataService `Init` in Studio only, so test code can reach the live DataService. Its test switches: `simulateUpgradeCrash` (since v12), `captureKicks` and `setLockWaitTime` (since v16), each guarded three ways. All start off.
- SaveStore test tools: `simulateFailures`, `peek`, `fakeOtherServerLock`, `deleteTestSave`.
- The `PlayerData_Studio` store ([[Decisions]] TD9).
- **The saved test suite and debug helper** (Component 5, details in [[Test Suite]]):
```
ServerStorage
  UnitTest
    RunUnitTest ──► SaveStore (safety check only)
    Cases/          unit tests ──► the Data modules, TableUtil
    Integration/
      SaveStore_Integration    ──► SaveStore
      SaveSnapshot_Integration ──► Helpers/SaveSnapshot ──► SaveStore
      DataService_Integration  ──► DataTestBridge (live DataService), SaveStore, Helpers/SaveSnapshot
    Helpers/SaveSnapshot ──► SaveStore, DataSettings   (backs up / restores the Studio save, F1)
  DevTools
    PlayerDataDebug ──► DataTestBridge, SaveStore
ServerScriptService
  UnitTestRunner (disabled) ──► RunUnitTest
```
- None of these are required by game code, and nothing in ServerStorage runs by itself.

## Approved for Phase 2, not built yet ([[Decisions]] TD19, TD20)
- **Owners write, others ask.** `RaceService` (a new Service) owns each character's `race`, `rerolls` and `pity`. Later phases add one owner per part of the save. Other systems still *read* through `getSave` / `getActiveCharacter`, but never write to fields they don't own, and never keep a save table for later.
- **One safe way to change a character:** `DataService.updateCharacter(player, change)` copies the active character, runs `change` on the copy (it must never yield), checks the copy with SaveTemplate's character rules, and keeps it only if it passes. Otherwise nothing changes and the reason is returned. *Why:* a single bad value would make every later save "Invalid" and silently lose the session.
- **Display values reach the client as player attributes** (race, rerolls, pity counts), set by the owner after a successful change and never read back by the server.
- **Movement:** no custom movement in Phase 2. CCL is preferred if it passes a separate test before Phase 3; the standard Humanoid is the fallback. Today `StarterPlayer.LuaCharacterController` is `Default` (checked read-only 2026-12-11).
- Component plans: [[Phase 2 Plan]].

## Empty folders waiting for later phases
`Shared/Data`, `Shared/Simulation`, `Shared/Inputs`, `ServerStorage/Monsters`, `LootTables`, `BossArenas` (from [[Project Structure]]).

## Keeping this note accurate
Update it whenever a component adds, removes or connects scripts, remotes or attributes (Development Rules step 8).
