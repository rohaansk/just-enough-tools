# Launch drafts

Nothing here has been posted. Every draft is for you to edit and post yourself.

Facts used below (check them again on launch day):
- 5,866 tools in 35 categories; picker is one standard-library Python file.
- Dogfooding: six popular open-source apps (cal.com, langfuse, twenty, open-webui, vercel/chatbot, the FastAPI full-stack template) each needed 1 or 2 tools. twenty already configures a Playwright MCP, so the picker added only Sentry.
- Install with no clone: `pipx run --spec git+https://github.com/rohaansk/just-enough-tools toolpick scan .`
- Repo: https://github.com/rohaansk/just-enough-tools · Site: https://rohaansk.github.io/just-enough-tools/

---

## Show HN

**Title** (78 characters):

> Show HN: Just Enough Tools – tells your coding agent which MCP servers to skip

**Body** (~150 words):

> The rule behind this project: if your coding agent can already do something (edit code, run git, psql or curl, search the web, read a PDF), you don't add a tool for it. Every extra MCP server costs context, adds a credential to leak, and makes tool selection worse.
>
> `toolpick` applies that rule. Describe a task, or point it at a repo, and it says step by step what your agent already covers and what is actually worth adding. The demo GIF in the README shows both.
>
> I ran it on six well-known apps (cal.com, langfuse, twenty, open-webui, vercel/chatbot, the FastAPI template). Each came out at one or two tools, usually a browser MCP plus Sentry. Dogfooding also found bugs, now fixed: it suggested a second browser server to a repo that already had one.
>
> It's one dependency-free Python file, plus a catalog of 5,866 agent tools in 35 categories: `pipx run --spec git+https://github.com/rohaansk/just-enough-tools toolpick scan .`

---

## X / Twitter thread (4 posts)

**1/**
Most "awesome MCP" lists tell you what to add. I built one that tells you what to skip.

If your coding agent can already do it (code, git, psql, curl, web search, PDFs), you don't need a tool for it.

`toolpick scan .` 👇
[demo GIF]

**2/**
I ran it on six popular open-source apps:
cal.com, langfuse, twenty, open-webui, vercel/chatbot, the FastAPI template.

Each needed 1–2 tools. Usually a browser MCP + Sentry. Postgres, Redis, Docker, GitHub: covered by the CLI your agent already has.

**3/**
Every rule is plain JSON you can read and fix:
- intents.json: tasks → "native" or "add a tool"
- signals.json: what a repo's deps and .env.example names reveal
- mcp_install.json: configs copied from each server's official README

It never reads your real .env.

**4/**
Try it without cloning:
pipx run --spec git+https://github.com/rohaansk/just-enough-tools toolpick scan .

There's also a Claude Code skill, an AGENTS.md for Codex/Cursor/Gemini CLI, and a searchable catalog of 5,866 agent tools:
https://rohaansk.github.io/just-enough-tools/

---

## LinkedIn

> I spent a few weeks cataloguing tools for AI agents (5,866 of them now), and the most useful thing I built ended up being the part that tells you what you don't need.
>
> Coding agents like Claude Code, Codex and Cursor already run git, psql, curl and cloud CLIs, search the web and read PDFs. Adding an MCP server for any of that just costs context and adds another credential to manage.
>
> So Just Enough Tools has a small picker, `toolpick`. Describe a task or point it at a repo, and it separates "your agent already does this" from "worth adding". On six well-known open-source codebases (cal.com, langfuse, twenty, open-webui, Vercel's chatbot, the FastAPI full-stack template), the answer was one or two tools each.
>
> It's open source, has no dependencies, and its rules are plain JSON. Corrections are very welcome.
>
> https://github.com/rohaansk/just-enough-tools

---

## Reddit

### r/ClaudeAI

**Title:** I made a Claude Code skill that tells you which MCP servers you *don't* need

> Before I add an MCP server I now ask one question: can Claude Code already do this with its shell, web search or file reading? Usually it can. psql, gh, curl, docker and the cloud CLIs cover a lot.
>
> So I turned that into a skill plus a small script. In any project, ask "what tools do I need for this project?" and it scans package.json, requirements files, compose files and `.env.example` variable *names* (never the real `.env`). Then it splits the result into Recommended, Optional (only if…) and Already covered.
>
> On cal.com, langfuse, twenty, open-webui, vercel/chatbot and the FastAPI template it recommended 1–2 servers each. Examples with the full output are in the repo.
>
> Install the skill: clone the repo and run `sh scripts/install_skill.sh`. Or try it without installing: `pipx run --spec git+https://github.com/rohaansk/just-enough-tools toolpick scan .`
>
> Feedback on wrong verdicts is the most useful thing you could give me. Every rule is JSON.

### r/LocalLLaMA

**Title:** A dependency-free picker for which tools your agent actually needs (works for local-model agents too)

> If you're giving a local model tools, every tool definition eats context you don't have much of. I built a small picker that tells you which tools an agent setup actually needs, given what it can already do.
>
> - `--agent llm-app` models an LLM inside your own app with no shell or web access. Ask it about "search the web and run Python for users" and it says you need a search API and a sandbox, nothing more.
> - `--has` / `--lacks` let you describe any custom harness, for example `--lacks web_search`.
> - The catalog behind it has 5,866 tools, including plenty of self-hostable ones: SearXNG, Crawl4AI, Docling, Whisper.cpp, Qdrant, Ollama, vLLM.
>
> It's one Python file using only the standard library, and the rules are JSON. `pipx run --spec git+https://github.com/rohaansk/just-enough-tools toolpick task "..." --agent llm-app`
>
> https://github.com/rohaansk/just-enough-tools

---

## Awesome-list submissions (drafts only; don't open these until the gates below are met)

Checked 2026-12-02 by reading each list's CONTRIBUTING. Not suitable: punkpeye/awesome-mcp-servers (lists MCP servers only, and this isn't one) and steven2358/awesome-generative-ai (pull requests restricted to collaborators since 2026-11-20).

### 1. hesreallyhim/awesome-claude-code
- **How:** their web issue form ("Recommend a resource"), filed by you. They don't accept PRs or the `gh` CLI, and recommendations must come from a human.
- **Gate:** the repo must be 14+ days old with ongoing commits (from 2026-12-16), or have 100+ stars. One recommendation at a time.
- **Category:** tooling / skills.
- **Description (one line, no pitch):** Skill and CLI that scans a project and recommends only the MCP servers Claude Code can't replace with its built-in tools.

### 2. travisvn/awesome-claude-skills
- **How:** PR adding one line, under the community skills (or "Tools and utilities") section.
- **Gate:** they ask skill submissions for social proof (stars, users); no SaaS funnels. This project has neither a paid tier nor signup.
- **Line:** `- **[agent-tool-picker](https://github.com/rohaansk/just-enough-tools/tree/main/.claude/skills/agent-tool-picker)** - Decides which MCP servers a task or project actually needs, skipping anything Claude can already do`
- **PR description:** Adds agent-tool-picker, a skill that runs a dependency-free picker before any MCP server is installed. It recommends only tools the agent can't replace with its shell, web or file access. Example scans of six open-source apps are in the repo's examples/ folder.

### 3. VoltAgent/awesome-agent-skills
- **How:** PR titled `Add skill: rohaansk/agent-tool-picker`, added to the end of "Community Skills → Development and Testing" (or "Other").
- **Gate:** they don't take brand-new skills, so wait for real usage. The description must be 10 words or fewer.
- **Line:** `- **[rohaansk/agent-tool-picker](https://github.com/rohaansk/just-enough-tools/tree/main/.claude/skills/agent-tool-picker)** - Recommends only the MCP servers your agent actually needs`
- **PR description:** Adds rohaansk/agent-tool-picker. The skill checks a task or repo and suggests an MCP server only when the agent can't already do the job with its built-ins. MIT licensed, no dependencies.

### 4. kyrolabs/awesome-agents
- **How:** PR (not an issue) adding one entry at the **bottom** of the most relevant section (tools / resources).
- **Gate:** open source (✓), English (✓), maintained (✓), and "demonstrated traction". Their bot closes brand-new repos, so wait for stars and some commit history.
- **Line:** `- [Just Enough Tools](https://github.com/rohaansk/just-enough-tools): Catalog of 5,800+ agent tools with a picker that recommends only what an agent can't already do. ![GitHub Repo stars](https://img.shields.io/github/stars/rohaansk/just-enough-tools?style=social)`
- **PR description:** Adds Just Enough Tools, an open-source catalog of agent tools (35 categories, refreshed weekly) plus a dependency-free picker. For a task or a codebase, it separates what the agent already covers from what's worth adding.

---

## First-week checklist

- [ ] **Day 0, before posting:** watch the README demo GIF and click through the website picker box once more.
- [ ] Set up the PyPI trusted publisher (RELEASING.md), tag `v0.1.0`, and confirm `pipx install just-enough-tools` works. Then drop "after first PyPI release" from the README (`scripts/build.py`).
- [ ] Post Show HN on a weekday morning, US Eastern. Stay around for the first two hours to answer comments, and say what you changed in reply to good criticism.
- [ ] Post the X thread and LinkedIn the same day. Do r/ClaudeAI and r/LocalLLaMA on different days, and read each subreddit's self-promotion rules first.
- [ ] Turn every "it got this wrong" comment into an issue, fix the rule in `data/intents.json` / `data/signals.json` with a regression test, and reply with the commit link.
- [ ] Triage the first broken-links issue (the monthly `links.yml` run): fix the top offenders and leave the long tail.
- [ ] Look at the 23 entries GitHub reports as archived. Decide whether featured ones (Daytona, Flowise, Chainlit, Vanna, LLM Guard, UI-TARS Desktop, Open Deep Research) should stay in "Start here".
- [ ] Check the Monday star-refresh run (`build.yml` schedule) succeeds and its bot commit looks sane.
- [ ] Day 7+: if the repo has traction, submit to the awesome lists above, one at a time, respecting each gate. awesome-claude-code opens 2026-12-16 at the earliest unless the repo passes 100 stars first.
- [ ] Write a short "what I learned from the launch" note in the repo's Discussions, with the wrong verdicts people found and how they were fixed.
