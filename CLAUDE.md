# Instructions for AI coding agents

This repository (Just Enough Tools, `just-enough-tools`) is a catalog of AI agent tools, plus a picker that decides which ones a task actually needs.

## When someone asks "what tools / MCP servers / plugins do I need?"

Use the minimum-tool rule: **don't add a tool for anything you can already do** with reasoning, file edits, the shell (git, gh, psql, curl, cloud CLIs, Python/Node libraries), built-in web search and fetch, or image/PDF reading.

```bash
python3 scripts/toolpick.py task "<task description>" --agent <claude-code|codex|cursor|gemini-cli|copilot|llm-app>
python3 scripts/toolpick.py scan <path-to-project>            # suggest tools for a codebase
python3 scripts/toolpick.py scan <path> --write-mcp           # writes .mcp.json.suggested only
python3 scripts/toolpick.py search "<keywords>" --mcp         # plain catalog search
```

- Only suggest what is marked **ADD A TOOL**. Lead with the first pick and keep alternatives to one line.
- Never edit MCP client configs without explicit approval. Never read real `.env` files.

## Working on this repo

- Source of truth: `data/tools.json` (tools), `data/intents.json` (task rules), `data/signals.json` (project-scan rules), `data/agents.json` (agent built-ins), `data/mcp_install.json` (verified install configs).
- After editing data: `python3 scripts/validate.py && python3 scripts/build.py && python3 -m unittest discover tests`.
- `README.md`, `categories/*.md` and `docs/tools.json` are generated. Don't edit them by hand.
- The picker must stay dependency-free (Python standard library only).
