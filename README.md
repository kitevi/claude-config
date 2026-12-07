# claude-config

Declarative, secret-free Claude Code user settings. Point Claude at this repo and say:
"Follow README.md to apply this config."

## Instructions for Claude
1. Run `./apply.py --check` and show the user the diff.
2. After the user agrees, run `./apply.py`. It backs up the old file and merges; it is idempotent.
3. Do **not** copy anything else from `~/.claude` or `~/.claude.json` into this repo or onto the machine
   (credentials, history, session data, feature-flag caches, account state).
4. Tell the user to restart Claude Code. Env vars (`env` block) only take effect on a new session.

## What it sets (`settings.json`)
- Subagents forced to Haiku; experimental code mode (`REPL` tool) on
- Empty commit/PR attribution, no session URL
- Off: auto memory, auto dream, prompt suggestions, away summary, precomputed compaction,
  auto-continue at usage limit, feedback drafts, workflow keyword trigger
- On: idle compaction; theme `auto`

## Not managed (manual)
- Logging in (`claude` then `/login`) and connector auth (Slack, Notion, Linear, ...)
- Plugins: marketplace `claude-plugins-official` (`/plugin marketplace add anthropics/claude-plugins-official`);
  synced skills/plugins come from the claude.ai account
- MCP servers (browser, context7, easel) are not defined in settings.json here; add them if needed

## Editing
Change `settings.json`, run `./apply.py --check`, commit. Removing a key here does **not** remove it
from the target; delete it from `~/.claude/settings.json` by hand.
