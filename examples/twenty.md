# twentyhq/twenty

Scanned at commit [`e267e46f`](https://github.com/twentyhq/twenty/commit/e267e46f) (shallow clone) with:

```bash
toolpick scan twenty --agent claude-code
```

**Why:** NestJS + Postgres + Redis + React, about 48k files. It already configures Playwright, Postgres and Context7 MCP servers, so the picker adds only Sentry.  
Dogfooding this repo fixed two scanner bugs: it suggested a second browser MCP, and it silently stopped at 40k files.

```text
Scanned 48049 files in twenty
Detected: Web frontend (React / Next.js / Vue / Svelte / Angular / Vite), Playwright / Cypress tests already set up, PostgreSQL, Redis, ClickHouse, Stripe payments, Sentry error tracking, GitHub (workflows / templates), AWS, Cloudflare Workers, Kubernetes / Helm, Docker, Slack integration, LLM SDKs / agent frameworks, Email sending (Resend / SendGrid / Nodemailer / Postmark), Fast-moving frameworks
Already configured MCP servers: context7, playwright, postgres, twenty-docs

## Recommended (worth adding for this project)
- Sentry error tracking  [dependency @sentry/*]
   The agent can pull real production errors and stack traces and fix them, without you copy-pasting.
   -> Sentry MCP (remote)  (https://github.com/getsentry/sentry-mcp)

## Optional (only if...)
- Redis: Redis MCP
   Only if you debug cache contents often. Otherwise: redis-cli in the shell covers inspection and debugging.
- Stripe payments: Stripe MCP (remote)
   Only if you want the agent to look up test-mode customers, products or webhooks. Not needed for writing payment code. Otherwise: For writing payment code, the agent just reads the SDK docs. No tool needed.
- AWS: AWS Core MCP Server
   Only if you want AWS docs and guided operations without handing over full CLI credentials. Otherwise: The agent uses the provider CLI (aws, gcloud, az, kubectl, terraform, wrangler) you already have configured.
- Cloudflare Workers: Cloudflare Docs MCP (remote)
   Only if you want up-to-date Workers docs inside the agent; wrangler covers deployments. Otherwise: The agent uses the provider CLI (aws, gcloud, az, kubectl, terraform, wrangler) you already have configured.
- Slack integration: Slack MCP Server (community)
   Only if the agent should read channels or threads; webhooks via curl cover notifications. Otherwise: For one-way notifications, the agent POSTs to an incoming webhook with curl.

## Already covered by your agent (no tool needed)
- Web frontend (React / Next.js / Vue / Svelte / Angular / Vite): Already configured in your MCP config (playwright).
- Playwright / Cypress tests already set up: The agent can already write and run these tests in the shell.
- PostgreSQL: Already configured in your MCP config (postgres).
- ClickHouse: clickhouse-client in the shell (or curl to the HTTP interface on port 8123) with a read-only user.
- GitHub (workflows / templates): Use the gh CLI from the shell; add the MCP only if your agent has no shell.
- Kubernetes / Helm: kubectl and helm from the shell.
- Docker: docker CLI from the shell.
- LLM SDKs / agent frameworks: Already configured in your MCP config (context7).
- Email sending (Resend / SendGrid / Nodemailer / Postmark): Writing and testing email code needs no tool; the agent can call your send function in a script.
- Fast-moving frameworks: Already configured in your MCP config (context7).
```
