# langfuse/langfuse

Scanned at commit [`6da2adc`](https://github.com/langfuse/langfuse/commit/6da2adc) (shallow clone) with:

```bash
toolpick scan langfuse --agent claude-code
```

**Why:** Next.js monorepo with Postgres, ClickHouse, Redis and a worker. A browser MCP plus Sentry (the app reports to it); every datastore has a CLI.  
ClickHouse detection was added while dogfooding this repo: it is the main analytics store and used to go unseen.

```text
Scanned 6596 files in langfuse
Detected: Web frontend (React / Next.js / Vue / Svelte / Angular / Vite), Playwright / Cypress tests already set up, PostgreSQL, Redis, ClickHouse, Stripe payments, Sentry error tracking, GitHub (workflows / templates), AWS, Google Cloud, Docker, Slack integration, LLM SDKs / agent frameworks, Email sending (Resend / SendGrid / Nodemailer / Postmark), Fast-moving frameworks

## Recommended (worth adding for this project)
- Web frontend (React / Next.js / Vue / Svelte / Angular / Vite)  [dependency next; dependency react; dependency vite]
   Lets the agent open your running app, click through it, read console errors and check layouts instead of guessing from code.
   -> Chrome DevTools MCP  (https://github.com/ChromeDevTools/chrome-devtools-mcp)
      alternative: Playwright MCP
- Sentry error tracking  [dependency @sentry/*]
   The agent can pull real production errors and stack traces and fix them, without you copy-pasting.
   -> Sentry MCP (remote)  (https://github.com/getsentry/sentry-mcp)

## Optional (only if...)
- PostgreSQL: MCP Toolbox for Databases (Postgres)
   Only if you want schema exploration with read-only guardrails instead of psql. Otherwise: psql in the shell with a read-only connection string.
- Redis: Redis MCP
   Only if you debug cache contents often. Otherwise: redis-cli in the shell covers inspection and debugging.
- Stripe payments: Stripe MCP (remote)
   Only if you want the agent to look up test-mode customers, products or webhooks. Not needed for writing payment code. Otherwise: For writing payment code, the agent just reads the SDK docs. No tool needed.
- AWS: AWS Core MCP Server
   Only if you want AWS docs and guided operations without handing over full CLI credentials. Otherwise: The agent uses the provider CLI (aws, gcloud, az, kubectl, terraform, wrangler) you already have configured.
- Slack integration: Slack MCP Server (community)
   Only if the agent should read channels or threads; webhooks via curl cover notifications. Otherwise: For one-way notifications, the agent POSTs to an incoming webhook with curl.
- LLM SDKs / agent frameworks + Fast-moving frameworks: Context7
   Only if your agent writes code against outdated SDK APIs (these change monthly); also consider tracing with Langfuse or Phoenix. Otherwise: Library choice for your app: add the SDK and send traces.

## Already covered by your agent (no tool needed)
- Playwright / Cypress tests already set up: The agent can already write and run these tests in the shell.
- ClickHouse: clickhouse-client in the shell (or curl to the HTTP interface on port 8123) with a read-only user.
- GitHub (workflows / templates): Use the gh CLI from the shell; add the MCP only if your agent has no shell.
- Google Cloud: gcloud / firebase CLIs from the shell cover it.
- Docker: docker CLI from the shell.
- Email sending (Resend / SendGrid / Nodemailer / Postmark): Writing and testing email code needs no tool; the agent can call your send function in a script.
```
