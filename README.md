# HisMindset Cinematic MCP

A local MCP server for Claude Code. It provides structured tools for planning historical documentary episodes, scene prompts, shot lists, continuity reviews, audio direction and production-pack assembly.

## Important limitations

- This is a planning assistant, not a historical fact-checking engine.
- It does not browse the web, generate images/video/audio, or upload/publish anything.
- Verify historical claims against reliable sources yourself.
- The server only returns text; it does not read, modify or delete your project files.

## Requirements

- Python 3.10+
- Claude Code
- Internet access for the first package installation (`mcp` dependency)

## Install locally

Unzip this project, open a terminal in the extracted `hismindset_cinematic_mcp` folder, then run:

```bash
python -m venv .venv
```

Activate it:

**macOS/Linux**
```bash
source .venv/bin/activate
```

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

Install:
```bash
python -m pip install -e .
```

## Connect to Claude Code

From the project folder, run:

```bash
claude mcp add --transport stdio --scope user hismindset-cinematic -- python -m hismindset_cinematic_mcp.server
```

If your Python environment is not the one Claude Code launches, use the absolute path to the environment's Python executable instead of `python`.

Then open Claude Code and run:

```text
/mcp
```

Confirm `hismindset-cinematic` is connected. If it is not, check the server log/error shown by Claude Code and confirm the virtual environment path.

## Available MCP tools

- `create_episode_blueprint`
- `build_scene_prompt`
- `classify_historical_claims`
- `create_audio_plan`
- `check_visual_continuity`
- `make_shot_list`
- `export_production_pack`

## Example requests in Claude Code

- "Use create_episode_blueprint for a 15-minute episode about an ordinary worker in Deir el-Medina around 1250 BCE."
- "Use make_shot_list to break this outline into 8-second clips."
- "Use build_scene_prompt for clip 1. Keep the setting historically restrained."
- "Use classify_historical_claims on these notes. Do not present the result as fact-checking."
- "Use export_production_pack to assemble my supplied research and scene plan."

## Security

Only install and run code you have reviewed and trust. This server uses the MCP Python SDK and communicates with Claude Code over local standard input/output (stdio). It does not expose a network port.
