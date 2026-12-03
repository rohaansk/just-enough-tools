# vercel/chatbot

Scanned at commit [`a8989b5`](https://github.com/vercel/chatbot/commit/a8989b5) (shallow clone) with:

```bash
toolpick scan chatbot --agent claude-code
```

**Why:** Next.js + AI SDK + Postgres + Redis. The only tool worth adding is a browser MCP to click through the chat UI.  
The AI SDK is a library choice for the app, not a tool for your coding agent; Context7 only helps if it writes outdated SDK calls.

```text
Scanned 182 files in chatbot
Detected: Web frontend (React / Next.js / Vue / Svelte / Angular / Vite), Playwright / Cypress tests already set up, PostgreSQL, Redis, GitHub (workflows / templates), Vercel, LLM SDKs / agent frameworks, Fast-moving frameworks

## Recommended (worth adding for this project)
- Web frontend (React / Next.js / Vue / Svelte / Angular / Vite)  [dependency next; dependency react]
   Lets the agent open your running app, click through it, read console errors and check layouts instead of guessing from code.
   -> Chrome DevTools MCP  (https://github.com/ChromeDevTools/chrome-devtools-mcp)
      alternative: Playwright MCP

## Optional (only if...)
- PostgreSQL: MCP Toolbox for Databases (Postgres)
   Only if you want schema exploration with read-only guardrails instead of psql. Otherwise: psql in the shell with a read-only connection string.
- Redis: Redis MCP
   Only if you debug cache contents often. Otherwise: redis-cli in the shell covers inspection and debugging.
- LLM SDKs / agent frameworks + Fast-moving frameworks: Context7
   Only if your agent writes code against outdated SDK APIs (these change monthly); also consider tracing with Langfuse or Phoenix. Otherwise: Library choice for your app: add the SDK and send traces.

## Already covered by your agent (no tool needed)
- Playwright / Cypress tests already set up: The agent can already write and run these tests in the shell.
- GitHub (workflows / templates): Use the gh CLI from the shell; add the MCP only if your agent has no shell.
- Vercel: vercel CLI from the shell.
```
