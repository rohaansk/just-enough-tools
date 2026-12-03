# calcom/cal.com

Scanned at commit [`ae027bb`](https://github.com/calcom/cal.com/commit/ae027bb) (shallow clone) with:

```bash
toolpick scan cal.com --agent claude-code
```

**Why:** Next.js + Prisma + Postgres + Stripe + dozens of calendar and video integrations. Still only a browser MCP and Sentry.  
Stripe stays optional (test-mode lookups only), and integrations are code, not tools, so none of them adds an MCP server.

```text
Scanned 7416 files in cal.com
Detected: Web frontend (React / Next.js / Vue / Svelte / Angular / Vite), Playwright / Cypress tests already set up, PostgreSQL, Redis, Stripe payments, Sentry error tracking, GitHub (workflows / templates), Docker, Vercel, Email sending (Resend / SendGrid / Nodemailer / Postmark), Fast-moving frameworks

## Recommended (worth adding for this project)
- Web frontend (React / Next.js / Vue / Svelte / Angular / Vite)  [dependency next; dependency react; dependency vite]
   Lets the agent open your running app, click through it, read console errors and check layouts instead of guessing from code.
   -> Chrome DevTools MCP  (https://github.com/ChromeDevTools/chrome-devtools-mcp)
      alternative: Playwright MCP
- Sentry error tracking  [dependency @sentry/*; env SENTRY_AUTH_TOKEN]
   The agent can pull real production errors and stack traces and fix them, without you copy-pasting.
   -> Sentry MCP (remote)  (https://github.com/getsentry/sentry-mcp)

## Optional (only if...)
- PostgreSQL: MCP Toolbox for Databases (Postgres)
   Only if you want schema exploration with read-only guardrails instead of psql. Otherwise: psql in the shell with a read-only connection string.
- Redis: Redis MCP
   Only if you debug cache contents often. Otherwise: redis-cli in the shell covers inspection and debugging.
- Stripe payments: Stripe MCP (remote)
   Only if you want the agent to look up test-mode customers, products or webhooks. Not needed for writing payment code. Otherwise: For writing payment code, the agent just reads the SDK docs. No tool needed.
- Fast-moving frameworks: Context7
   Only if the agent keeps using outdated APIs; otherwise it can read docs with web fetch. Otherwise: The agent fetches the official docs page, or reads the installed package source in node_modules / site-packages.

## Already covered by your agent (no tool needed)
- Playwright / Cypress tests already set up: The agent can already write and run these tests in the shell.
- GitHub (workflows / templates): Use the gh CLI from the shell; add the MCP only if your agent has no shell.
- Docker: docker CLI from the shell.
- Vercel: vercel CLI from the shell.
- Email sending (Resend / SendGrid / Nodemailer / Postmark): Writing and testing email code needs no tool; the agent can call your send function in a script.
```
