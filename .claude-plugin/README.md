# Prosaic Castle Claude Code Plugin

A Claude Code plugin for searching and preserving exact text in a local LanceDB
palace. It provides MCP tools, two capture hooks, and five slash commands.

## Prerequisites

- Python 3.10+
- A fork checkout installed with `python -m pip install -e ".[legacy]"` in the
  Python environment Claude Code will use

## Installation

### From this repository

Inside Claude Code:

```
/plugin marketplace add /path/to/prosaic-castle
/plugin install prosaic-castle@prosaic-castle
```

Then fully quit and reopen Claude Code (a `/reload` is not enough for new MCP servers).

## Post-Install Setup

After installing the runtime and plugin, initialize a palace:

```
/prosaic-castle:init
```

## Available Slash Commands

| Command | Description |
|---------|-------------|
| `/prosaic-castle:help` | Show available tools, skills, and architecture |
| `/prosaic-castle:init` | Set up your palace |
| `/prosaic-castle:search` | Search your memories across the palace |
| `/prosaic-castle:mine` | Mine projects and conversations into the palace |
| `/prosaic-castle:status` | Show palace overview — wings, rooms, drawer counts |

## Hooks

Prosaic Castle registers two hooks that run automatically:

- **Stop** attempts a save after at least 15 new user messages.
- **PreCompact** starts transcript capture before context compaction.

Set the `CASTLE_DIR` environment variable to a directory path to automatically run `prosaic-castle mine` on that directory during each save trigger. (Legacy `MEMPAL_DIR` is still read with a one-time deprecation warning per process.)

## MCP Server

The plugin registers `prosaic-castle-mcp` as `prosaic-castle`. Select its
`castle_*` tools when both Prosaic Castle and Cognitive Castle are configured.

## Full Documentation

See the [MCP guide](../docs/MCP_CLIENTS.md) and [installation guide](../PROSAIC_CASTLE.md).
