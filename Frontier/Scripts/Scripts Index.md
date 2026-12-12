# 📄 Scripts

Back to: [[00 Start Here]] · Related: [[Systems Index|Systems]] · [[Bugs]]

One note per important script or module. New script note → use [[Script Note Template]].

## Where scripts live in Roblox Studio
- ✅ FRONTIER layout: see [[Project Structure]]. One Main script per side, and everything else is a Service (server) or Controller (client) module.
- How the scripts connect to each other: [[Architecture]].
- ✏️ *2026-12-10:* removed a generic list of Roblox folders that didn't match our layout. The full layout, including `StarterGui` for screen UI, is in [[Project Structure]] §2.

## Scripts list
| Script | Type | Location | System | Note |
|--------|------|----------|--------|------|
| [[Server Main]] | Script | ServerScriptService.Server | [[Project Structure]] | Starts all Services |
| [[Client Main]] | LocalScript | StarterPlayerScripts.Client | [[Project Structure]] | Starts all Controllers |
| [[Loader]] | ModuleScript | ReplicatedStorage.Shared.Util | [[Project Structure]] | Init/Start logic shared by both Mains |
| [[Net]] | ModuleScript | ReplicatedStorage.Shared | [[Project Structure]] | Every RemoteEvent, in one list |
| [[Config]] | ModuleScript | ReplicatedStorage.Shared | [[Project Structure]] | Game-wide settings |
| [[TableUtil]] | ModuleScript | ReplicatedStorage.Shared.Util | [[Player Data]] | deepCopy / isList helpers |
| [[DataSettings]] | ModuleScript | ServerScriptService.Server.Data | [[Player Data]] | Save settings (timings, store names, messages) |
| [[SaveTemplate]] | ModuleScript | ServerScriptService.Server.Data | [[Player Data]] | Shape of a new save / character, safety check |
| [[SaveMigrations]] | ModuleScript | ServerScriptService.Server.Data | [[Player Data]] | Upgrades old saves, fills missing fields |
| [[SaveStore]] | ModuleScript | ServerScriptService.Server.Data | [[Player Data]] | The only script that talks to DataStores: load, save, lock, retries, safety checks |
| [[DataService]] | ModuleScript | ServerScriptService.Server.Services | [[Player Data]] | Join/leave/autosave/shutdown; the ONLY way other systems get player data |
| [[SpawnService]] | ModuleScript | ServerScriptService.Server.Services | [[Player Data]] | Spawns avatars only once data is ready |
| [[LoadingScreen]] | LocalScript | ReplicatedFirst | [[Loading Screen]] | The loading screen; runs first (TD22) |
| [[Test Suite]] (`RunUnitTest`, test cases, `Helpers/SaveSnapshot`, `UnitTestRunner`, `PlayerDataDebug`) | ModuleScripts + disabled Script | ServerStorage.UnitTest · ServerStorage.DevTools · ServerScriptService | [[Player Data]] | Studio-only saved tests and debug helpers |

## Archived scripts
Scripts deleted from the game. Their notes are kept in [[Archive Index|Archive]].

| Script | Was | Removed |
|---|---|---|
| [[ReadyCheck]] | Phase 0 test (ReadyCheckService + ReadyCheckController) | 2026-12-10, Phase 1 Component 4 |
| [[DataController]] | "Loading your save..." placeholder (client Controller) | 2026-12-11, Loading Screen Stage A (R-D2) |
