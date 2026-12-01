# Prosaic Castle in your MCP client

Castle ships an MCP server (`prosaic-castle-mcp`) that any [Model Context
Protocol](https://modelcontextprotocol.io/) client can consume. The
result is the same in every host: your AI agent gets `castle_*` tools
in its tool palette and can read/write your local palace during
conversation.

Claude Code and Codex have dedicated plugins with MCP tools and conversation
capture hooks. Codex also bundles a recall/remember skill; follow the
[Codex plugin setup guide](codex-plugin.md) for installation and hook activation.
Other MCP clients can register `prosaic-castle-mcp` directly for memory tools.

## Install prerequisites once

```bash
git clone https://github.com/B3Cognition/prosaic-castle.git
cd prosaic-castle
python -m pip install -e ".[legacy]"
# Verify the entry points landed on PATH
which prosaic-castle && which prosaic-castle-mcp
```

Initialize a palace once (per project or globally):

```bash
prosaic-castle init ~/projects/myapp --yes
```

Everything below assumes `prosaic-castle-mcp` is on your `$PATH`.

## Claude Code (highest-fidelity — full plugin experience)

```
/plugin marketplace add B3Cognition/prosaic-castle
/plugin install prosaic-castle@prosaic-castle
# then fully quit and reopen Claude Code
```

That's it. MCP tools + Stop/PreCompact hooks + slash commands
(`/prosaic-castle:init`, `/prosaic-castle:mine`, `/prosaic-castle:search`, `/prosaic-castle:status`,
`/prosaic-castle:help`) are all wired.

**Manual alternative** (if you prefer not to use the plugin marketplace):

```bash
claude mcp add prosaic-castle -- prosaic-castle-mcp
```

## Codex (OpenAI's coding CLI)

For MCP tools, the `prosaic-castle` skill, and automatic transcript capture, install the
`prosaic-castle` plugin using the [step-by-step guide](codex-plugin.md).
It covers PATH setup, the personal marketplace, `/hooks` trust, `/mcp`, updates,
and verifying a saved conversation. In `/hooks`, select an event such as
**Stop** to see the plugin name in its details.

For **tools only**, Codex also reads MCP servers from `~/.codex/config.toml`.
Use this as an alternative to the bundled plugin registration:

```toml
[mcp_servers.prosaic-castle]
command = "prosaic-castle-mcp"
```

Restart Codex and look for the `castle_*` tools under `prosaic-castle`.

### Sharing knowledge with Claude Code (recommended)

The default palace is `~/.castle/palace/`. Both Prosaic Castle clients and an
installed Cognitive Castle can resolve to the same palace. Use an explicit
path to select the store each MCP client should read and write.

To pin the palace explicitly (safer if you ever run more than one):

```toml
[mcp_servers.prosaic-castle]
command = "prosaic-castle-mcp"
args = ["--palace", "/home/YOU/.castle/palace"]
```

And the matching Claude Code registration:

```bash
claude mcp add prosaic-castle -- prosaic-castle-mcp --palace /home/YOU/.castle/palace
```

Both clients now write to the same LanceDB tables, so the palace is a
single shared memory across your Codex + Claude Code sessions.

### Verifying the two clients see the same data

Quick round-trip smoke test:

1. From Claude Code, ask its agent to file a distinctive drawer:
   > *"Use castle_add_drawer to file wing=cross_check, room=test,
   > content='canary 2026-07-26'"*
2. From Codex, search for it:
   > *"Use castle_search to find 'canary 2026-07-26'"*

If Codex retrieves the exact string Claude Code saved, both are wired
to the same palace.

### Automatic capture with the Codex plugin

After trusting the plugin's Stop and PreCompact hooks, Codex captures the
current transcript in the background under a `codex_<workspace-name>` wing.
MCP-only registration does not enable capture. See
[hook activation](codex-plugin.md#3-activate-the-capture-hooks) and
[save verification](codex-plugin.md#4-verify-tools-and-an-actual-save).

### Env vars propagate

`CASTLE_EMBEDDER_MODEL`, `CASTLE_PROJECT`, `CASTLE_LLM_*` etc. that
you set in your shell are inherited by the `prosaic-castle-mcp` subprocess
Codex launches. If you set them for one client, keep them in a
shared shell profile (`~/.bashrc` / `~/.zshrc`) so Claude Code sees
the same values — otherwise you can hit `EmbedderIdentityMismatchError`
on the first search from the mismatched client.

## Cursor

Cursor supports MCP via `.cursor/mcp.json` (per-workspace) or
`~/.cursor/mcp.json` (global):

```json
{
  "mcpServers": {
    "prosaic-castle": { "command": "prosaic-castle-mcp" }
  }
}
```

Reopen Cursor. Verify with the tool palette in a chat panel — you
should see `castle_search`, `castle_status`, `castle_add_drawer`,
`castle_info_score`, and friends.

## VS Code + GitHub Copilot

Modern GitHub Copilot Chat in VS Code supports MCP servers via
workspace-level `.vscode/mcp.json` or user-level settings. Add:

```json
{
  "mcpServers": {
    "prosaic-castle": { "command": "prosaic-castle-mcp" }
  }
}
```

Reload the VS Code window. The tools show up in the Copilot Chat tool
picker under the `prosaic-castle` prefix.

Older Copilot builds without MCP support cannot consume Castle — the
Claude Code plugin, Codex, or Cursor path is the fallback.

## Gemini CLI

See `examples/gemini_cli_setup.md` — same pattern (`prosaic-castle-mcp` as the
MCP server binary in Gemini CLI's server config).

## Generic MCP client (anything else)

Any MCP client that supports the standard `mcpServers` config block
works. The one line that matters everywhere is:

```json
{ "mcpServers": { "prosaic-castle": { "command": "prosaic-castle-mcp" } } }
```

Environment variables (e.g. `CASTLE_LLM_PROVIDER`, `CASTLE_PROJECT`)
propagate to the subprocess exactly as they would to any child process
launched by the host.

## What tools your client will see

- **Read:** `castle_status`, `castle_list_wings`, `castle_list_rooms`,
  `castle_get_taxonomy`, `castle_search`, `castle_check_duplicate`,
  `castle_info_score` (v3.4.0 — nn_novelty score for arbitrary text)
- **Write:** `castle_add_drawer`, `castle_delete_drawer`
- **Knowledge graph:** `castle_traverse_graph`, `castle_find_tunnels`,
  `castle_create_tunnel`, `castle_list_tunnels`, `castle_delete_tunnel`,
  `castle_follow_tunnels`, `castle_graph_stats`
- **Diary:** `castle_diary_write`, `castle_diary_read`
- **Maintenance:** `castle_reconnect`, `castle_kg_invalidate`
- **Discovery:** `castle_get_aaak_spec`

Full schema for each is emitted by the `tools/list` MCP call your
client makes at connection time.

## Feature parity matrix

| Feature | Claude Code | Codex | Cursor | VS Code+Copilot | Gemini CLI | Generic MCP |
|---|---|---|---|---|---|---|
| `castle_*` MCP tools | ✅ | ✅ | ✅ | ✅ (recent) | ✅ | ✅ |
| Slash commands (`/prosaic-castle:*`) | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Auto-mining Stop/PreCompact hooks | ✅ | ✅ (trusted plugin) | ❌ | ❌ | ❌ | ❌ |
| MCP `initialize.instructions` injection | ✅ | ✅ (if client honours it) | ⚠️ | ⚠️ | ⚠️ | depends |
| Skill loading | ✅ | ✅ (plugin) | ❌ | ❌ | ❌ | ❌ |

Claude Code and Codex plugins provide tools and capture hooks. Codex requires
explicit hook review after installation and when definitions change. Clients
configured only with an MCP server need an explicit `prosaic-castle mine` invocation
or their own capture integration to import conversations.
