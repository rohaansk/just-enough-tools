# open-webui/open-webui

Scanned at commit [`926f826`](https://github.com/open-webui/open-webui/commit/926f826) (shallow clone) with:

```bash
toolpick scan open-webui --agent claude-code
```

**Why:** Python (FastAPI) backend + Svelte frontend that supports many databases and vector stores. One browser MCP.  
Its vector-store clients are app features and need no tool; each database is optional, only for read-only MCP guardrails.

```text
Scanned 5417 files in open-webui
Detected: Web frontend (React / Next.js / Vue / Svelte / Angular / Vite), Playwright / Cypress tests already set up, PostgreSQL, MySQL / MariaDB, SQLite, Redis, GitHub (workflows / templates), AWS, Google Cloud, Docker, LLM SDKs / agent frameworks, Vector database client, Fast-moving frameworks

## Recommended (worth adding for this project)
- Web frontend (React / Next.js / Vue / Svelte / Angular / Vite)  [dependency @sveltejs/kit; dependency svelte; dependency vite]
   Lets the agent open your running app, click through it, read console errors and check layouts instead of guessing from code.
   -> Chrome DevTools MCP  (https://github.com/ChromeDevTools/chrome-devtools-mcp)
      alternative: Playwright MCP

## Optional (only if...)
- PostgreSQL: MCP Toolbox for Databases (Postgres)
   Only if you want schema exploration with read-only guardrails instead of psql. Otherwise: psql in the shell with a read-only connection string.
- MySQL / MariaDB: MCP Toolbox for Databases (MySQL)
   Only if you want read-only schema tools instead of the mysql CLI. Otherwise: The mysql CLI in the shell with a read-only user.
- Redis: Redis MCP
   Only if you debug cache contents often. Otherwise: redis-cli in the shell covers inspection and debugging.
- AWS: AWS Core MCP Server
   Only if you want AWS docs and guided operations without handing over full CLI credentials. Otherwise: The agent uses the provider CLI (aws, gcloud, az, kubectl, terraform, wrangler) you already have configured.
- LLM SDKs / agent frameworks + Fast-moving frameworks: Context7
   Only if your agent writes code against outdated SDK APIs (these change monthly); also consider tracing with Langfuse or Phoenix. Otherwise: Library choice for your app: add the SDK and send traces.

## Already covered by your agent (no tool needed)
- Playwright / Cypress tests already set up: The agent can already write and run these tests in the shell.
- SQLite: sqlite3 in the shell covers it.
- GitHub (workflows / templates): Use the gh CLI from the shell; add the MCP only if your agent has no shell.
- Google Cloud: gcloud / firebase CLIs from the shell cover it.
- Docker: docker CLI from the shell.
- Vector database client: You already chose a vector store. The agent works with it through your code; no extra tool needed.

## Tip
- No CLAUDE.md / AGENTS.md found. Create one with build, test and style commands: it is the cheapest "tool" there is and every agent reads it.
```
