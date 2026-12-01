# How to Use Prosaic Castle Hooks (Auto-Save)

Prosaic Castle hooks act as an "Auto-Save" feature. They help your AI keep a permanent memory without you needing to run manual commands.

> **Recommended:** install Castle via Claude Code's plugin marketplace instead of the manual config below:
> ```
> /plugin marketplace add B3Cognition/prosaic-castle
> /plugin install prosaic-castle@prosaic-castle
> ```
> The plugin auto-registers the Stop + PreCompact hooks. The manual config below is documented for users who need fine-grained control or for non-Claude-Code agents.

### 1. What are these hooks?
* **Save Hook** (`castle-stop-hook.sh`): Saves new facts and decisions every 15 messages.
* **PreCompact Hook** (`castle-precompact-hook.sh`): Saves your context right before the AI's memory window fills up.

### 2. Setup for Claude Code
Add this to `~/.claude/settings.local.json` (global) or `.claude/settings.local.json` (project-scoped) to enable automatic background saving:

```json
{
  "hooks": {
    "Stop": [
      {
        "matcher": "*", 
        "hooks": [{
          "type": "command",
          "command": "/absolute/path/to/hooks/castle-stop-hook.sh",
          "timeout": 30
        }]
      }
    ],
    "PreCompact": [
      {
        "hooks": [{
          "type": "command",
          "command": "/absolute/path/to/hooks/castle-precompact-hook.sh",
          "timeout": 30
        }]
      }
    ]
  }
}
```

Make the hooks executable:
```bash
chmod +x /absolute/path/to/hooks/castle-stop-hook.sh
chmod +x /absolute/path/to/hooks/castle-precompact-hook.sh
```

Replace `/absolute/path/to/hooks/` with the absolute path to the checkout's
`.claude-plugin/hooks/` directory. The wrappers use `prosaic-castle` on PATH
or a Python interpreter that can import `prosaic_castle`.

### 3. What changed (v3.1.0+)

Both hooks now have **two-layer capture**:

1. **Auto-mine**: Before blocking the AI, the hook runs the normalizer on the JSONL transcript and upserts chunks directly into the palace. This captures raw tool output (Bash results, search findings, build errors) that the AI would otherwise summarize away.

2. **Updated reason messages**: The block reason now explicitly tells the AI to save tool output verbatim — not just topics and decisions.

### 4. Backfill past conversations (one-time)

The hooks capture conversations going forward, but you probably have months of past sessions. Run this once to mine them all:

```bash
prosaic-castle mine ~/.claude/projects/ --mode convos
```

### 5. Configuration

- **`SAVE_INTERVAL`** is set to 15 user messages in the Stop handler.
- **`CASTLE_PYTHON`** can select a Python interpreter with `prosaic_castle`
  installed for ingestion subprocesses.
- **`CASTLE_DIR`** — Optional directory for auto-ingest via `prosaic-castle mine`
