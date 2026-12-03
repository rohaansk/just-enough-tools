# Contributing

Thanks for helping keep Just Enough Tools useful! There are two ways to add or fix a tool.

## 1. Open an issue (easiest)

Use the **[Suggest a tool](../../issues/new?template=suggest-tool.yml)** form. A maintainer will add it.

## 2. Open a pull request

All content lives in **`data/tools.json`**. Everything else (README, `categories/*.md`, the website data) is generated, so please **don't edit the README by hand**.

Add one object to `data/tools.json`:

```json
{
  "name": "Tavily",
  "url": "https://tavily.com",
  "description": "Search API built for agents; returns cleaned page content, not just links.",
  "category": "search",
  "subcategory": "",
  "pricing": "Free tier",
  "open_source": false,
  "stars": null,
  "tags": [],
  "featured": false,
  "sources": []
}
```

| Field | Notes |
|---|---|
| `name` | Product or project name as its makers write it. |
| `url` | Official site, docs page or GitHub repo. No affiliate or tracking links. |
| `description` | One sentence, under ~160 characters, in your own words. Say what it does for an agent, not marketing copy. |
| `category` | One id from [`data/categories.json`](data/categories.json), e.g. `search`, `scraping`, `browser`, `sandbox`, `databases`, `vector`, `documents`, `productivity`, `devtools`, `finance`, `media`, `voice`, `vision`, `location`, `domain-data`, `integrations`, `skills`, `frameworks`, `multi-agent`, `memory`, `rag`, `workflow`, `models`, `guardrails`, `observability`, `deploy`, `ui`, `data`, `coding-agents`, `research-agents`, `assistants`, `business-agents`, `domain-agents`, `learning`, `awesome`. |
| `subcategory` | Optional label used to group entries on the category page. |
| `pricing` | One of `Free`, `Free tier`, `Paid`, `OSS`, `OSS + Cloud`. |
| `tags` | Add `"MCP"` if it ships an MCP server; `"Official"` if that MCP server is made by the vendor. |
| `stars` | Leave `null`; a weekly job fills it in for GitHub repos. |
| `featured` | Leave `false`. "Start here" picks are chosen by maintainers (with `rank` setting their order). |

Then run:

```bash
python3 scripts/validate.py   # checks fields, categories and duplicate URLs
python3 scripts/build.py      # regenerates README.md, categories/ and docs/tools.json
```

## Improving the picker

The picker's knowledge is plain JSON, so you can improve it without touching code:

- **`data/intents.json`**: task rules. Each rule has `keywords` that trigger it, the built-ins it `requires` to be done natively, `how` the agent does it itself, `escalate_keywords` that make a dedicated tool worth it (e.g. "js-heavy", "every day"), and the catalog `picks` and `mcp` ids to suggest. Set `always_tool` only when no agent can do it natively (for example, generating images).
- **`data/signals.json`**: project-scan rules: dependencies, `.env.example` variable prefixes, files or docker images that reveal a technology, and what to suggest (`level`: `high`, `optional` or `native`).
- **`data/agents.json`**: built-in capabilities per coding agent. Update it when an agent gains or loses a built-in.
- **`data/mcp_install.json`**: install configs. Copy them **only from the server's official README** and keep the `source` link.

Every rule change needs a test in `tests/test_toolpick.py`: one task that should trigger it, and one that should not. Run `python3 -m unittest discover tests`.

## Inclusion bar

- **Useful to someone building or running an agent.** General AI news, papers and personal blog posts are out of scope.
- **Alive.** Open-source projects should have a commit in the last 12 months. Repos under ~1,000 stars need a clear reason to be here (a vendor's official integration, a unique capability).
- **Real.** Working product or code, not a waitlist or a landing page.
- **One entry per tool.** If an SDK and its MCP server are separate repos, the MCP server can have its own entry in the relevant tool category.
- **Self-promotion is fine** if the tool meets the bar and the description is factual.
- **Not accepted:** tools whose main purpose is getting around a provider's terms (reselling or pooling subscriptions, turning web chat sessions into APIs, account switchers built to dodge quotas, CAPTCHA solvers), "uncensored" model wrappers, leaked proprietary material, and links with referral or tracking parameters.

## Removing or fixing entries

Dead link, renamed repo, wrong category or misleading description? Open a PR editing `data/tools.json` or file an issue. The monthly link check also opens an issue listing broken links.
