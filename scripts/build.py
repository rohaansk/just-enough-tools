#!/usr/bin/env python3
"""Generate README.md, categories/*.md and docs/tools.json from data/*.json.

Run from the repo root:  python3 scripts/build.py
"""
import collections
import datetime as dt
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / 'data' / 'config.json').read_text(encoding='utf-8'))
REPO = CONFIG['repo']  # e.g. "your-username/just-enough-tools"
TITLE = 'Just Enough Tools'
TAGLINE = "The AI agent tool catalog that tells you what you *don't* need."
OWNER, NAME = REPO.split('/')
if OWNER.startswith('YOUR_'):
    print('WARNING: set "repo" in data/config.json to your-username/repo-name so site links work.')
SITE = f'https://{OWNER.lower()}.github.io/{NAME}/'

tools = json.loads((ROOT / 'data' / 'tools.json').read_text(encoding='utf-8'))
meta = json.loads((ROOT / 'data' / 'categories.json').read_text(encoding='utf-8'))
CATS = meta['categories']
GROUPS = meta['groups']
by_cat = collections.defaultdict(list)
for t in tools:
    by_cat[t['category']].append(t)

TODAY = dt.date.today().isoformat()
PRICE_BADGE = {'Free': '🟢 Free', 'Free tier': '🟡 Free tier', 'Paid': '🔵 Paid', 'OSS': '🟣 OSS',
               'OSS + Cloud': '🟣 OSS + Cloud'}

# "I need my agent to..." quick finder
NEEDS = [
    ('search the web or papers', 'search'), ('read a web page or crawl a site', 'scraping'),
    ('click around a website or desktop app', 'browser'), ('run code safely', 'sandbox'),
    ('query a SQL database or warehouse', 'databases'), ('store and search embeddings', 'vector'),
    ('read PDFs, Office files or images', 'documents'), ('send email, post to Slack, book meetings', 'productivity'),
    ('work with GitHub, cloud or Kubernetes', 'devtools'), ('take payments or pull market data', 'finance'),
    ('make images, video or music', 'media'), ('talk and listen', 'voice'), ('see screens and images', 'vision'),
    ('look up places, routes or weather', 'location'), ('use hundreds of tools through one connection', 'integrations'),
    ('follow a playbook or house rules (skills, CLAUDE.md)', 'skills'),
    ('remember things between sessions', 'memory'), ('answer questions over my documents', 'rag'),
    ('work with other agents', 'multi-agent'), ('be traced, tested and evaluated', 'observability'),
    ('stay inside guardrails', 'guardrails'),
]


NATIVE_NOTES = {
    'search': 'Claude Code, Codex, Cursor and Gemini CLI have built-in web search. Add an API for high volume, full-page results or search inside your own app.',
    'scraping': 'For a few pages, built-in web fetch or `curl` is enough; for a one-off crawl, the agent can script Crawl4AI or Scrapy. Hosted crawlers pay off for JS-heavy, bot-protected or recurring jobs.',
    'browser': 'Repeatable UI tests can be plain Playwright scripts run in the shell. A browser MCP pays off when the agent needs to explore your running app interactively.',
    'sandbox': "On your own machine the agent's shell is the sandbox. Isolated sandboxes matter when running other people's code or production agents.",
    'databases': 'psql, mysql, sqlite3, mongosh and redis-cli in the shell cover most work. Database MCPs add read-only guardrails and schema tools.',
    'documents': 'Claude Code and Gemini CLI read PDFs directly, and MarkItDown or Docling run as libraries. Hosted parsers are for scanned pages, complex tables or batches.',
    'productivity': 'Drafting text never needs a tool. Sending, reading or updating things in SaaS apps does: prefer the vendor\'s official remote MCP.',
    'devtools': 'git, gh, aws, gcloud, kubectl, terraform and wrangler from the shell cover most work. Add an MCP when the agent has no shell or needs scoped access.',
    'vision': 'Multimodal agents read screenshots and mockups directly; vision tools are for detection or segmentation at scale.',
    'location': 'Open-Meteo (weather) and Nominatim (geocoding) are free and keyless: plain `curl` works.',
    'memory': 'For a coding agent, a well-kept CLAUDE.md / AGENTS.md is the memory layer. Memory products are for apps whose own agents need per-user memory.',
    'rag': 'For a repo or a folder of docs, grep and read beat a vector database. RAG stacks are for large corpora or RAG features in your app.',
}


def fmt_stars(n):
    if not n:
        return '—'
    return f'{n / 1000:.1f}k'.replace('.0k', 'k') if n >= 1000 else str(n)


def esc(s):
    s = (s or '').replace('\n', ' ').strip()
    for ch in ('\\', '|', '[', ']', '<', '>', '`', '*', '_'):
        s = s.replace(ch, '\\' + ch)
    return s


def safe_url(u):
    u = (u or '').strip()
    if not re.match(r'^https?://[^\s<>()"\']+$', u):
        return None
    return u


def price(t):
    return PRICE_BADGE.get(t['pricing'], esc(t['pricing']) or '—')


def tags(t):
    out = []
    if 'MCP' in t.get('tags', []):
        out.append('🔌')
    if 'Official' in t.get('tags', []):
        out.append('🎖️')
    if t.get('archived'):
        out.append('🗄️')
    return ' '.join(out)


def row(t):
    url = safe_url(t['url'])
    name = f"[{esc(t['name'])}]({url})" if url else esc(t['name'])
    if tags(t):
        name += ' ' + tags(t)
    return f"| {name} | {esc(t['description'])} | {price(t)} | {fmt_stars(t['stars'])} |"


HEADER = '| Tool | What it does | Pricing | ⭐ Stars |\n|------|--------------|---------|---------:|'


def anchor(title):
    a = title.lower()
    a = re.sub(r'[^\w\- ]', '', a)
    return a.replace(' ', '-')


def cat_title(c):
    return f"{c['title']}"


def popular(items, n):
    rest = [t for t in items if not t['featured'] and (t.get('stars') or 0) > 0 and not t.get('archived')]
    return sorted(rest, key=lambda t: -(t['stars'] or 0))[:n]


# --------------------------------------------------------------------------- README
lines = []
total = len(tools)
lines += [
    f'# 🛠️ {TITLE}',
    '',
    f'![Tools](https://img.shields.io/badge/tools-{total:,}-blue)'.replace(',', '%2C'),
    f'![Categories](https://img.shields.io/badge/categories-{len(CATS)}-orange)',
    f'![Updated](https://img.shields.io/badge/updated-{TODAY.replace("-", "--")}-brightgreen)',
    f'[![Tests](https://github.com/{REPO}/actions/workflows/build.yml/badge.svg)](https://github.com/{REPO}/actions/workflows/build.yml)',
    '[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/license-CC%20BY%204.0%20%2F%20MIT-lightgrey)](#-license)',
    '[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)',
    '',
    f'> **{TAGLINE}**',
    '>',
    '> A searchable map of everything your AI agent can plug into: search APIs, scrapers, browsers, sandboxes, '
    'databases, MCP servers, frameworks, memory, evals and ready-made agents.',
    '',
    'An LLM on its own can only produce text. **Tools** are what let an agent look things up, open a page, run code, '
    'query data or send a message. This catalog merges and de-duplicates the best community lists into one place, '
    f'sorted into **{len(CATS)} categories** with a hand-picked **Start here** shortlist (with pricing) at the top of each. '
    'Then it goes one step further: a **picker** that tells you which of them you *don\'t* need.',
    '',
] + (['![toolpick demo: a task and a project scan](docs/demo.gif)', ''] if (ROOT / 'docs' / 'demo.gif').exists() else []) + [
    f'### 🔎 [Search all {total:,} tools on the website →]({SITE})',
    '',
    'Filter by category, pricing and MCP support, or sort by GitHub stars. '
    'Prefer the terminal? Everything lives in [`data/tools.json`](data/tools.json).',
    '',
    '## 🎯 Pick the fewest tools: the minimum-tool picker',
    '',
    '**Rule: if your coding agent can already do it, you get no tool.** Every extra MCP server costs context, '
    'adds a credential to leak, and makes tool selection worse. Describe a task, or point the picker at a project, and it '
    'tells you, step by step, what your agent can already do and what is worth adding. Configs come from each server\'s official README.',
    '',
    '### Install',
    '',
    'No clone needed. Python 3.9+ and [pipx](https://pipx.pypa.io/) are all it takes, and the picker has no dependencies:',
    '',
    '```bash',
    f'pipx run --spec git+https://github.com/{REPO} toolpick scan .     # works right away, always uses main',
    'pipx install just-enough-tools                                                 # after the first PyPI release',
    'toolpick task "refactor auth and write tests"',
    '```',
    '',
    'Or from a clone, with the same commands:',
    '',
    '```bash',
    'git clone https://github.com/' + REPO + ' && cd ' + NAME,
    'python3 scripts/toolpick.py task "scrape 500 pages from a JS-heavy site, load them into Postgres, post a summary to Slack"',
    'python3 scripts/toolpick.py scan ~/code/my-app            # reads package.json, requirements, compose files, .env.example names',
    'python3 scripts/toolpick.py scan ~/code/my-app --write-mcp  # writes .mcp.json.suggested (never touches .mcp.json)',
    '```',
    '',
    '<details><summary>Example output</summary>',
    '',
    '```text',
    '1. Crawl a site or scrape many pages into structured data  ->  ADD A TOOL',
    '   Native option exists, but your task mentions "js-heavy", which is where a dedicated tool pays off.',
    '   - Firecrawl (OSS + Cloud) ...',
    '2. Query or inspect a SQL database  ->  NO TOOL NEEDED (uses a CLI in the shell)',
    '   How: The agent uses psql / mysql / sqlite3 in the shell with a read-only connection string.',
    '3. Post to Slack, Discord or Teams  ->  NO TOOL NEEDED (uses a CLI in the shell)',
    '   How: For one-way notifications, the agent POSTs to an incoming webhook with curl.',
    '```',
    '',
    '</details>',
    '',
    '**Use it from your coding agent:**',
    '- **Claude Code:** run `sh scripts/install_skill.sh` once. Then in any project, ask *"what tools do I need for this project?"* '
    'Inside this repo, the `/pick-tools` command works too.',
    '- **Codex, Cursor, Gemini CLI, Copilot:** they read [`AGENTS.md`](AGENTS.md) (Cursor also gets `.cursor/rules/`). Pass `--agent codex` and so on so the picker knows each agent\'s built-ins.',
    '- **No terminal?** Use the task box on the [website](' + SITE + '). It runs the same rules in your browser.',
    '',
    'The picker is plain Python with no dependencies. Its rules are data you can improve: [`data/intents.json`](data/intents.json) (tasks), '
    '[`data/signals.json`](data/signals.json) (project scan), [`data/agents.json`](data/agents.json) (built-ins per agent), '
    '[`data/mcp_install.json`](data/mcp_install.json) (verified configs).',
    '',
]
# Examples: real scans of open-source apps (examples/*.md), summarized from the files themselves
ex_rows = []
for f in sorted((ROOT / 'examples').glob('*.md')):
    txt = f.read_text(encoding='utf-8')
    rec = txt.split('## Recommended', 1)[-1].split('## Optional', 1)[0]
    picks = re.findall(r'^\s+-> (.+?)  \(', rec, re.M)
    covered = sorted(set(re.findall(r'Already configured in your MCP config \((\w[\w-]*)\)', txt)))
    ex_rows.append(f"| [{txt.splitlines()[0][2:]}](examples/{f.name}) | {', '.join(picks) or 'nothing'}"
                   f"{' (already has ' + ', '.join(covered) + ')' if covered else ''} |")
if ex_rows:
    lines += ['### Examples', '',
              'Real scans of popular open-source apps with `--agent claude-code`. Each one says why, '
              'and shows everything the picker decided you *don\'t* need.', '',
              '| App | Worth adding |', '|---|---|'] + ex_rows + ['']
lines += [
    '## 🧭 What do you need your agent to do?',
    '',
    '| I need my agent to… | Go to |',
    '|---|---|',
]
cmap = {c['id']: c for c in CATS}
for need, cid in NEEDS:
    c = cmap[cid]
    lines.append(f"| {need} | [{c['title']}](#{anchor(c['title'])}) |")
lines += ['', '## 📑 Contents', '', '- **[🎯 Minimum-tool picker](#-pick-the-fewest-tools-the-minimum-tool-picker)**: describe a task or scan a project']
for g in GROUPS:
    lines.append(f"- **[{g['title']}](#{anchor(g['title'])})**")
    for c in [c for c in CATS if c['group'] == g['id']]:
        lines.append(f"  - [{c['title']}](#{anchor(c['title'])}) · {len(by_cat[c['id']])}")
lines += ['- [Choosing tools: rules of thumb](#-choosing-tools-rules-of-thumb)',
          '- [Contributing](#-contributing) · [Sources](#-sources--acknowledgements) · [License](#-license)', '']
lines += ['## 🏷️ Legend', '',
          '**Pricing:** 🟢 Free · 🟡 Free tier (metered) · 🔵 Paid · 🟣 OSS = open source, self-host · '
          '🟣 OSS + Cloud = open source with a hosted plan.  ',
          '**Tags:** 🔌 MCP server available · 🎖️ official vendor MCP implementation · 🗄️ archived upstream · ⭐ GitHub stars (refreshed weekly).  ',
          '**Start here** = hand-picked shortlist. **Most popular** = top open-source projects by stars. '
          'Each category links to its full list.', '']

for g in GROUPS:
    lines += [f"## {g['title']}", '', f"*{g['blurb']}*", '']
    for c in [c for c in CATS if c['group'] == g['id']]:
        items = by_cat[c['id']]
        feat = [t for t in items if t['featured']]
        lines += [f"### {c['title']}", '', f"{c['blurb']}", '']
        if c['id'] in NATIVE_NOTES:
            lines += [f"> 💡 **Check first:** {NATIVE_NOTES[c['id']]}", '']
        if feat:
            lines += ['**Start here**', '', HEADER] + [row(t) for t in feat] + ['']
        pop = popular(items, 10 if feat else 15)
        if pop:
            lines += ['**Most popular**', '', HEADER] + [row(t) for t in pop] + ['']
        lines += [f"➡️ **[See all {len(items)} {c['title'].lower()} tools](categories/{c['id']}.md)**", '',
                  '<div align="right"><a href="#-contents">↑ back to contents</a></div>', '']

lines += [
    '## 💡 Choosing tools: rules of thumb', '',
    '- **Fewer tools beat more tools.** Tool-selection accuracy drops as the list grows. Start with the smallest set that covers the job.',
    '- **Prefer agent-native search.** APIs such as Tavily, Exa or Jina return page content, saving the agent a fetch-and-parse step.',
    '- **Sandbox anything that executes.** Local shell and REPL tools are fine for prototypes; use E2B, Daytona, Modal or a microVM for real users.',
    '- **Scope credentials tightly.** Read-only database roles and single-channel bot tokens turn a prompt-injection into a non-event.',
    '- **Reach for MCP when you can.** One MCP server works in Claude, ChatGPT, Cursor, VS Code and most frameworks, so you write the integration once.',
    '- **Check the meter.** Free tiers change often; confirm limits on the vendor page before you depend on one.',
    '',
    '## 🤝 Contributing', '',
    'Additions and fixes are welcome! Edit [`data/tools.json`](data/tools.json) (one object per tool) and open a PR, '
    'or [suggest a tool](../../issues/new?template=suggest-tool.yml) with the issue form. '
    'The README, category pages and website are generated by `python3 scripts/build.py`. '
    'See [CONTRIBUTING.md](CONTRIBUTING.md) for the inclusion bar.', '',
    '## 🙏 Sources & acknowledgements', '',
    'This catalog was bootstrapped by merging, de-duplicating and re-categorizing these community lists. '
    'Thank you to their maintainers; many descriptions are adapted from them:', '',
]
for s in CONFIG['sources']:
    lines.append(f"- [{s['name']}](https://github.com/{s['name']}) ({s['license']})")
lines += ['', 'Star counts are refreshed weekly via the GitHub API.', '',
          '## 📄 License', '',
          'The list content is licensed [CC BY 4.0](LICENSE) (it includes material adapted from CC BY 4.0 sources). '
          'Scripts in `scripts/` and the website in `docs/` are [MIT](LICENSE-CODE).', '',
          f'<sub>Last generated {TODAY} · {total:,} tools · {len(CATS)} categories</sub>', '']
(ROOT / 'README.md').write_text('\n'.join(lines), encoding='utf-8')

# --------------------------------------------------------------------------- category pages
cdir = ROOT / 'categories'
cdir.mkdir(exist_ok=True)
for c in CATS:
    items = by_cat[c['id']]
    g = next(g for g in GROUPS if g['id'] == c['group'])
    out = [f"# {c['title']}", '', f"[← Back to the catalog](../README.md#{anchor(c['title'])}) · "
           f"[Search on the website]({SITE}#cat={c['id']})", '', f"*{g['title']}* · {len(items)} tools", '',
           c['blurb'], '']
    feat = [t for t in items if t['featured']]
    if feat:
        out += ['## ★ Start here', '', HEADER] + [row(t) for t in feat] + ['']
    subs = collections.defaultdict(list)
    for t in items:
        if not t['featured']:
            subs[t['subcategory'] or 'More tools'].append(t)
    order = sorted(subs, key=lambda s: (s == 'More tools', s == 'MCP server', -len(subs[s]), s))
    if len(order) > 1:
        out += ['**Jump to:** ' + ' · '.join(f"[{s}](#{anchor(s)}) ({len(subs[s])})" for s in order), '']
    for s in order:
        lst = sorted(subs[s], key=lambda t: (-(t['stars'] or 0), t['name'].lower()))
        out += [f'## {s}', '', HEADER] + [row(t) for t in lst] + ['']
    (cdir / f"{c['id']}.md").write_text('\n'.join(out), encoding='utf-8')

# --------------------------------------------------------------------------- website data
docs = ROOT / 'docs'
docs.mkdir(exist_ok=True)
slim = [{k: t[k] for k in ('name', 'url', 'description', 'category', 'subcategory', 'stars', 'pricing', 'tags', 'featured', 'archived') if k in t}
        for t in tools]
(docs / 'tools.json').write_text(json.dumps({'generated': TODAY, 'repo': REPO, 'groups': GROUPS, 'categories': CATS, 'tools': slim},
                                            ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
# llms.txt: a short, LLM-friendly map of the repo (https://llmstxt.org)
llms = [f'# {TITLE} ({NAME})', '', f'> Catalog of {total:,} tools for AI agents in {len(CATS)} categories, plus a minimum-tool picker '
        '(scripts/toolpick.py) that says which tools a task or project actually needs.', '',
        '## Use', f'- [Picker usage](https://github.com/{REPO}#-pick-the-fewest-tools-the-minimum-tool-picker): python3 scripts/toolpick.py task "<task>" | scan <path> | search "<keywords>"',
        f'- [All tools as JSON]({SITE}tools.json): name, url, description, category, pricing, stars, tags', '',
        '## Categories']
for c in CATS:
    llms.append(f"- {c['title']} ({len(by_cat[c['id']])}): {c['blurb']}")
(ROOT / 'docs').mkdir(exist_ok=True)
(ROOT / 'docs' / 'llms.txt').write_text('\n'.join(llms) + '\n', encoding='utf-8')

# picker knowledge base for the website's task box
pick = {k: json.loads((ROOT / 'data' / f'{k}.json').read_text(encoding='utf-8')) for k in ('intents', 'agents', 'mcp_install')}
(docs / 'picker.json').write_text(json.dumps(pick, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print(f'Built README ({total} tools), {len(CATS)} category pages, docs/tools.json')
