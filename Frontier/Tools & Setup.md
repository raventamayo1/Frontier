# 🧰 Tools & Setup

Back to: [[00 Start Here]] · Related: [[Decisions]] · [[Development Rules]] · [[Architecture]]

What's connected to Claude for FRONTIER work, and what each tool is for. **Update this note whenever a tool is added, removed or changes status.**

| Tool | What it does | Status | Notes |
|---|---|---|---|
| **Roblox Studio MCP** (`Roblox_Studio`) | Lets Claude read and edit scripts, run playtests and save the place in Studio. Also provides Roblox's official skills and best practices. | ✅ Connected (since 2026-12-10) | The main way FRONTIER is built ([[Decisions]] TD2: code lives in Studio). |
| **Ponytail** (Claude Code plugin) | Keeps changes small and complete; `/ponytail-review` reviews code. | ✅ Installed (v5.3.3), level "full" | Review findings are tracked in [[Bugs]] → Known limitations. |
| **roblox-dev** (community plugin) | Roblox coding guidance. | ❌ Not installed (decided 2026-12-10) | [[Decisions]] TD7. Its security checklist may be *read* as a reference from Phase 2 on. |
| **Blender MCP** (community, GitHub `ahujasid/blender-mcp`) | Lets Claude work inside Blender: create and edit 3D models by running Python in Blender. | ✅ **Working** (2026-12-10): connected in chat, first model made ([[Iron Sword]]) | See setup and cautions below. |
| **Git + private GitHub repo** | Version history and an off-PC backup of the vault and `Assets/`. | ✅ Set up 2026-12-11 | See [[#Backups]] below. |

## Backups
**Set up 2026-12-11, approved by the user.**
- **Where:** the private GitHub repository **`raventamayo1/Frontier`** (github.com/raventamayo1/Frontier). It's only visible when signed in to that account.
- **What's backed up:**
  - the whole project folder: every note in `Frontier/`, `CLAUDE.md`, `Inbox.md` and the `.obsidian/` settings;
  - `Assets/`, the Blender models.
- **What isn't backed up:**
  - **Left out on purpose by `.gitignore`:** `.obsidian/workspace.json` (window layout), Blender's `.blend1` backup copies, temporary files, and sensitive file types (`.env`, keys, credentials).
  - **The game code:** it lives in Roblox Studio, which keeps its own place version history.
- **Commit email:** this project commits as `raventamayo1` with the GitHub **noreply** address, so the personal email never reaches GitHub.
- **When:** at the end of every session (Rule 3 in [[00 Start Here]]). Every commit is reviewed first for sensitive information, unexpected files and large assets, and anything suspicious is asked about before committing.

**Restoring something:**
- **One file, as it was earlier:** on github.com, open the file → **History**, pick a version, and view or copy it. Or ask Claude to restore it; the restore is itself a new commit, so it can be undone too.
- **Undo the last session's changes to a file:** ask Claude. Git can put any file back to any earlier commit.
- **Whole project on a new PC:** install Git, then `git clone https://github.com/raventamayo1/Frontier.git`, and open the folder in Obsidian.
- **Recent note edits only:** Obsidian's **File Recovery** (on by default) also keeps local snapshots of notes for 7 days.

**Watch out for:**
- **Large files:** GitHub refuses files over 100 MB. Big videos in `References/Media/` would need Git LFS or another home. Ask before adding any.
- **Edits between sessions:** changes you make by hand between sessions are only backed up at the next commit.

## Blender MCP
**Status (2026-12-10):** ✅ `uv` installed · ✅ Python 3.12 installed for it · ✅ added to Claude Code for this project (local scope) as `uvx --python 3.12 blender-mcp` · ✅ the server starts · ✅ add-on installed in Blender 5.3 · ✅ **Blender side verified 2026-12-10:** Blender's server answers on port 9876 (read-only scene query returned Cube, Light, Camera) · ✅ **Blender tools work inside a Claude chat (2026-12-10)**: the `mcp__blender__*` tools read the scene and built [[Iron Sword]].
- ⚠️ **Conflict found (2026-12-10):** the Claude desktop app's **Blender Lab** extension (tools named `mcp__Blender__*`, capital B) also connects to port 9876 but speaks a different protocol, so its calls hang for up to 5 minutes. Use the `mcp__blender__*` tools. To stop the conflict, turn the extension off in the desktop app, or move it to another port (`BLENDER_MCP_PORT`). ❓ Not changed yet.
- Model files are saved under the project's `Assets/` folder; see [[Assets Index]].

**Things found during setup:**
- The package has been **renamed to `mcp-for-blender`**. `blender-mcp` still works as a wrapper. ❓ Switching the config to the new name is optional.
- Using uv's newest Python (3.15) failed, so the config pins **Python 3.12**.
- ⚠️ **It sends usage telemetry** to the project's server by default (seen in its log). ❓ Check the project README for how to turn this off if you want to.
- In Blender, the sidebar tab may now be called **"MCP for Blender"**, with a **Connect to MCP server** button.
- `uvx --python 3.12 mcp-for-blender install-addon` (tried 2026-12-10) can install the add-on automatically, but it failed: Blender has no user settings folder yet (`%APPDATA%\Blender Foundation` doesn't exist), which usually means Blender hasn't been opened yet. Fix: open Blender once, then run it again. ✅ **Re-run succeeded 2026-12-10:** add-on installed to `AppData\Roaming\Blender Foundation\Blender\5.3\scripts\addons\blender_mcp.py`.

### Setup (from the project's README; check it for changes)
1. Install `uv` in PowerShell: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`, then reopen the terminal.
2. In Blender: **Edit → Preferences → Add-ons → Install…**, choose `addon.py` from the GitHub page, and enable it.
3. In Blender's 3D view, press **N**, open the **BlenderMCP** (or **MCP for Blender**) tab and click **Connect / Start server** (or **Connect to MCP server**). Blender must stay open.
4. Add it to Claude Code once: `claude mcp add blender -- uvx --python 3.12 blender-mcp` (✅ done 2026-12-10), then start a new chat.

### Cautions
- **Community-made**, not from Blender or Anthropic.
- It runs Python inside Blender, so it can do anything a Blender script can, including changing files. Only keep the Blender server running while using it.
- Blender must be open with the add-on connected, or Claude's Blender tools won't find anything.
- It doesn't affect Ponytail, the Studio connection or the vault.

### How it fits FRONTIER (💡 suggestion, not decided)
- Not needed for Phase 1 (saving). Earliest likely use: placeholder race looks in Phase 2 ([[Roadmap]]).
- Models made in Blender still have to be imported into Roblox (usually as FBX). Follow the Roblox Studio MCP's official import guide (`rbx-import-asset`) when we get there.
- ❓ Open: art style ([[Design Questions]] Q17) should probably be decided before building real models.
