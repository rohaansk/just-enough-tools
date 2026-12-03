---
name: agent-tool-picker
description: Decide which MCP servers, plugins or APIs (if any) a task or project actually needs, using the Just Enough Tools catalog (just-enough-tools). Use when the user asks what tools/MCPs/plugins to add, before installing any MCP server, when setting up a new project for an AI agent, or when a task seems to need an external capability (web, browser, database, SaaS app, media generation).
---

# Agent tool picker

**The rule: add nothing you can already do.** Before suggesting or installing any MCP server, plugin or API, check whether the job can be done with what you already have: reasoning and writing, reading and editing files, the shell (git, gh, psql, curl, docker, cloud CLIs, Python and Node libraries), built-in web search and fetch, and reading images and PDFs. Every extra tool costs context, adds a credential to leak and makes tool selection worse.

The picker lives in this repo at `scripts/toolpick.py` (`TOOLPICK_HOME` below means the repo root). It is pure Python 3.9+ with no dependencies.

## For a task the user describes

```bash
python3 TOOLPICK_HOME/scripts/toolpick.py task "<the user's task in their words>" --agent claude-code
```

Each step of the task gets a verdict:
- **NO TOOL NEEDED**: do it yourself. If the verdict mentions a CLI or library, use that from the shell.
- **ADD A TOOL**: suggest the first pick. Mention the alternatives in one line, and give the MCP config block it prints.

If no rule matched, the picker falls back to a catalog search. Treat those results as leads to check, not answers, and still apply the rule above first.

## For a whole project

```bash
python3 TOOLPICK_HOME/scripts/toolpick.py scan <project-path> --agent claude-code
```

Report back in this order:
1. **Recommended**: tools that clearly pay off for this stack.
2. **Optional (only if…)**: say the condition, don't push it.
3. **Already covered**: what you can do natively.

Don't repeat its evidence lines unless asked.

## Hard rules

- Never edit `.mcp.json`, `~/.claude.json` or any client config without the user's explicit yes. To prepare a config, run `scan --write-mcp`, which writes `.mcp.json.suggested` and nothing else. Then show the diff.
- Never read `.env` or other secret files to decide on tools. The scanner reads only `.env.example`-style files, and only the variable names.
- Prefer remote (OAuth) MCP servers over ones that need long-lived API keys in config, and read-only modes for databases.
- If your built-ins differ from the defaults (for example, web search is disabled), pass `--lacks web_search` or `--has ...`.
- Use `--json` when you need to process the output yourself.

## Catalog search, when the user wants options

```bash
python3 TOOLPICK_HOME/scripts/toolpick.py search "<keywords>" [--mcp] [--category <id>] [--pricing "Free tier"]
```
