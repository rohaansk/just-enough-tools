# fastapi/full-stack-fastapi-template

Scanned at commit [`f8c6c14`](https://github.com/fastapi/full-stack-fastapi-template/commit/f8c6c14) (shallow clone) with:

```bash
toolpick scan full-stack-fastapi-template --agent claude-code
```

**Why:** FastAPI + Postgres + React (Vite) + Docker. One browser MCP for the React UI, plus Sentry because the backend ships `sentry-sdk`.  
Postgres, Docker and GitHub are covered by psql, docker and gh in the shell.

```text
Scanned 249 files in full-stack-fastapi-template
Detected: Web frontend (React / Next.js / Vue / Svelte / Angular / Vite), Playwright / Cypress tests already set up, PostgreSQL, Sentry error tracking, GitHub (workflows / templates), Docker, Fast-moving frameworks

## Recommended (worth adding for this project)
- Web frontend (React / Next.js / Vue / Svelte / Angular / Vite)  [dependency react; dependency vite]
   Lets the agent open your running app, click through it, read console errors and check layouts instead of guessing from code.
   -> Chrome DevTools MCP  (https://github.com/ChromeDevTools/chrome-devtools-mcp)
      alternative: Playwright MCP
- Sentry error tracking  [dependency sentry-sdk]
   The agent can pull real production errors and stack traces and fix them, without you copy-pasting.
   -> Sentry MCP (remote)  (https://github.com/getsentry/sentry-mcp)

## Optional (only if...)
- PostgreSQL: MCP Toolbox for Databases (Postgres)
   Only if you want schema exploration with read-only guardrails instead of psql. Otherwise: psql in the shell with a read-only connection string.
- Fast-moving frameworks: Context7
   Only if the agent keeps using outdated APIs; otherwise it can read docs with web fetch. Otherwise: The agent fetches the official docs page, or reads the installed package source in node_modules / site-packages.

## Already covered by your agent (no tool needed)
- Playwright / Cypress tests already set up: The agent can already write and run these tests in the shell.
- GitHub (workflows / templates): Use the gh CLI from the shell; add the MCP only if your agent has no shell.
- Docker: docker CLI from the shell.

## Tip
- No CLAUDE.md / AGENTS.md found. Create one with build, test and style commands: it is the cheapest "tool" there is and every agent reads it.
```
