# 🛠️ Just Enough Tools

![Tools](https://img.shields.io/badge/tools-5%2C866-blue)
![Categories](https://img.shields.io/badge/categories-35-orange)
![Updated](https://img.shields.io/badge/updated-2026--12--21-brightgreen)
[![Tests](https://github.com/rohaansk/just-enough-tools/actions/workflows/build.yml/badge.svg)](https://github.com/rohaansk/just-enough-tools/actions/workflows/build.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/license-CC%20BY%204.0%20%2F%20MIT-lightgrey)](#-license)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> **The AI agent tool catalog that tells you what you *don't* need.**
>
> A searchable map of everything your AI agent can plug into: search APIs, scrapers, browsers, sandboxes, databases, MCP servers, frameworks, memory, evals and ready-made agents.

An LLM on its own can only produce text. **Tools** are what let an agent look things up, open a page, run code, query data or send a message. This catalog merges and de-duplicates the best community lists into one place, sorted into **35 categories** with a hand-picked **Start here** shortlist (with pricing) at the top of each. Then it goes one step further: a **picker** that tells you which of them you *don't* need.

### 🔎 [Search all 5,866 tools on the website →](https://rohaansk.github.io/just-enough-tools/)

Filter by category, pricing and MCP support, or sort by GitHub stars. Prefer the terminal? Everything lives in [`data/tools.json`](data/tools.json).

## 🎯 Pick the fewest tools: the minimum-tool picker

**Rule: if your coding agent can already do it, you get no tool.** Every extra MCP server costs context, adds a credential to leak, and makes tool selection worse. Describe a task, or point the picker at a project, and it tells you, step by step, what your agent can already do and what is worth adding. Configs come from each server's official README.

### Install

No clone needed. Python 3.9+ and [pipx](https://pipx.pypa.io/) are all it takes, and the picker has no dependencies:

```bash
pipx run --spec git+https://github.com/rohaansk/just-enough-tools toolpick scan .     # works right away, always uses main
pipx install just-enough-tools                                                 # after the first PyPI release
toolpick task "refactor auth and write tests"
```

Or from a clone, with the same commands:

```bash
git clone https://github.com/rohaansk/just-enough-tools && cd just-enough-tools
python3 scripts/toolpick.py task "scrape 500 pages from a JS-heavy site, load them into Postgres, post a summary to Slack"
python3 scripts/toolpick.py scan ~/code/my-app            # reads package.json, requirements, compose files, .env.example names
python3 scripts/toolpick.py scan ~/code/my-app --write-mcp  # writes .mcp.json.suggested (never touches .mcp.json)
```

<details><summary>Example output</summary>

```text
1. Crawl a site or scrape many pages into structured data  ->  ADD A TOOL
   Native option exists, but your task mentions "js-heavy", which is where a dedicated tool pays off.
   - Firecrawl (OSS + Cloud) ...
2. Query or inspect a SQL database  ->  NO TOOL NEEDED (uses a CLI in the shell)
   How: The agent uses psql / mysql / sqlite3 in the shell with a read-only connection string.
3. Post to Slack, Discord or Teams  ->  NO TOOL NEEDED (uses a CLI in the shell)
   How: For one-way notifications, the agent POSTs to an incoming webhook with curl.
```

</details>

**Use it from your coding agent:**
- **Claude Code:** run `sh scripts/install_skill.sh` once. Then in any project, ask *"what tools do I need for this project?"* Inside this repo, the `/pick-tools` command works too.
- **Codex, Cursor, Gemini CLI, Copilot:** they read [`AGENTS.md`](AGENTS.md) (Cursor also gets `.cursor/rules/`). Pass `--agent codex` and so on so the picker knows each agent's built-ins.
- **No terminal?** Use the task box on the [website](https://rohaansk.github.io/just-enough-tools/). It runs the same rules in your browser.

The picker is plain Python with no dependencies. Its rules are data you can improve: [`data/intents.json`](data/intents.json) (tasks), [`data/signals.json`](data/signals.json) (project scan), [`data/agents.json`](data/agents.json) (built-ins per agent), [`data/mcp_install.json`](data/mcp_install.json) (verified configs).

### Examples

Real scans of popular open-source apps with `--agent claude-code`. Each one says why, and shows everything the picker decided you *don't* need.

| App | Worth adding |
|---|---|
| [calcom/cal.com](examples/cal.com.md) | Chrome DevTools MCP, Sentry MCP (remote) |
| [vercel/chatbot](examples/chatbot.md) | Chrome DevTools MCP |
| [fastapi/full-stack-fastapi-template](examples/full-stack-fastapi-template.md) | Chrome DevTools MCP, Sentry MCP (remote) |
| [langfuse/langfuse](examples/langfuse.md) | Chrome DevTools MCP, Sentry MCP (remote) |
| [open-webui/open-webui](examples/open-webui.md) | Chrome DevTools MCP |
| [twentyhq/twenty](examples/twenty.md) | Sentry MCP (remote) (already has context7, playwright, postgres) |

## 🧭 What do you need your agent to do?

| I need my agent to… | Go to |
|---|---|
| search the web or papers | [Web Search & Research APIs](#web-search--research-apis) |
| read a web page or crawl a site | [Web Scraping & Crawling](#web-scraping--crawling) |
| click around a website or desktop app | [Browser Automation & Computer Use](#browser-automation--computer-use) |
| run code safely | [Code Execution & Sandboxes](#code-execution--sandboxes) |
| query a SQL database or warehouse | [Databases & Data Platforms](#databases--data-platforms) |
| store and search embeddings | [Vector Databases](#vector-databases) |
| read PDFs, Office files or images | [Document Parsing & File Operations](#document-parsing--file-operations) |
| send email, post to Slack, book meetings | [Productivity & Communication](#productivity--communication) |
| work with GitHub, cloud or Kubernetes | [Developer Tools, Cloud & DevOps](#developer-tools-cloud--devops) |
| take payments or pull market data | [Finance, Commerce & Marketing](#finance-commerce--marketing) |
| make images, video or music | [Image, Video & Creative Generation](#image-video--creative-generation) |
| talk and listen | [Voice, Speech & Audio](#voice-speech--audio) |
| see screens and images | [Vision & Multimodal](#vision--multimodal) |
| look up places, routes or weather | [Maps, Location & Travel](#maps-location--travel) |
| use hundreds of tools through one connection | [Tool Platforms, MCP & Skills](#tool-platforms-mcp--skills) |
| follow a playbook or house rules (skills, CLAUDE.md) | [Agent Skills, Rules & Plugins](#agent-skills-rules--plugins) |
| remember things between sessions | [Memory & Context Engineering](#memory--context-engineering) |
| answer questions over my documents | [RAG & Retrieval](#rag--retrieval) |
| work with other agents | [Multi-Agent Orchestration](#multi-agent-orchestration) |
| be traced, tested and evaluated | [Evaluation, Observability & Testing](#evaluation-observability--testing) |
| stay inside guardrails | [Guardrails, Safety & Structured Output](#guardrails-safety--structured-output) |

## 📑 Contents

- **[🎯 Minimum-tool picker](#-pick-the-fewest-tools-the-minimum-tool-picker)**: describe a task or scan a project
- **[🔧 Tools Your Agent Can Call](#-tools-your-agent-can-call)**
  - [Web Search & Research APIs](#web-search--research-apis) · 62
  - [Web Scraping & Crawling](#web-scraping--crawling) · 83
  - [Browser Automation & Computer Use](#browser-automation--computer-use) · 187
  - [Code Execution & Sandboxes](#code-execution--sandboxes) · 70
  - [Databases & Data Platforms](#databases--data-platforms) · 135
  - [Vector Databases](#vector-databases) · 39
  - [Document Parsing & File Operations](#document-parsing--file-operations) · 138
  - [Productivity & Communication](#productivity--communication) · 113
  - [Developer Tools, Cloud & DevOps](#developer-tools-cloud--devops) · 133
  - [Finance, Commerce & Marketing](#finance-commerce--marketing) · 115
  - [Image, Video & Creative Generation](#image-video--creative-generation) · 402
  - [Voice, Speech & Audio](#voice-speech--audio) · 274
  - [Vision & Multimodal](#vision--multimodal) · 170
  - [Maps, Location & Travel](#maps-location--travel) · 26
  - [Science, Health, Legal & Other Domains](#science-health-legal--other-domains) · 29
  - [Tool Platforms, MCP & Skills](#tool-platforms-mcp--skills) · 179
  - [Agent Skills, Rules & Plugins](#agent-skills-rules--plugins) · 584
- **[🧱 Building Blocks](#-building-blocks)**
  - [Agent Frameworks & SDKs](#agent-frameworks--sdks) · 205
  - [Multi-Agent Orchestration](#multi-agent-orchestration) · 111
  - [Memory & Context Engineering](#memory--context-engineering) · 137
  - [RAG & Retrieval](#rag--retrieval) · 91
  - [Workflow Automation & Low-Code Builders](#workflow-automation--low-code-builders) · 153
  - [Models, Gateways & Inference](#models-gateways--inference) · 354
  - [Guardrails, Safety & Structured Output](#guardrails-safety--structured-output) · 132
  - [Evaluation, Observability & Testing](#evaluation-observability--testing) · 146
  - [Deployment & Agent Infrastructure](#deployment--agent-infrastructure) · 101
  - [Agent UIs & Chat Interfaces](#agent-uis--chat-interfaces) · 184
  - [Datasets & Synthetic Data](#datasets--synthetic-data) · 100
- **[🤖 Ready-Made Agents](#-ready-made-agents)**
  - [Coding Agents](#coding-agents) · 408
  - [Research Agents](#research-agents) · 44
  - [Personal Assistants & General Agents](#personal-assistants--general-agents) · 198
  - [Support, Sales & Business Agents](#support-sales--business-agents) · 41
  - [Domain-Specific Agents](#domain-specific-agents) · 143
- **[📚 Learn](#-learn)**
  - [Learning Resources](#learning-resources) · 368
  - [Other Awesome Lists](#other-awesome-lists) · 211
- [Choosing tools: rules of thumb](#-choosing-tools-rules-of-thumb)
- [Contributing](#-contributing) · [Sources](#-sources--acknowledgements) · [License](#-license)

## 🏷️ Legend

**Pricing:** 🟢 Free · 🟡 Free tier (metered) · 🔵 Paid · 🟣 OSS = open source, self-host · 🟣 OSS + Cloud = open source with a hosted plan.  
**Tags:** 🔌 MCP server available · 🎖️ official vendor MCP implementation · 🗄️ archived upstream · ⭐ GitHub stars (refreshed weekly).  
**Start here** = hand-picked shortlist. **Most popular** = top open-source projects by stars. Each category links to its full list.

## 🔧 Tools Your Agent Can Call

*Plug-in capabilities: the things an agent calls in the middle of its reasoning loop.*

### Web Search & Research APIs

Give the agent facts it was not trained on: web search, academic search, and search over your own content.

> 💡 **Check first:** Claude Code, Codex, Cursor and Gemini CLI have built-in web search. Add an API for high volume, full-page results or search inside your own app.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [SearXNG](https://github.com/searxng/searxng) | Self-hosted metasearch engine that aggregates 70+ search services. | 🟣 OSS | 40.7k |
| [Tavily](https://tavily.com) | Search API built for agents; returns cleaned page content, not just links. | 🟡 Free tier | — |
| [Exa](https://exa.ai) | Embeddings-based search engine designed for LLM consumption; neural + keyword modes. | 🟡 Free tier | — |
| [Brave Search API](https://brave.com/search/api) | Independent web index with a privacy-first API. | 🟡 Free tier | — |
| [Serper](https://serper.dev) | Fast, low-cost Google SERP API. | 🟡 Free tier | — |
| [SerpAPI](https://serpapi.com) | Structured real-time results from Google, Bing and dozens of other engines. | 🟡 Free tier | — |
| [Perplexity Sonar API](https://docs.perplexity.ai) | Search-grounded answers with citations through an OpenAI-compatible API. | 🔵 Paid | — |
| [Jina Reader & Search](https://jina.ai/reader) | Prefix any URL or query to get LLM-ready markdown; search and rerank APIs. | 🟡 Free tier | — |
| [DuckDuckGo Search](https://github.com/deedy5/ddgs) | Python library for DuckDuckGo and other engines; no API key needed. | 🟢 Free | 3.1k |
| [arXiv API](https://info.arxiv.org/help/api/index.html) | Search and fetch preprints across physics, CS, maths and more. | 🟢 Free | — |
| [Linkup](https://www.linkup.so) | Web search API for AI with sourced answers; deployable in your own cloud. | 🟡 Free tier | — |
| [Parallel](https://parallel.ai) | Search, extract and deep-research APIs built for agents. | 🟡 Free tier | — |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Research Toolkit](https://github.com/rrrrrredy/research-toolkit) 🔌 | Eight local research workflow tools for task setup, saved progress, stage guidance, configurable report review, and delivery checks. | 🟣 OSS | 301 |
| [MinerU-Ecosystem](https://github.com/opendatalab/MinerU-Ecosystem) 🔌 🎖️ | Convert PDFs, Word and PowerPoint files, images and spreadsheets to Markdown via the MinerU document parsing API. | 🟣 OSS | 240 |
| [octagon-deep-research-mcp](https://github.com/OctagonAI/octagon-deep-research-mcp) 🔌 🎖️ | Deep research agent from Octagon. | 🟣 OSS | 96 |
| [linkedapi-mcp](https://github.com/Linked-API/linkedapi-mcp) 🔌 🎖️ | Control LinkedIn accounts and retrieve real-time LinkedIn data. | 🟣 OSS | 72 |
| [webscraping-ai-mcp-server](https://github.com/webscraping-ai/webscraping-ai-mcp-server) 🔌 🎖️ | Web data extraction and scraping via WebScraping.ai. | 🟣 OSS | 44 |
| [mcp-server-dumplingai](https://github.com/Dumpling-AI/mcp-server-dumplingai) 🔌 🎖️ | Access Dumpling AI's data, web scraping and document conversion APIs. | 🟣 OSS | 30 |
| [string-ai-mcp](https://github.com/usestring/string-ai-mcp) 🔌 🎖️ | Search the web, fetch URLs and map sites as clean Markdown, getting past anti-bot blocks. | 🟣 OSS | 17 |
| [dreamworkhq/mcp](https://github.com/dreamworkhq/mcp) 🔌 🎖️ | Dreamwork job search: browse live listings without a key, rank matches against your resume, generate tailored resumes and cover letters, apply and track applications. | 🟣 OSS | 16 |
| [scrapfly-mcp](https://github.com/scrapfly/scrapfly-mcp) 🔌 🎖️ | Scrapfly web scraping: fetch pages to Markdown or JSON with JavaScript rendering and proxies, take screenshots, extract structured data and drive a cloud browser. | 🟣 OSS | 16 |
| [driflyte-mcp-server](https://github.com/serkan-ozal/driflyte-mcp-server) 🔌 🎖️ | Query and retrieve topic-specific knowledge from recursively crawled and indexed web pages via Driflyte. | 🟣 OSS | 11 |

➡️ **[See all 62 web search & research apis tools](categories/search.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Web Scraping & Crawling

Turn pages and whole sites into clean text or structured data the model can read.

> 💡 **Check first:** For a few pages, built-in web fetch or `curl` is enough; for a one-off crawl, the agent can script Crawl4AI or Scrapy. Hosted crawlers pay off for JS-heavy, bot-protected or recurring jobs.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Firecrawl](https://github.com/firecrawl/firecrawl) | Crawl and scrape whole sites into clean markdown or structured JSON. | 🟣 OSS + Cloud | 222.6k |
| [Crawl4AI](https://github.com/unclecode/crawl4ai) | Open-source, LLM-friendly crawler and scraper. | 🟣 OSS | 89.3k |
| [Jina Reader](https://github.com/jina-ai/reader) | Convert any URL to LLM-friendly input with a simple prefix. | 🟣 OSS + Cloud | 12.3k |
| [ScrapeGraphAI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) | Describe the data you want; an LLM builds the scraping pipeline. | 🟣 OSS + Cloud | 33.2k |
| [Apify](https://apify.com) | Marketplace of 5,000+ ready-made scrapers ("Actors") with an MCP server. | 🟡 Free tier | — |
| [Scrapy](https://github.com/scrapy/scrapy) | Batteries-included Python framework for large crawls. | 🟣 OSS | 66k |
| [Trafilatura](https://github.com/adbar/trafilatura) | Extract main text and metadata from web pages. | 🟣 OSS | 7.4k |
| [Bright Data](https://brightdata.com) | Proxy network, unblocker and scraping APIs for hard targets. | 🔵 Paid | — |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Scrapling](https://github.com/D4Vinci/Scrapling) | An adaptive Web Scraping framework that handles everything from a single request to a. | 🟣 OSS | 110.2k |
| [requests](https://github.com/psf/requests) | Simple, elegant HTTP library for Python scraping and automation. | 🟣 OSS | 54.9k |
| [EasySpider](https://github.com/NaiboWang/EasySpider) | Visual no-code web crawler and data scraping automation software. | 🟣 OSS | 44.9k |
| [cheerio](https://github.com/cheeriojs/cheerio) | Fast jQuery-like library for parsing and manipulating HTML and XML. | 🟣 OSS | 30.6k |
| [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) | Self-hosted web archiving: saves pages as HTML, PDFs, media, and WARC. | 🟣 OSS | 29.2k |
| [crawlee](https://github.com/apify/crawlee) | Crawlee—A web scraping and browser automation library for Node.js to build reliable crawlers. In. | 🟣 OSS | 26.8k |
| [SingleFile](https://github.com/gildas-lormeau/SingleFile) | Saves a complete web page as a single self-contained HTML file. | 🟣 OSS | 23.2k |
| [apify-mcp-server](https://github.com/apify/apify-mcp-server) 🔌 | Official Apify MCP server exposing thousands of web scrapers and crawlers. | 🟣 OSS | 21.8k |
| [jsdom](https://github.com/jsdom/jsdom) | JavaScript implementation of web standards for headless DOM scraping. | 🟣 OSS | 21.8k |
| [maxun](https://github.com/getmaxun/maxun) | Turns any website into a structured API for extraction and monitoring. | 🟣 OSS | 18.7k |

➡️ **[See all 83 web scraping & crawling tools](categories/scraping.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Browser Automation & Computer Use

Drive a real browser or desktop: click, type, navigate, screenshot.

> 💡 **Check first:** Repeatable UI tests can be plain Playwright scripts run in the shell. A browser MCP pays off when the agent needs to explore your running app interactively.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Browser Use](https://github.com/browser-use/browser-use) | Make websites accessible to agents; the most popular open-source browser agent library. | 🟣 OSS + Cloud | 124k |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) 🔌 | Microsoft's MCP server that lets agents drive a browser via accessibility snapshots. | 🟣 OSS | 41.3k |
| [Stagehand](https://github.com/browserbase/stagehand) | AI browser automation framework mixing natural language and code. | 🟣 OSS | 26.4k |
| [Browserbase](https://www.browserbase.com) | Managed headless browsers in the cloud for agents. | 🟡 Free tier | — |
| [Steel](https://github.com/steel-dev/steel-browser) | Open-source browser API built for AI agents. | 🟣 OSS + Cloud | 8.1k |
| [Hyperbrowser](https://www.hyperbrowser.ai) | Cloud browsers with stealth, proxies and CAPTCHA handling. | 🟡 Free tier | — |
| [Skyvern](https://github.com/Skyvern-AI/skyvern) | Automate browser workflows with LLMs and computer vision. | 🟣 OSS + Cloud | 23.7k |
| [Playwright](https://github.com/microsoft/playwright) | Full browser automation: click, type, wait, screenshot. | 🟣 OSS | 103.1k |
| [OpenAI Computer Use / Anthropic Computer Use](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/computer-use-tool) | Model-native tools for controlling a desktop through screenshots. | 🔵 Paid | — |
| [Kernel](https://www.kernel.sh) | Cloud Chromium sessions for web agents, controllable over CDP. | 🟡 Free tier | — |
| [UI-TARS Desktop](https://github.com/bytedance/UI-TARS-desktop) 🗄️ | ByteDance's open multimodal agent stack for computer and browser use. | 🟣 OSS | 39.6k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [scrcpy](https://github.com/Genymobile/scrcpy) | Display and control your Android device. | 🟣 OSS | 158.7k |
| [puppeteer](https://github.com/puppeteer/puppeteer) | Headless Chrome and Firefox automation library for Node.js. | 🟣 OSS | 96k |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) 🔌 | Chrome DevTools for coding agents. | 🟣 OSS | 64k |
| [agent-browser](https://github.com/vercel-labs/agent-browser) | Browser automation CLI for AI agents. | 🟣 OSS | 56.6k |
| [cypress](https://github.com/cypress-io/cypress) | Fast, easy, and reliable end-to-end browser testing framework. | 🟣 OSS | 51.1k |
| [lightpanda-io/browser](https://github.com/lightpanda-io/browser) 🔌 | Fast headless browser designed for AI agents and automation. | 🟣 OSS | 43.6k |
| [obscura](https://github.com/h4ckf0r0day/obscura) | Headless browser purpose-built for agents and scraping. | 🟣 OSS | 42.3k |
| [cua](https://github.com/trycua/cua) | Open-source computer-use stack: drivers, cross-OS VM fleets, models, and benchmarks. | 🟣 OSS | 36.7k |
| [CloakBrowser](https://github.com/CloakHQ/CloakBrowser) | Stealth Chromium with source-level fingerprint patches for bot-free automation. | 🟣 OSS | 36.3k |
| [selenium](https://github.com/SeleniumHQ/selenium) | The W3C WebDriver standard for browser automation that GUI agents build on. | 🟣 OSS | 34.7k |

➡️ **[See all 187 browser automation & computer use tools](categories/browser.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Code Execution & Sandboxes

Run model-written code safely. Prefer an isolated sandbox over the host.

> 💡 **Check first:** On your own machine the agent's shell is the sandbox. Isolated sandboxes matter when running other people's code or production agents.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [E2B](https://github.com/e2b-dev/e2b) | Secure cloud sandboxes purpose-built for running AI-generated code. | 🟣 OSS + Cloud | 15.3k |
| [Daytona](https://github.com/daytonaio/daytona) 🗄️ | Fast, elastic sandboxes for executing AI-generated code. | 🟣 OSS + Cloud | 71.1k |
| [Modal Sandboxes](https://modal.com/docs/guide/sandbox) | Run untrusted code in isolated containers with GPUs on demand. | 🟡 Free tier | — |
| [Riza](https://riza.io) | WASM-isolated code execution API with no host access. | 🟡 Free tier | — |
| [Azure Container Apps dynamic sessions](https://learn.microsoft.com/azure/container-apps/sessions) | Hyper-V isolated sandboxes that spin up per session. | 🔵 Paid | — |
| [Open Interpreter](https://github.com/openinterpreter/openinterpreter) | Natural-language interface that runs code on your machine. | 🟣 OSS | 69.1k |
| [microsandbox](https://github.com/zerocore-ai/microsandbox) | Self-hosted microVM sandboxes for untrusted code. | 🟣 OSS | 9.5k |
| [Vercel Sandbox](https://github.com/vercel/sandbox) | Ephemeral Firecracker microVMs for running untrusted and AI-generated code. | 🟡 Free tier | 250 |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Docker](https://github.com/moby/moby) | Collaborative container platform project behind Docker for isolation. | 🟣 OSS | 72.4k |
| [compose](https://github.com/docker/compose) | Define and run multi-container applications with Docker. | 🟣 OSS | 39.4k |
| [Firecracker](https://github.com/firecracker-microvm/firecracker) | Secure and fast microVMs for serverless sandbox workloads. | 🟣 OSS | 38.6k |
| [NemoClaw](https://github.com/NVIDIA/NemoClaw) | Runs agents such as Hermes and OpenClaw inside NVIDIA OpenShell sandboxes with managed inference. | 🟣 OSS | 23.3k |
| [lima](https://github.com/lima-vm/lima) | Linux virtual machines focused on running containers as isolation. | 🟣 OSS | 22.7k |
| [containerd](https://github.com/containerd/containerd) | Open and reliable container runtime for sandbox execution. | 🟣 OSS | 21.6k |
| [wasmer](https://github.com/wasmerio/wasmer) | Fast and lightweight sandboxes for apps and AI agents. | 🟣 OSS | 21.3k |
| [keploy](https://github.com/keploy/keploy) | Open-source platform for creating safe, isolated production sandboxes for API, integration, and E2E testing. | 🟣 OSS | 20.4k |
| [gVisor](https://github.com/gvisor/gvisor) | Application kernel for containers with strong syscall isolation. | 🟣 OSS | 20.4k |
| [wasmtime](https://github.com/bytecodealliance/wasmtime) | Lightweight, fast, secure WebAssembly runtime for sandboxed code. | 🟣 OSS | 19k |

➡️ **[See all 70 code execution & sandboxes tools](categories/sandbox.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Databases & Data Platforms

Let the agent query real data instead of guessing. Use read-only roles.

> 💡 **Check first:** psql, mysql, sqlite3, mongosh and redis-cli in the shell cover most work. Database MCPs add read-only guardrails and schema tools.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Supabase MCP](https://github.com/supabase/mcp) 🔌 🎖️ | Let agents manage Supabase projects, run SQL and inspect schemas. | 🟣 OSS | 3.1k |
| [Neon](https://neon.com) | Serverless Postgres with branching; popular as an agent backend. | 🟡 Free tier | — |
| [DuckDB](https://github.com/duckdb/duckdb) | In-process analytical SQL over local files. | 🟣 OSS | 44.2k |
| [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) 🔌 | Google's open-source MCP server for Postgres, MySQL, BigQuery, Spanner and more. | 🟣 OSS | 17.3k |
| [Vanna](https://github.com/vanna-ai/vanna) 🗄️ | Text-to-SQL with RAG over your schema. | 🟣 OSS | 23.8k |
| [LangChain SQLDatabase Toolkit](https://python.langchain.com/docs/integrations/tools/sql_database) | Inspect schema and run SQL against any SQLAlchemy source. | 🟣 OSS | — |
| [pandas](https://github.com/pandas-dev/pandas) | Load, reshape and aggregate tabular data in memory. | 🟣 OSS | 50.9k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [elasticsearch](https://github.com/elastic/elasticsearch) | Distributed search and analytics engine. | 🟣 OSS | 79.6k |
| [redis](https://github.com/redis/redis) | In-memory data store for cache and state. | 🟣 OSS | 78.1k |
| [superset](https://github.com/apache/superset) | Data exploration and visualization platform at scale. | 🟣 OSS | 76k |
| [meilisearch](https://github.com/meilisearch/meilisearch) | A lightning-fast search engine API bringing AI-powered hybrid search to your sites and applications. | 🟣 OSS | 60.3k |
| [ClickHouse](https://github.com/ClickHouse/ClickHouse) | A real-time analytics database management system for high-performance queries. | 🟣 OSS | 51.6k |
| [metabase](https://github.com/metabase/metabase) | Open-source BI dashboards anyone can use. | 🟣 OSS | 51k |
| [posthog](https://github.com/PostHog/posthog) 🔌 🎖️ | Product analytics and feature flags, self-hostable. | 🟣 OSS | 41.7k |
| [surrealdb](https://github.com/surrealdb/surrealdb) | Multi-model cloud database in Rust. | 🟣 OSS | 33.5k |
| [cockroach](https://github.com/cockroachdb/cockroach) | Distributed SQL database that scales. | 🟣 OSS | 32.7k |
| [dragonfly](https://github.com/dragonflydb/dragonfly) | Drop-in Redis replacement built for scale. | 🟣 OSS | 32.1k |

➡️ **[See all 135 databases & data platforms tools](categories/databases.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Vector Databases

Store and search embeddings for retrieval and long-term memory.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Pinecone](https://www.pinecone.io) | Fully managed serverless vector database. | 🟡 Free tier | — |
| [Qdrant](https://github.com/qdrant/qdrant) | High-performance vector search engine in Rust. | 🟣 OSS + Cloud | 36.1k |
| [Weaviate](https://github.com/weaviate/weaviate) | Vector database with hybrid search and built-in vectorizers. | 🟣 OSS + Cloud | 17k |
| [Chroma](https://github.com/chroma-core/chroma) | Simple embedding database for AI apps. | 🟣 OSS + Cloud | 29.9k |
| [Milvus](https://github.com/milvus-io/milvus) | Cloud-native vector database built for scale. | 🟣 OSS + Cloud | 46.9k |
| [pgvector](https://github.com/pgvector/pgvector) | Vector similarity search inside Postgres. | 🟣 OSS | 24.1k |
| [LanceDB](https://github.com/lancedb/lancedb) | Embedded, serverless multimodal vector database. | 🟣 OSS + Cloud | 12.1k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [faiss](https://github.com/facebookresearch/faiss) | A library for efficient similarity search and clustering of dense vectors. | 🟣 OSS | 42.2k |
| [turbovec](https://github.com/RyanCodrai/turbovec) | Rust vector index with Python bindings built on TurboQuant compression. | 🟣 OSS | 17.6k |
| [zvec](https://github.com/alibaba/zvec) | A lightweight, lightning-fast, in-process vector database. | 🟣 OSS | 16.4k |
| [LEANN](https://github.com/StarTrail-org/LEANN) | Storage-efficient vector index for running RAG over personal data on a laptop. | 🟣 OSS | 13.9k |
| [sqlite-vec](https://github.com/asg017/sqlite-vec) | SQLite extension that adds vector search and runs anywhere SQLite does. | 🟣 OSS | 8.3k |
| [hnswlib](https://github.com/nmslib/hnswlib) | Header-only C++/Python library for fast approximate nearest neighbors. | 🟣 OSS | 5.4k |
| [SPTAG](https://github.com/microsoft/SPTAG) | Distributed approximate nearest neighbor search library for large-scale vector search. | 🟣 OSS | 5k |
| [infinity](https://github.com/infiniflow/infinity) | AI-native database for LLM applications with vector and full-text search. | 🟣 OSS | 4.8k |
| [objectbox-java](https://github.com/objectbox/objectbox-java) | On-device database for Android and JVM with vector search. | 🟣 OSS | 4.6k |
| [USearch](https://github.com/unum-cloud/USearch) | Fast open-source search and clustering engine for vectors and more. | 🟣 OSS | 4.4k |

➡️ **[See all 39 vector databases tools](categories/vector.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Document Parsing & File Operations

Read PDFs, Office files and images; write outputs back to disk.

> 💡 **Check first:** Claude Code and Gemini CLI read PDFs directly, and MarkItDown or Docling run as libraries. Hosted parsers are for scanned pages, complex tables or batches.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Docling](https://github.com/docling-project/docling) | Convert PDFs, Office files and images into structured documents for gen-AI. | 🟣 OSS | 72.2k |
| [MarkItDown](https://github.com/microsoft/markitdown) 🔌 🎖️ | Convert files and Office documents to Markdown. | 🟣 OSS | 203.3k |
| [Unstructured](https://github.com/Unstructured-IO/unstructured) | ETL for unstructured documents into LLM-ready chunks. | 🟣 OSS + Cloud | 16k |
| [LlamaParse](https://www.llamaindex.ai/llamaparse) | GenAI-native document parser for complex PDFs and tables. | 🟡 Free tier | — |
| [MinerU](https://github.com/opendatalab/MinerU) | High-quality PDF to Markdown/JSON conversion. | 🟣 OSS | 85.5k |
| [Marker](https://github.com/datalab-to/marker) | Convert PDFs to markdown and JSON quickly and accurately. | 🟣 OSS | 41.3k |
| [Filesystem MCP server](https://github.com/modelcontextprotocol/servers) 🔌 | Reference MCP server for scoped file read/write. | 🟣 OSS | 93.1k |
| [Reducto](https://reducto.ai) | Document parsing, extraction and splitting API for complex enterprise files. | 🔵 Paid | — |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF) | 1 PDF Application on GitHub that lets you edit PDFs on any device anywhere. | 🟣 OSS | 99.4k |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | Multilingual OCR toolkit. | 🟣 OSS | 94.8k |
| [tesseract](https://github.com/tesseract-ocr/tesseract) | Tesseract Open Source OCR Engine (main repository). | 🟣 OSS | 78k |
| [pdf.js](https://github.com/mozilla/pdf.js) | PDF rendering in the browser with JavaScript. | 🟣 OSS | 54.3k |
| [paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | Self-hosted document management with OCR. | 🟣 OSS | 49.5k |
| [pandoc](https://github.com/jgm/pandoc) | Universal markup converter. | 🟣 OSS | 47.3k |
| [PDFMathTranslate](https://github.com/PDFMathTranslate/PDFMathTranslate) | AI-powered PDF translation preserving layout; supports Google, DeepL, Ollama, OpenAI. | 🟣 OSS | 39.2k |
| [tesseract.js](https://github.com/naptha/tesseract.js) | Pure Javascript OCR for more than 100 Languages. | 🟣 OSS | 38.9k |
| [OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF) | OCRmyPDF adds an OCR text layer to scanned PDF files, allowing them to be searched. | 🟣 OSS | 35.6k |
| [Unlimited-OCR](https://github.com/baidu/Unlimited-OCR) | Baidu OCR model for one-shot parsing of long documents. | 🟣 OSS | 33.8k |

➡️ **[See all 138 document parsing & file operations tools](categories/documents.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Productivity & Communication

Email, calendar, chat, docs, tickets: the systems teams already live in.

> 💡 **Check first:** Drafting text never needs a tool. Sending, reading or updating things in SaaS apps does: prefer the vendor's official remote MCP.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Gmail API](https://developers.google.com/gmail/api) | Read, draft, search and send mail. | 🟢 Free | — |
| [Google Calendar API](https://developers.google.com/calendar) | Create, move and query events. | 🟢 Free | — |
| [Slack API](https://api.slack.com) | Post messages, read channels, react to events. | 🟢 Free | — |
| [Notion MCP](https://github.com/makenotion/notion-mcp-server) 🔌 | Official MCP server for Notion pages and databases. | 🟣 OSS | 4.8k |
| [Linear MCP](https://linear.app/docs/mcp) | Official remote MCP server to create and triage issues. | 🟢 Free | — |
| [Atlassian MCP](https://github.com/atlassian/atlassian-mcp-server) 🔌 | Official remote MCP for Jira and Confluence. | 🟢 Free | 1.2k |
| [Microsoft Graph](https://learn.microsoft.com/graph/overview) | Outlook, Teams, OneDrive and Office data in one API. | 🔵 Paid | — |
| [Resend](https://resend.com) | Transactional email API for developers. | 🟡 Free tier | — |
| [Twilio](https://www.twilio.com) | SMS, WhatsApp and voice messaging. | 🔵 Paid | — |
| [Cal.com](https://github.com/calcom/cal.com) | Open scheduling infrastructure: availability and bookings. | 🟣 OSS + Cloud | 51k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) | Office suite built for agents to read, edit and automate documents. | 🟣 OSS | 34.2k |
| [univer](https://github.com/dream-num/univer) | Office runtime for agents: spreadsheets, docs, slides and PDF in one place. | 🟣 OSS | 32.7k |
| [n8n-mcp](https://github.com/czlonkowski/n8n-mcp) 🔌 | Build n8n workflows from Claude, Cursor or Windsurf. | 🟣 OSS | 23.4k |
| [xiaohongshu-mcp](https://github.com/xpzouying/xiaohongshu-mcp) 🔌 | MCP server that lets AI agents work with Xiaohongshu (RedNote). | 🟣 OSS | 17.8k |
| [Baileys](https://github.com/WhiskeySockets/Baileys) | WhatsApp Web API for building messaging agents. | 🟣 OSS | 12k |
| [gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) 🔌 | Programmatic access to Gemini Notebook - via command-line interface (CLI), Model Context Protocol (MCP) server, and AI agent skills. | 🟣 OSS | 6.8k |
| [zotero-mcp](https://github.com/54yyyu/zotero-mcp) 🔌 | Zotero MCP: Connects your Zotero research library with Claude and other AI assistants via the Model Context Protocol to discuss papers, get. | 🟣 OSS | 6.5k |
| [mcp-atlassian](https://github.com/sooperset/mcp-atlassian) 🔌 | MCP server for Atlassian tools (Confluence, Jira). | 🟣 OSS | 6.2k |
| [mcp-obsidian](https://github.com/MarkusPfundstein/mcp-obsidian) 🔌 | MCP server that interacts with Obsidian via the Obsidian rest API community plugin. | 🟣 OSS | 4.6k |
| [linkedin-mcp-server](https://github.com/stickerdaniel/linkedin-mcp-server) 🔌 | Open-source MCP server for LinkedIn. Give Claude and any MCP-compatible AI agent access to profiles, companies, jobs, and messages. | 🟣 OSS | 4.6k |

➡️ **[See all 113 productivity & communication tools](categories/productivity.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Developer Tools, Cloud & DevOps

Git hosting, cloud platforms, CI, monitoring and terminals.

> 💡 **Check first:** git, gh, aws, gcloud, kubectl, terraform and wrangler from the shell cover most work. Add an MCP when the agent has no shell or needs scoped access.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [GitHub MCP Server](https://github.com/github/github-mcp-server) 🔌 | GitHub's official MCP server: issues, PRs, code and Actions. | 🟣 OSS | 35.4k |
| [GitLab](https://docs.gitlab.com/api) | Projects, issues and merge requests via REST/GraphQL. | 🟡 Free tier | — |
| [Cloudflare MCP servers](https://github.com/cloudflare/mcp-server-cloudflare) 🔌 🎖️ | Official MCP servers for Workers, DNS, R2 and observability. | 🟣 OSS | 4.6k |
| [AWS MCP Servers](https://github.com/awslabs/mcp) 🔌 🎖️ | Official MCP servers for AWS services and docs. | 🟣 OSS | 10.1k |
| [Sentry MCP](https://github.com/getsentry/sentry-mcp) | Pull issues, errors and traces into an agent. | 🟣 OSS | 1k |
| [Kubernetes MCP Server](https://github.com/containers/kubernetes-mcp-server) 🔌 | Native Go MCP server for Kubernetes and OpenShift. | 🟣 OSS | 2.3k |
| [Context7](https://github.com/upstash/context7) 🔌 | Up-to-date library documentation for coding agents over MCP. | 🟣 OSS + Cloud | 66.8k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [rea](https://github.com/morluto/rea) | Reverse-engineer anything with agents, from app behavior down to native binaries. | 🟣 OSS | 506.5k |
| [rtk](https://github.com/rtk-ai/rtk) | CLI proxy that cuts LLM token consumption by 60-90% on common dev commands. | 🟣 OSS | 90.6k |
| [lazygit](https://github.com/jesseduffield/lazygit) | Terminal UI for reviewing what your agent just did to git. | 🟣 OSS | 84.6k |
| [mitmproxy](https://github.com/mitmproxy/mitmproxy) | Interactive TLS-capable intercepting HTTP proxy for developers. | 🟣 OSS | 47.8k |
| [Pydantic](https://github.com/pydantic/pydantic) | Data validation in Python using type hints; core of most agent frameworks. | 🟣 OSS | 30k |
| [rocketride-server](https://github.com/rocketride-org/rocketride-server) 🔌 | High-performance AI pipeline engine with a C++ core and 50+ Python-extensible nodes. Build, debug, and scale LLM workflows with 13+ model pr. | 🟣 OSS | 19.8k |
| [aicommits](https://github.com/Nutlope/aicommits) | Write git commit messages with AI. | 🟣 OSS | 9.1k |
| [tenacity](https://github.com/jd/tenacity) | Python retry library with exponential backoff for flaky LLM API calls. | 🟣 OSS | 8.9k |
| [git-mcp](https://github.com/idosal/git-mcp) 🔌 | Put an end to code hallucinations! GitMCP is a free, open-source, remote MCP server for any GitHub project. | 🟣 OSS | 8.6k |
| [opencommit](https://github.com/di-sukharev/opencommit) | Generate commit messages with an LLM. | 🟣 OSS | 7.6k |

➡️ **[See all 133 developer tools, cloud & devops tools](categories/devtools.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Finance, Commerce & Marketing

Market data, payments, e-commerce, CRM and marketing APIs.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Stripe Agent Toolkit](https://github.com/stripe/ai) 🔌 | Official Stripe tools and MCP server for payments, invoices and customers. | 🟣 OSS | 2.2k |
| [yfinance](https://github.com/ranaroussi/yfinance) | Historical prices and fundamentals from Yahoo Finance. | 🟣 OSS | 26.2k |
| [OpenBB](https://github.com/OpenBB-finance/OpenBB) | Open-source financial data platform for analysts and agents. | 🟣 OSS | 76.7k |
| [Alpha Vantage](https://www.alphavantage.co) | Stock, FX and crypto market data API (with MCP server). | 🟡 Free tier | — |
| [Financial Datasets](https://www.financialdatasets.ai) | Fundamentals and prices API designed for AI agents. | 🟡 Free tier | — |
| [HubSpot MCP](https://developers.hubspot.com/mcp) | Official MCP server for CRM records. | 🟡 Free tier | — |
| [PayPal Agent Toolkit](https://github.com/paypal/agent-toolkit) 🔌 🎖️ | Official PayPal tools and MCP server for agent payments. | 🟣 OSS | 206 |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [google-ads-meta-ads-mcp](https://github.com/irinabuht12-oss/google-ads-meta-ads-mcp) 🔌 | Google Ads MCP server + Meta Ads MCP (Facebook Ads MCP) + GA4 + Search Console in one hosted remote MCP for Claude, ChatGPT, Cursor & n8n: 2. | 🟣 OSS | 9.8k |
| [atilaahmettaner/tradingview-mcp](https://github.com/atilaahmettaner/tradingview-mcp) 🔌 | TradingView MCP server — real-time market data, technical analysis, screeners & backtesting for Claude, ChatGPT, Cursor & any MCP client. St. | 🟣 OSS | 5.4k |
| [Coinbase AgentKit](https://github.com/coinbase/agentkit) | Give agents crypto wallets and onchain actions. | 🟣 OSS | 1.4k |
| [x402](https://github.com/coinbase/x402) | Open protocol for agents to pay for APIs over HTTP 402. | 🟣 OSS | 190 |
| [dexpaprika-mcp](https://github.com/coinpaprika/dexpaprika-mcp) 🔌 🎖️ | DexPaprika API access: real-time DEX token prices, liquidity pool data and historical OHLCV across many chains. | 🟣 OSS | 123 |
| [alchemy-mcp-server](https://github.com/alchemyplatform/alchemy-mcp-server) 🔌 🎖️ | Interact with Alchemy's blockchain APIs. | 🟣 OSS | 88 |
| [heurist-mesh-mcp-server](https://github.com/heurist-network/heurist-mesh-mcp-server) 🔌 🎖️ | Access Heurist Mesh web3 AI agents for blockchain analysis, smart contract auditing, token metrics, DeFi analysis, NFT valuation and transaction monitoring. | 🟣 OSS | 67 |
| [trade-agent-mcp](https://github.com/Trade-Agent/trade-agent-mcp) 🔌 🎖️ | Trade stocks and crypto on brokerages such as Robinhood, ETrade, Coinbase and Kraken via Trade Agent. | 🟣 OSS | 62 |
| [trading-research-agents](https://github.com/BijectiveLabs/trading-research-agents) 🔌 🎖️ | Read-only research gates from autonomous trading agents with deterministic execution: whether a claimed edge clears the full round-trip cost, whether a trade dataset is… | 🟣 OSS | 58 |
| [hermoso](https://github.com/hermoso-ai/hermoso) 🔌 🎖️ | Ad studio: generate video, image and UGC avatar ads with script, voiceover and music, and research competitor ads in Meta, Google and LinkedIn ad libraries. | 🟣 OSS | 35 |

➡️ **[See all 115 finance, commerce & marketing tools](categories/finance.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Image, Video & Creative Generation

Generate and edit images, video, music, 3D and design assets.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [OpenAI Images API](https://platform.openai.com/docs/guides/image-generation) | Generate and edit images from text. | 🔵 Paid | — |
| [Replicate](https://replicate.com) | Run thousands of open image, video and audio models via API. | 🔵 Paid | — |
| [fal.ai](https://fal.ai) | Fast inference for image and video generation models. | 🔵 Paid | — |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | Node-based diffusion workflow engine with an API. | 🟣 OSS | 152.3k |
| [Runway API](https://docs.dev.runwayml.com) | Video generation and editing models. | 🔵 Paid | — |
| [FFmpeg](https://ffmpeg.org) | The universal tool agents call to cut, convert and stitch media. | 🟣 OSS | — |
| [Figma MCP server](https://help.figma.com/hc/en-us/articles/32132100833559) | Official MCP server that gives agents design context from Figma files. | 🟡 Free tier | — |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Download videos from YouTube and 1000+ sites. | 🟣 OSS | 217.2k |
| [stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | Stable Diffusion web UI. | 🟣 OSS | 165.4k |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | Generates short videos from a topic with an automated LLM workflow. | 🟣 OSS | 150.1k |
| [Open Design](https://github.com/nexu-io/open-design) | Best DeepSeek Harness Design Plugin. The open-source Claude Design alternative. 🖥️ Local-first desktop app. 🖼️ Your coding agent becomes t. | 🟣 OSS | 113k |
| [hyperframes](https://github.com/heygen-com/hyperframes) | HTML-to-video rendering framework built for agents. | 🟣 OSS | 111.4k |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | World's first open-source, agentic video production system. 12 production pipelines, 100+ tools. | 🟣 OSS | 90.2k |
| [upscayl](https://github.com/upscayl/upscayl) | Free open-source AI image upscaler for desktop. | 🟣 OSS | 54.7k |
| [Fooocus](https://github.com/lllyasviel/Fooocus) | Focus on prompting and generating; Midjourney-style UI for SDXL. | 🟣 OSS | 54.1k |
| [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) 🔌 | MCP server and addon that lets LLMs control Blender 3D. | 🟣 OSS | 40.5k |
| [Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI) | Open-source web studio UI for generating AI images and videos across multiple models. | 🟣 OSS | 39.7k |

➡️ **[See all 402 image, video & creative generation tools](categories/media.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Voice, Speech & Audio

Speech-to-text, text-to-speech and real-time voice.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [ElevenLabs](https://elevenlabs.io) | Text-to-speech, voice cloning and conversational voice agents. | 🟡 Free tier | — |
| [Deepgram](https://deepgram.com) | Real-time speech-to-text and TTS APIs. | 🟡 Free tier | — |
| [AssemblyAI](https://www.assemblyai.com) | Speech-to-text with speaker labels and audio intelligence. | 🟡 Free tier | — |
| [OpenAI Realtime API](https://platform.openai.com/docs/guides/realtime) | Low-latency speech-to-speech with tool calling. | 🔵 Paid | — |
| [LiveKit Agents](https://github.com/livekit/agents) | Framework for real-time voice and video agents. | 🟣 OSS + Cloud | 16k |
| [Pipecat](https://github.com/pipecat-ai/pipecat) | Open-source framework for voice and multimodal conversational agents. | 🟣 OSS | 18k |
| [Vapi](https://vapi.ai) | Hosted platform for phone and web voice agents. | 🔵 Paid | — |
| [Whisper](https://github.com/openai/whisper) | Open-source speech recognition model. | 🟣 OSS | 115.3k |
| [Cartesia](https://cartesia.ai) | Real-time text-to-speech models and voice agents. | 🟡 Free tier | — |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [VoiceStudio](https://github.com/debpalash/VoiceStudio) | Fully-local ElevenLabs alternative: cloning, dubbing, dictation, audiobooks. | 🟣 OSS | 132.7k |
| [voicebox](https://github.com/jamiepine/voicebox) | The open-source AI voice studio. Clone, dictate, create. | 🟣 OSS | 63.4k |
| [Real-Time-Voice-Cloning](https://github.com/CorentinJ/Real-Time-Voice-Cloning) | Clone a voice in five seconds to generate arbitrary speech in real-time. | 🟣 OSS | 60.3k |
| [VibeVoice](https://github.com/microsoft/VibeVoice) | Open-Source Frontier Voice AI. | 🟣 OSS | 57.9k |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Port of OpenAI's Whisper model in C/C++. | 🟣 OSS | 56.3k |
| [VoxCPM](https://github.com/OpenBMB/VoxCPM) | Tokenizer-free multilingual text-to-speech model with voice design and cloning. | 🟣 OSS | 44.4k |
| [Handy](https://github.com/cjpais/Handy) | Offline, extensible speech-to-text desktop app. | 🟣 OSS | 43.4k |
| [ChatTTS](https://github.com/2noise/ChatTTS) | A generative speech model for daily dialogue. | 🟣 OSS | 40.1k |
| [Retrieval-based-Voice-Conversion-WebUI](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | Train a voice conversion model on 10 minutes of audio via web UI. | 🟣 OSS | 39.7k |
| [MockingBird](https://github.com/babysor/MockingBird) | Voice cloning tool to generate real-time speech from short audio samples. | 🟣 OSS | 36.8k |

➡️ **[See all 274 voice, speech & audio tools](categories/voice.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Vision & Multimodal

See and reason about images, screens and video.

> 💡 **Check first:** Multimodal agents read screenshots and mockups directly; vision tools are for detection or segmentation at scale.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [OpenAI Vision (GPT models)](https://platform.openai.com/docs/guides/images-vision) | Describe and reason about images. | 🔵 Paid | — |
| [Gemini API](https://ai.google.dev) | Multimodal model API for images, video, audio and PDFs. | 🟡 Free tier | — |
| [Roboflow](https://roboflow.com) | Hosted detection and segmentation models and workflows. | 🟡 Free tier | — |
| [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) | Real-time detection, segmentation and tracking. | 🟣 OSS | 64.4k |
| [OmniParser](https://github.com/microsoft/OmniParser) | Parse screenshots into structured elements for GUI agents. | 🟣 OSS | 25.7k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [opencv](https://github.com/opencv/opencv) | Open source computer vision library for image processing and video analysis. | 🟣 OSS | 92.1k |
| [yolov5](https://github.com/ultralytics/yolov5) | Object detection, instance segmentation and classification in PyTorch, with training and export. | 🟣 OSS | 58.4k |
| [facerecognition](https://github.com/ageitgey/face_recognition) | The simplest facial recognition API for Python and the command line. | 🟣 OSS | 56.9k |
| [supervision](https://github.com/roboflow/supervision) | We write your reusable computer vision tools. | 🟣 OSS | 52.2k |
| [pytorch-image-models](https://github.com/huggingface/pytorch-image-models) | Largest collection of PyTorch image backbones with pretrained weights. | 🟣 OSS | 37.4k |
| [detectron2](https://github.com/facebookresearch/detectron2) | Platform for object detection, segmentation, and visual recognition tasks. | 🟣 OSS | 35k |
| [CLIP](https://github.com/openai/CLIP) | Contrastive image-text model; the backbone of most multimodal retrieval. | 🟣 OSS | 34.7k |
| [insightface](https://github.com/deepinsight/insightface) | State-of-the-art 2D and 3D face analysis toolkit. | 🟣 OSS | 30.5k |
| [MiniCPM-V](https://github.com/OpenBMB/MiniCPM-V) | Pocket-sized multimodal LLM for efficient image and video understanding on phones. | 🟣 OSS | 27.3k |
| [deepface](https://github.com/serengil/deepface) | Lightweight face recognition and facial attribute analysis for Python. | 🟣 OSS | 23.8k |

➡️ **[See all 170 vision & multimodal tools](categories/vision.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Maps, Location & Travel

Geocoding, routing, weather and travel data.

> 💡 **Check first:** Open-Meteo (weather) and Nominatim (geocoding) are free and keyless: plain `curl` works.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Google Maps Platform](https://developers.google.com/maps) | Places, routes, geocoding (with an official MCP server). | 🟡 Free tier | — |
| [Mapbox](https://www.mapbox.com) | Maps, search and navigation APIs (with an MCP server). | 🟡 Free tier | — |
| [OpenStreetMap Nominatim](https://nominatim.org) | Free geocoding on OpenStreetMap data. | 🟢 Free | — |
| [Open-Meteo](https://open-meteo.com) | Free weather forecast API with no key. | 🟢 Free | — |
| [Amadeus for Developers](https://developers.amadeus.com) | Flight, hotel and travel search APIs. | 🟡 Free tier | — |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [geolens](https://github.com/geolens-io/geolens) 🔌 🎖️ | Read-only access to a self-hosted GeoLens geospatial catalog: dataset search, schemas, GeoJSON features, saved maps and sandboxed SQL over PostGIS. | 🟣 OSS | 335 |
| [mcp-server-iplocate](https://github.com/iplocate/mcp-server-iplocate) 🔌 🎖️ | Look up IP geolocation and network information, detect proxies and VPNs, and find abuse contacts using IPLocate.io. | 🟣 OSS | 20 |
| [campertunity/mcp-server](https://github.com/campertunity/mcp-server) 🔌 🎖️ | Search campgrounds worldwide on Campertunity, check availability and get booking links. | 🟣 OSS | 17 |
| [gondola-mcp](https://github.com/gondola-ai/gondola-mcp) 🔌 🎖️ | Cash and award (points) rates side by side for hotels, flights and rental cars, with cents-per-point valuations, loyalty balances, rate alerts and booking. | 🟣 OSS | 13 |
| [luxembourg-mcp](https://github.com/amirdaraee/luxembourg-mcp) 🔌 🎖️ | Luxembourg public data: laws, statistics, live parking and traffic, weather alerts, environment, parliament, geodata, GTFS stops and the open-data catalogue. | 🟣 OSS | 9 |
| [gridpin](https://github.com/gridpin/gridpin) 🔌 🎖️ | Offline geocoding and reverse geocoding from one local file per country (BR, DE, ES, FR, IT, NL, RS); no API key, queries stay on the machine. | 🟣 OSS | 8 |
| [ipgeolocation-io-mcp](https://github.com/IPGeolocation/ipgeolocation-io-mcp) 🔌 🎖️ | Official IPGeolocation.io MCP server with 17 tools for IP geolocation, company information, ASN and network data, IP security (VPN, proxy, Tor, bot, hosting and spam… | 🟣 OSS | 6 |
| [hemmabo-mcp-server](https://github.com/HemmaBo-se/hemmabo-mcp-server) 🔌 🎖️ | Direct booking for vacation rentals: discover a host's domain, verify signed stay offers, check live availability and prices, and book with the host. | 🟣 OSS | 5 |
| [aviation-data-mcp](https://github.com/flight-master-dast/aviation-data-mcp) 🔌 🎖️ | Flight Master DAST aviation data: flight status, route search, onboard comfort, delay and cancellation risk, airport weather and flight trajectories. | 🟣 OSS | 2 |
| [catastrogpsmcp](https://github.com/TheHiddenPandaDev/catastro_gps_mcp) 🔌 🎖️ | Official cadastral parcels in 29 European countries plus the Basque and Navarre foral cadastres: look up by reference, point or postal address and get location, area… | 🟣 OSS | 2 |

➡️ **[See all 26 maps, location & travel tools](categories/location.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Science, Health, Legal & Other Domains

Specialised data sources and tools for particular fields.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [PubMed E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25501) | Search 35M+ biomedical citations and abstracts. | 🟢 Free | — |
| [Wikipedia API](https://www.mediawiki.org/wiki/API:Main_page) | Look up and summarize encyclopedia articles. | 🟢 Free | — |
| [Wolfram\|Alpha API](https://products.wolframalpha.com/api) | Computation and curated knowledge for maths and science. | 🟡 Free tier | — |
| [Semantic Scholar API](https://www.semanticscholar.org/product/api) | Academic paper search, citations and authors. | 🟢 Free | — |
| [CourtListener API](https://www.courtlistener.com/help/api) | US case law and court opinions. | 🟢 Free | — |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [three-live](https://github.com/google/three-live) 🔌 🎖️ | Compile, lint, simulate (60 Hz), and render headless 4-up 3D contact sheets from Three.js to GLB, USDZ, Android (Filament / Jetpack XR), iOS/visionOS (RealityKit), and… | 🟣 OSS | 637 |
| [ChatSpatial](https://github.com/cafferychen777/ChatSpatial) 🔌 | Spatial transcriptomics analysis: cell annotation, deconvolution, spatial statistics and visualization. | 🟣 OSS | 51 |
| [librejustice](https://github.com/librejustice/librejustice) 🔌 🎖️ | French and European case law (Conseil d'État, Cour de cassation, ECHR, CJEU and more) linked to point-in-time consolidated legal texts, with hybrid search. | 🟣 OSS | 43 |
| [opengenes-mcp](https://github.com/longevity-genie/opengenes-mcp) 🔌 🎖️ | Query the OpenGenes database for aging and longevity research. | 🟣 OSS | 21 |
| [synergy-age-mcp](https://github.com/longevity-genie/synergy-age-mcp) 🔌 🎖️ | Query the SynergyAge database of synergistic and antagonistic genetic interactions in longevity. | 🟣 OSS | 10 |
| [openephemeris-MCP](https://github.com/openephemeris/openephemeris-MCP) 🔌 🎖️ | Astrology from the NASA JPL DE440 ephemeris: natal, synastry, progressions, transit search, Human Design, Vedic, BaZi and astrocartography. | 🟣 OSS | 6 |
| [odds-api-mcp-server](https://github.com/odds-api-io/odds-api-mcp-server) 🔌 🎖️ | Official Odds-API.io server: real-time and historical sports betting odds from 365+ bookmakers across 34 sports, with events, value bets, arbitrage and dropping odds. | 🟣 OSS | 4 |
| [wellness-project-mcp](https://github.com/turnnoblindeye/wellness-project-mcp) 🔌 🎖️ | Read workouts, sleep, nutrition and recovery data from Apple Health, Fitbit, Oura and Google Health Connect, with inline chart widgets. | 🟣 OSS | 4 |
| [orbit-sentinel-mcp](https://github.com/viventine-space/orbit-sentinel-mcp) 🔌 🎖️ | Search FCC, ITU, UNOOSA and FAA space regulatory filings via Orbit Sentinel: semantic search, entity dossiers, spectrum holdings, launch licenses and alerts. | 🟣 OSS | 2 |
| [horizOn-mcp](https://github.com/ProjectMakersDE/horizOn-mcp) 🔌 🎖️ | Official server for the horizOn game backend: player auth, leaderboards, cloud saves, remote config, gift codes, crash reports and feedback, docs and quickstarts for… | 🟣 OSS | 1 |

➡️ **[See all 29 science, health, legal & other domains tools](categories/domain-data.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Tool Platforms, MCP & Skills

Protocols, SDKs, registries and hubs that hand an agent hundreds of tools at once.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Model Context Protocol](https://modelcontextprotocol.io) 🔌 | Open standard for connecting agents to tools and data; SDKs in every major language. | 🟣 OSS | — |
| [Composio](https://github.com/ComposioHQ/composio) | 250+ authenticated tool integrations for agents, with managed OAuth. | 🟣 OSS + Cloud | 31.7k |
| [Arcade](https://www.arcade.dev) | Tool-calling platform with auth for Gmail, Slack, GitHub and more. | 🟡 Free tier | — |
| [Zapier MCP](https://zapier.com/mcp) 🔌 | Connect agents to 10,000+ apps through MCP with managed OAuth. | 🟡 Free tier | — |
| [FastMCP](https://github.com/PrefectHQ/fastmcp) 🔌 | The fast, Pythonic way to build MCP servers and clients. | 🟣 OSS | 29.1k |
| [MCP Registry](https://github.com/modelcontextprotocol/registry) 🔌 | Official community registry of MCP servers. | 🟣 OSS | 7.6k |
| [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) 🔌 | The largest list of MCP servers (5,000+). | 🟢 Free | 99.4k |
| [Toolhouse](https://toolhouse.ai) | Hosted tool infrastructure for agents. | 🟡 Free tier | — |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Agent-Reach](https://github.com/Panniantong/Agent-Reach) | Agent internet capability layer connecting AI agents to live web services. | 🟣 OSS | 122.7k |
| [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | Make any software agent-native by wrapping it as a CLI. | 🟣 OSS | 75.1k |
| [python-sdk](https://github.com/modelcontextprotocol/python-sdk) | Official Python SDK. | 🟣 OSS | 25.2k |
| [Microsoft: MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) 🔌 | Curriculum on MCP fundamentals. | 🟣 OSS | 17.9k |
| [hexstrike-ai](https://github.com/0x4m4/hexstrike-ai) 🔌 | MCP server that lets AI agents run 150+ cybersecurity tools for pentesting and bug bounty work. | 🟣 OSS | 16.2k |
| [typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) | Official TypeScript SDK. | 🟣 OSS | 14k |
| [nango](https://github.com/NangoHQ/nango) | Integration platform that connects agents and products to 1,000 APIs with OAuth handling. | 🟣 OSS | 13.5k |
| [GhidraMCP](https://github.com/LaurieWired/GhidraMCP) 🔌 | MCP Server for Ghidra. | 🟣 OSS | 12.4k |
| [fastapimcp](https://github.com/tadata-org/fastapi_mcp) 🔌 | Exposes FastAPI endpoints as authenticated MCP tools. | 🟣 OSS | 12k |
| [pal-mcp-server](https://github.com/BeehiveInnovations/pal-mcp-server) 🔌 | MCP server that unifies Claude Code, Gemini CLI and Codex CLI with multiple model providers. | 🟣 OSS | 11.9k |

➡️ **[See all 179 tool platforms, mcp & skills tools](categories/integrations.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Agent Skills, Rules & Plugins

Packaged know-how an agent loads on demand: SKILL.md packs, CLAUDE.md/AGENTS.md rules, subagents and plugins.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Agent Skills specification](https://github.com/agentskills/agentskills) | Open specification for the SKILL.md format used across agents. | 🟣 OSS | 28.3k |
| [Anthropic Skills](https://github.com/anthropics/skills) | Anthropic's official Agent Skills examples, including document skills. | 🟣 OSS | 210.5k |
| [Superpowers](https://github.com/obra/superpowers) | Agentic skills framework and development methodology (brainstorm → plan → TDD → review). | 🟣 OSS | 341.7k |
| [spec-kit](https://github.com/github/spec-kit) | Toolkit to help you get started with Spec-Driven Development. | 🟣 OSS | 156.5k |
| [agent-skills](https://github.com/addyosmani/agent-skills) | Production-grade engineering skills from Addy Osmani. | 🟣 OSS | 126k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [mattpocock/skills](https://github.com/mattpocock/skills) | Matt Pocock's engineering skills from his own agents directory. | 🟣 OSS | 354.4k |
| [ECC](https://github.com/affaan-m/ECC) | Harness performance-optimization system: skills, instincts, evals. | 🟣 OSS | 326.1k |
| [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | A single CLAUDE.md distilled from Karpathy's guidance. | 🟣 OSS | 242.4k |
| [ponytail](https://github.com/DietrichGebert/ponytail) | Makes the agent think like the laziest senior dev: YAGNI, stdlib first, shortest diff. | 🟣 OSS | 217.6k |
| [agency-agents](https://github.com/msitarzewski/agency-agents) | Specialized agent personas covering engineering, design, marketing and more. | 🟣 OSS | 177.1k |
| [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Agent skill with design intelligence for building UI/UX across platforms. | 🟣 OSS | 166.4k |
| [gstack](https://github.com/garrytan/gstack) | Garry Tan's opinionated Claude Code toolset. | 🟣 OSS | 145.2k |
| [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | DESIGN.md files from popular design systems for coding agents to follow. | 🟣 OSS | 143.6k |
| [taste-skill](https://github.com/Leonxlnx/taste-skill) | Gives your AI good taste; stops boring, generic output. | 🟣 OSS | 132k |
| [impeccable](https://github.com/pbakaus/impeccable) | Design language that makes coding agents better at frontend design. | 🟣 OSS | 129.2k |

➡️ **[See all 584 agent skills, rules & plugins tools](categories/skills.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

## 🧱 Building Blocks

*Frameworks and infrastructure for building, running and shipping your own agents.*

### Agent Frameworks & SDKs

Libraries for writing your own single agents.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [LangGraph](https://github.com/langchain-ai/langgraph) | Stateful agents as graphs with memory and human-in-the-loop. | 🟣 OSS + Cloud | 46.6k |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | Lightweight multi-agent SDK with handoffs and guardrails. | 🟣 OSS | 31.5k |
| [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) | Build agents on the harness that powers Claude Code. | 🟣 OSS | 8.8k |
| [Google ADK](https://github.com/google/adk-python) | Google's code-first Agent Development Kit. | 🟣 OSS | 22.8k |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Type-safe agent framework from the Pydantic team. | 🟣 OSS | 21.9k |
| [Mastra](https://github.com/mastra-ai/mastra) | TypeScript framework for agents, workflows, RAG and evals. | 🟣 OSS | 30.3k |
| [smolagents](https://github.com/huggingface/smolagents) | Minimal agents that write code as actions. | 🟣 OSS | 30.9k |
| [Vercel AI SDK](https://github.com/vercel/ai) | TypeScript toolkit for AI apps and agents. | 🟣 OSS | 28.7k |
| [Agno](https://github.com/agno-agi/agno) | Fast framework and runtime for agents with memory and knowledge. | 🟣 OSS | 43.6k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [LangChain](https://github.com/langchain-ai/langchain) | The original LLM application framework and integration ecosystem. | 🟣 OSS | 151k |
| [DSPy](https://github.com/stanfordnlp/dspy) | Program, don't prompt: optimize prompts and weights declaratively. | 🟣 OSS | 39.6k |
| [AgentScope](https://github.com/agentscope-ai/agentscope) | Build agents you can see, understand and trust. | 🟣 OSS | 37.8k |
| [openai-python](https://github.com/openai/openai-python) | Official Python SDK for the OpenAI API. | 🟣 OSS | 32.4k |
| [LangChain Deep Agents](https://github.com/langchain-ai/deepagents) | The batteries-included agent harness. | 🟣 OSS | 32.1k |
| [harness2](https://github.com/google-research/harness2) | Framework that optimizes the prompts, tools, memory and orchestration around a model. | 🟣 OSS | 31.6k |
| [Semantic Kernel](https://github.com/microsoft/semantic-kernel) | Microsoft's SDK for building LLM agents into .NET, Python, and Java apps. | 🟣 OSS | 28.9k |
| [dsh-superagent](https://github.com/deepseek-ai/dsh-superagent-prototype) | Towards a more autonomous agent system: the DeepSeek Harness super-agent prototype. | 🟣 OSS | 25.6k |
| [openworker](https://github.com/andrewyng/openworker) | Andrew Ng's open agentic-worker framework. | 🟣 OSS | 24.1k |
| [go-micro](https://github.com/micro/go-micro) | Go framework for building agents, tools and services. | 🟣 OSS | 23.1k |

➡️ **[See all 205 agent frameworks & sdks tools](categories/frameworks.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Multi-Agent Orchestration

Coordinate teams of agents: roles, handoffs, graphs and swarms.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [CrewAI](https://github.com/crewAIInc/crewAI) | Orchestrate role-playing agents that work as a crew. | 🟣 OSS + Cloud | 62.1k |
| [AutoGen / AG2](https://github.com/ag2ai/ag2) | Conversational multi-agent framework (community AutoGen successor). | 🟣 OSS | 5.1k |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Successor to AutoGen and Semantic Kernel for Python and .NET. | 🟣 OSS | 447 |
| [CAMEL](https://github.com/camel-ai/camel) | Role-playing multi-agent framework for research and production. | 🟣 OSS | 18.1k |
| [MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Agents role-play a software company. | 🟣 OSS | 71.8k |
| [A2A Protocol](https://github.com/a2aproject/A2A) | Open protocol for agent-to-agent communication. | 🟣 OSS | 27k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Paperclip](https://github.com/paperclipai/paperclip) | The open-source app everyone uses to manage agents at work. | 🟣 OSS | 123.5k |
| [MiroFish](https://github.com/666ghj/MiroFish) | A simple and universal swarm intelligence engine, predicting anything. | 🟣 OSS | 88.6k |
| [Ruflo](https://github.com/ruvnet/ruflo) | Agent harness for deploying multi-player swarms and autonomous workflows. | 🟣 OSS | 84.9k |
| [multica](https://github.com/multica-ai/multica) | Make humans and AI agents work as one team; open-source and self-hostable. | 🟣 OSS | 61.2k |
| [OpenManus](https://github.com/FoundationAgents/OpenManus) | Open-source generalist multi-agent framework. | 🟣 OSS | 59.1k |
| [CowAgent](https://github.com/zhayujie/CowAgent) | Open-source super AI assistant and self-evolving agent harness. | 🟣 OSS | 48.4k |
| [buzz](https://github.com/block/buzz) | Hive-mind communication platform for coordinating agent swarms. | 🟣 OSS | 38.2k |
| [ChatDev](https://github.com/OpenBMB/ChatDev) | ChatDev 2.0: Dev All through LLM-powered Multi-Agent Collaboration. | 🟣 OSS | 35k |
| [Swarm](https://github.com/openai/swarm) | Educational framework for ergonomic, lightweight multi-agent orchestration. | 🟣 OSS | 22.3k |
| [owl](https://github.com/camel-ai/owl) | Optimized workforce learning for general multi-agent assistance. | 🟣 OSS | 20.2k |

➡️ **[See all 111 multi-agent orchestration tools](categories/multi-agent.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Memory & Context Engineering

Persistent memory, knowledge graphs and context management.

> 💡 **Check first:** For a coding agent, a well-kept CLAUDE.md / AGENTS.md is the memory layer. Memory products are for apps whose own agents need per-user memory.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Mem0](https://github.com/mem0ai/mem0) | Memory layer that persists across sessions. | 🟣 OSS + Cloud | 70.8k |
| [Zep / Graphiti](https://github.com/getzep/graphiti) | Temporal knowledge graphs for agent memory. | 🟣 OSS + Cloud | 33.7k |
| [Letta](https://github.com/letta-ai/letta) | Stateful agents with long-term memory (formerly MemGPT). | 🟣 OSS + Cloud | 25.8k |
| [Cognee](https://github.com/topoteretes/cognee) 🔌 | Memory for agents built on knowledge graphs + vectors. | 🟣 OSS | 34.1k |
| [LangMem](https://github.com/langchain-ai/langmem) | Long-term memory primitives for LangGraph agents. | 🟣 OSS | 1.8k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Graphify](https://github.com/Graphify-Labs/graphify) | Turn a codebase plus its docs, schemas and PDFs into a queryable graph. | 🟣 OSS | 163.5k |
| [claude-mem](https://github.com/thedotmack/claude-mem) | Persistent cross-session context for Claude Code and other agents. | 🟣 OSS | 123.7k |
| [Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | Interactive knowledge graphs from any code. | 🟣 OSS | 97.3k |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 20% fewer tokens. | 🟣 OSS | 82.4k |
| [codegraph](https://github.com/colbymchenry/codegraph) | Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini. | 🟣 OSS | 80.7k |
| [Hindsight](https://github.com/vectorize-io/hindsight) 🔌 | Hindsight: agent memory that learns from outcomes. | 🟣 OSS | 75.6k |
| [MemPalace](https://github.com/MemPalace/mempalace) | The best-benchmarked open-source AI memory system. And it's free. | 🟣 OSS | 61.1k |
| [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) 🔌 | Code intelligence MCP server that indexes codebases into a persistent graph. | 🟣 OSS | 50.2k |
| [GitNexus](https://github.com/abhigyanpatwari/GitNexus) | GitNexus: The Zero-Server Code Intelligence Engine. | 🟣 OSS | 49.3k |
| [OpenViking](https://github.com/volcengine/OpenViking) | Self-evolving Context Database for AI Agents. Unify Agent Memory, Knowledge RAG and Skills. | 🟣 OSS | 43.9k |

➡️ **[See all 137 memory & context engineering tools](categories/memory.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### RAG & Retrieval

Indexing, retrieval and reranking pipelines.

> 💡 **Check first:** For a repo or a folder of docs, grep and read beat a vector database. RAG stacks are for large corpora or RAG features in your app.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [LlamaIndex](https://github.com/run-llama/llama_index) | Data framework for agents over your documents. | 🟣 OSS + Cloud | 53.3k |
| [Haystack](https://github.com/deepset-ai/haystack) | Production pipelines for RAG and agents. | 🟣 OSS | 27.3k |
| [RAGFlow](https://github.com/infiniflow/ragflow) | RAG engine with deep document understanding. | 🟣 OSS | 95.8k |
| [GraphRAG](https://github.com/microsoft/graphrag) | Graph-based retrieval from Microsoft Research. | 🟣 OSS | 37.2k |
| [Cohere Rerank](https://cohere.com/rerank) | Hosted reranking model to boost retrieval quality. | 🟡 Free tier | — |
| [LightRAG](https://github.com/HKUDS/LightRAG) | Simple, fast graph-enhanced RAG. | 🟣 OSS | 41.3k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Pathway](https://github.com/pathwaycom/pathway) | Python ETL framework for stream processing, real-time analytics, LLM pipelines, and RAG. | 🟣 OSS | 61.8k |
| [serviette](https://github.com/pathwaycom/serviette) | Ready-to-run cloud templates for RAG, AI pipelines, and enterprise search with live data. | 🟣 OSS | 58.6k |
| [Private GPT](https://github.com/zylon-ai/private-gpt) 🔌 | Complete API layer for private AI applications on local models: RAG, skills, tools, MCP. | 🟣 OSS | 57.7k |
| [open-notebook](https://github.com/lfnovo/open-notebook) | An Open Source implementation of Notebook LM with more flexibility and features. | 🟣 OSS | 43.1k |
| [PageIndex](https://github.com/VectifyAI/PageIndex) | PageIndex: Document Index for Vectorless, Reasoning-based RAG. | 🟣 OSS | 41.4k |
| [WeKnora](https://github.com/Tencent/WeKnora) | LLM knowledge platform that turns documents into queryable RAG and agent workflows. | 🟣 OSS | 39.8k |
| [quivr](https://github.com/The-Vibe-Company/quivr) | Opiniated RAG for integrating GenAI in your apps 🧠 Focus on your product rather than the RAG. | 🟣 OSS | 39.7k |
| [onyx](https://github.com/onyx-dot-app/onyx) | Open Source AI Platform - AI Chat with advanced features that works with every LLM. | 🟣 OSS | 33.9k |
| [RAGTechniques](https://github.com/NirDiamant/RAG_Techniques) | Advanced RAG techniques, each with runnable code. | 🟣 OSS | 30.8k |
| [FastGPT](https://github.com/labring/FastGPT) | FastGPT is a knowledge-based platform built on the LLMs, offers a comprehensive suite of. | 🟣 OSS | 30.2k |

➡️ **[See all 91 rag & retrieval tools](categories/rag.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Workflow Automation & Low-Code Builders

Visual builders and workflow engines for agent pipelines.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [n8n](https://github.com/n8n-io/n8n) | Workflow automation with native AI agent nodes; 400+ integrations. | 🟣 OSS + Cloud | 214.9k |
| [Dify](https://github.com/langgenius/dify) | Platform for agentic workflows with a visual builder. | 🟣 OSS + Cloud | 163.5k |
| [Langflow](https://github.com/langflow-ai/langflow) | Visual builder for agents and AI workflows. | 🟣 OSS + Cloud | 157.4k |
| [Flowise](https://github.com/FlowiseAI/Flowise) 🗄️ | Drag-and-drop LLM flows and agents. | 🟣 OSS + Cloud | 55.6k |
| [Temporal](https://github.com/temporalio/temporal) | Durable execution for long-running agent workflows. | 🟣 OSS + Cloud | 25.2k |
| [Activepieces](https://github.com/activepieces/activepieces) 🔌 | Open-source Zapier alternative with MCP support. | 🟣 OSS + Cloud | 26.2k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [n8n-workflows](https://github.com/Zie619/n8n-workflows) | Large searchable archive of n8n workflows. | 🟣 OSS | 57.7k |
| [huginn](https://github.com/huginn/huginn) | Agents that monitor and act on your behalf. | 🟣 OSS | 50.8k |
| [xstate](https://github.com/statelyai/xstate) | State machines, statecharts, and actors for complex app logic. | 🟣 OSS | 30.7k |
| [kestra](https://github.com/kestra-io/kestra) | Declarative orchestration platform with AI steps. | 🟣 OSS | 30.6k |
| [sim](https://github.com/simstudioai/sim) | Collaborative workspace to build, deploy, and monitor AI agents. | 🟣 OSS | 30.3k |
| [celery](https://github.com/celery/celery) | Distributed task queue for Python with scheduling and retries. | 🟣 OSS | 29.4k |
| [awesome-n8n-templates](https://github.com/enescingoz/awesome-n8n-templates) | 280+ ready-to-use n8n workflow templates for email, chat, AI agents, RAG and DevOps. | 🟣 OSS | 26.9k |
| [dapr](https://github.com/dapr/dapr) | Portable runtime for distributed apps with workflow orchestration. | 🟣 OSS | 26.3k |
| [Prefect](https://github.com/PrefectHQ/prefect) | Workflow orchestration for resilient data and agent pipelines. | 🟣 OSS | 24.4k |
| [node-red](https://github.com/node-red/node-red) | Low-code visual programming for event-driven applications. | 🟣 OSS | 24k |

➡️ **[See all 153 workflow automation & low-code builders tools](categories/workflow.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Models, Gateways & Inference

LLM APIs, routers, gateways, local runners and open models.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [OpenRouter](https://openrouter.ai) | One API for hundreds of models with fallbacks and routing. | 🔵 Paid | — |
| [LiteLLM](https://github.com/BerriAI/litellm) | Call 100+ LLM APIs in OpenAI format; proxy with budgets. | 🟣 OSS | 65.4k |
| [Ollama](https://github.com/ollama/ollama) | Run open models locally with one command. | 🟣 OSS | 190.9k |
| [vLLM](https://github.com/vllm-project/vllm) | High-throughput LLM serving engine. | 🟣 OSS | 99.3k |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | LLM inference in C/C++ on almost any hardware. | 🟣 OSS | 140.1k |
| [Groq](https://groq.com) | Very fast inference for open models. | 🟡 Free tier | — |
| [Portkey Gateway](https://github.com/Portkey-AI/gateway) | AI gateway with routing, retries and guardrails. | 🟣 OSS + Cloud | 13.5k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [tensorflow](https://github.com/tensorflow/tensorflow) | Google's open-source machine learning framework. | 🟣 OSS | 200.3k |
| [transformers](https://github.com/huggingface/transformers) | The model library; everything starts here. | 🟣 OSS | 170.1k |
| [pytorch](https://github.com/pytorch/pytorch) | Tensors and neural networks in Python with GPU acceleration. | 🟣 OSS | 106.2k |
| [DeepSeek V3/R1](https://github.com/deepseek-ai/DeepSeek-V3) | 68x cheaper. Strong reasoning. V4 Lite in preview. | 🟣 OSS | 105.1k |
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute) | Never stop coding. Free MIT AI gateway: one endpoint, 375 providers (150+ free), 1,400+ models. Works with Claude Code, Codex, Cursor,. | 🟣 OSS | 95.4k |
| [unsloth](https://github.com/unslothai/unsloth) | Fine-tune and run LLMs locally, fast and memory-efficient. | 🟣 OSS | 84.9k |
| [GPT4All](https://github.com/nomic-ai/gpt4all) | OSS local chat. Consumer hardware. | 🟣 OSS | 77.3k |
| [LlamaFactory](https://github.com/hiyouga/LlamaFactory) | Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024). | 🟣 OSS | 76.7k |
| [freellmapi](https://github.com/tashfeenahmed/freellmapi) | Stack 34 free-tier providers behind one /v1 endpoint. | 🟣 OSS | 67.7k |
| [Strata](https://github.com/Niko1221/Strata) | One-click local inference engine for Qwen models with OpenAI and Anthropic APIs. | 🟣 OSS | 67.2k |

➡️ **[See all 354 models, gateways & inference tools](categories/models.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Guardrails, Safety & Structured Output

Validate inputs and outputs, enforce schemas and policies.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Guardrails AI](https://github.com/guardrails-ai/guardrails) | Validators for LLM inputs and outputs. | 🟣 OSS | 7.7k |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Programmable rails for conversational systems. | 🟣 OSS | 7.7k |
| [Instructor](https://github.com/567-labs/instructor) | Structured outputs from LLMs with Pydantic. | 🟣 OSS | 14.2k |
| [Outlines](https://github.com/dottxt-ai/outlines) | Guaranteed structured generation. | 🟣 OSS | 16.1k |
| [LLM Guard](https://github.com/protectai/llm-guard) 🗄️ | Security toolkit: prompt-injection and PII scanners. | 🟣 OSS | 3.2k |
| [garak](https://github.com/NVIDIA/garak) | LLM vulnerability scanner for red-teaming. | 🟣 OSS | 11.5k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [strix](https://github.com/usestrix/strix) | Open-source AI penetration testing tool to find and fix your app’s vulnerabilities. | 🟣 OSS | 81.5k |
| [shannon](https://github.com/KeygraphHQ/shannon) | Shannon is an AI pentester for web applications and APIs. It analyzes your source code. | 🟣 OSS | 55k |
| [iFixAi](https://github.com/ifixai-ai/iFixAi) | Independent auditing platform for AI agents and models. | 🟣 OSS | 47.4k |
| [langextract](https://github.com/google/langextract) | Extracts structured information from text with precise source grounding. | 🟣 OSS | 39.8k |
| [pentagi](https://github.com/vxcontrol/pentagi) | Autonomous AI agents for penetration testing. | 🟣 OSS | 36.6k |
| [Guidance](https://github.com/guidance-ai/guidance) | Microsoft's language for structured, constrained LLM generation. | 🟣 OSS | 21.8k |
| [semgrep](https://github.com/semgrep/semgrep) 🔌 🎖️ | Scan code for security vulnerabilities using Semgrep. | 🟣 OSS | 18.4k |
| [codex-security](https://github.com/openai/codex-security) | OpenAI's Codex Security CLI and TypeScript SDK for finding, validating, and fixing security vulnerabilities. | 🟣 OSS | 14.8k |
| [presidio](https://github.com/data-privacy-stack/presidio) | PII detection, redaction and anonymization for text and images. | 🟣 OSS | 12.4k |
| [baml](https://github.com/BoundaryML/baml) | Structured-output language for building reliable LLM agents. | 🟣 OSS | 9.7k |

➡️ **[See all 132 guardrails, safety & structured output tools](categories/guardrails.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Evaluation, Observability & Testing

Trace, test, benchmark and monitor agents.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Langfuse](https://github.com/langfuse/langfuse) | Open-source tracing, evals and prompt management. | 🟣 OSS + Cloud | 38.9k |
| [LangSmith](https://www.langchain.com/langsmith) | Tracing and evaluation from the LangChain team. | 🟡 Free tier | — |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix) | OpenTelemetry-based tracing and evaluation. | 🟣 OSS + Cloud | 12.7k |
| [Braintrust](https://www.braintrust.dev) | Evals, logging and prompt playground. | 🟡 Free tier | — |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Test and red-team prompts, agents and RAG. | 🟣 OSS | 28.7k |
| [DeepEval](https://github.com/confident-ai/deepeval) | Pytest-style evaluation framework for LLM apps. | 🟣 OSS | 20.4k |
| [AgentOps](https://github.com/AgentOps-AI/agentops) | Session replays and cost tracking for agents. | 🟣 OSS + Cloud | 6k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [netdata#Netdata](https://github.com/netdata/netdata) 🔌 🎖️ | Discovery, exploration, reporting and root cause analysis over Netdata metrics, logs, systems, containers, processes and network connections. | 🟣 OSS | 82k |
| [grafana](https://github.com/grafana/grafana) | Dashboards and alerting for metrics, logs and traces. | 🟣 OSS | 78.6k |
| [signoz](https://github.com/SigNoz/signoz) | Open-source APM and observability with OpenTelemetry. | 🟣 OSS | 32.9k |
| [opik](https://github.com/comet-ml/opik) | Open-source LLM evaluation and observability platform. | 🟣 OSS | 23.7k |
| [jaeger](https://github.com/jaegertracing/jaeger) | CNCF distributed tracing platform; the standard trace backend for production systems. | 🟣 OSS | 23.5k |
| [evals](https://github.com/openai/evals) | OpenAI's eval framework and registry. | 🟣 OSS | 20k |
| [ragas](https://github.com/vibrantlabsai/ragas) | Evaluation metrics for RAG pipelines. | 🟣 OSS | 16.7k |
| [RagaAI-Catalyst](https://github.com/raga-ai-hub/RagaAI-Catalyst) | Python SDK for Agent AI Observability, Monitoring and Evaluation Framework. Includes features. | 🟣 OSS | 16.2k |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | Standard framework for few-shot LLM evaluation. | 🟣 OSS | 14.7k |
| [pinpoint](https://github.com/pinpoint-apm/pinpoint) | APM tool for large-scale distributed systems monitoring. | 🟣 OSS | 13.9k |

➡️ **[See all 146 evaluation, observability & testing tools](categories/observability.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Deployment & Agent Infrastructure

Host, serve, scale and secure agents in production.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Modal](https://modal.com) | Serverless compute and GPUs for agents and models. | 🟡 Free tier | — |
| [Cloudflare Agents](https://github.com/cloudflare/agents) | Build and deploy stateful agents on Workers. | 🟡 Free tier | 6.3k |
| [LangGraph Platform](https://www.langchain.com/langgraph-platform) | Managed deployment for long-running agents. | 🔵 Paid | — |
| [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore) | Runtime, memory, identity and gateway for agents on AWS. | 🔵 Paid | — |
| [Trigger.dev](https://github.com/triggerdotdev/trigger.dev) | Background jobs and durable AI tasks in TypeScript. | 🟣 OSS + Cloud | 17k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Airflow](https://github.com/apache/airflow) | The de-facto platform for orchestrating ML and data pipelines in production. | 🟣 OSS | 48k |
| [ray](https://github.com/ray-project/ray) | Ray is an AI compute engine. Ray consists of a core distributed runtime and a set of AI Libraries for accelerating ML workloads. | 🟣 OSS | 44.6k |
| [FastChat](https://github.com/lm-sys/FastChat) | Open platform for training, serving, and evaluating large language models. | 🟣 OSS | 39.5k |
| [conductor](https://github.com/conductor-oss/conductor) | Conductor is an event driven agentic workflow engine providing durable and highly resilient execution engine for applications and AI Agents. | 🟣 OSS | 32.6k |
| [mlflow](https://github.com/mlflow/mlflow) | The open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams of. | 🟣 OSS | 29.3k |
| [faas](https://github.com/openfaas/faas) | Serverless functions made simple, on Kubernetes or faasd. | 🟣 OSS | 26.3k |
| [argo-cd](https://github.com/argoproj/argo-cd) | GitOps continuous delivery for Kubernetes; how agents ship to clusters. | 🟣 OSS | 24.9k |
| [marimo](https://github.com/marimo-team/marimo) | A reactive notebook for Python — run reproducible experiments, query with SQL, execute as a. | 🟣 OSS | 24k |
| [onnx](https://github.com/onnx/onnx) | Open standard format for portable, interoperable ML models. | 🟣 OSS | 21.9k |
| [sealos](https://github.com/labring/sealos) | Kubernetes-based cloud platform that deploys projects from GitHub or an AI coding agent. | 🟣 OSS | 18.4k |

➡️ **[See all 101 deployment & agent infrastructure tools](categories/deploy.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Agent UIs & Chat Interfaces

Front-ends, chat UIs and generative UI kits.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [CopilotKit](https://github.com/CopilotKit/CopilotKit) | React components and AG-UI protocol for agent front-ends. | 🟣 OSS + Cloud | 39.4k |
| [assistant-ui](https://github.com/assistant-ui/assistant-ui) | React components for AI chat. | 🟣 OSS | 13.7k |
| [Open WebUI](https://github.com/open-webui/open-webui) | Self-hosted chat UI for local and cloud models. | 🟣 OSS | 161.7k |
| [LibreChat](https://github.com/danny-avila/LibreChat) | Multi-provider ChatGPT-style app with agents and MCP. | 🟣 OSS | 48.4k |
| [Chainlit](https://github.com/Chainlit/chainlit) 🗄️ | Build conversational AI apps in Python. | 🟣 OSS | 12.5k |
| [Streamlit](https://github.com/streamlit/streamlit) | Data and AI apps in pure Python. | 🟣 OSS | 46.9k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [next.js](https://github.com/vercel/next.js) | The React framework most production AI apps are built and deployed on. | 🟣 OSS | 144.1k |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | Accessible React component standard behind most production AI chat frontends. | 🟣 OSS | 131.2k |
| [fastapi](https://github.com/fastapi/fastapi) | The backend most Python agents are served from. | 🟣 OSS | 105.6k |
| [odysseus](https://github.com/odysseus-dev/odysseus) | Self-hosted AI workspace. | 🟣 OSS | 96.5k |
| [worldmonitor](https://github.com/koala73/worldmonitor) | Real-time global intelligence dashboard with AI-powered news aggregation and geopolitical monitoring. | 🟣 OSS | 95.9k |
| [NextChat](https://github.com/ChatGPTNextWeb/NextChat) | Zero-config AI chat assistant. No API key needed — sign up and instantly chat with GPT-5. | 🟣 OSS | 89k |
| [LobeChat](https://github.com/lobehub/lobehub) | LobeHub is your Chief Agent Operator, organizing your agents into 7×24 operations by hiring. | 🟣 OSS | 86.8k |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | Next-gen knowledge base with an AI copilot. | 🟣 OSS | 83.2k |
| [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | AI collaborative workspace; open Notion alternative. | 🟣 OSS | 80.7k |
| [Anything LLM](https://github.com/Mintplex-Labs/anything-llm) | Stop renting your intelligence. Own it with AnythingLLM. Everything you need for a powerful local-first agent experience. | 🟣 OSS | 69.5k |

➡️ **[See all 184 agent uis & chat interfaces tools](categories/ui.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Datasets & Synthetic Data

Data for training, fine-tuning and evaluating agents.

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [polars](https://github.com/pola-rs/polars) | Blazing-fast DataFrame library for Python and Rust. | 🟣 OSS | 40.8k |
| [spaCy](https://github.com/explosion/spaCy) | Industrial-strength NLP pipelines in Python. | 🟣 OSS | 34.2k |
| [label-studio](https://github.com/HumanSignal/label-studio) | Label Studio is a multi-type data labeling and annotation tool with standardized output format. | 🟣 OSS | 28.9k |
| [pytorchgeometric](https://github.com/pyg-team/pytorch_geometric) | Graph neural networks in PyTorch. | 🟣 OSS | 24.2k |
| [airbyte](https://github.com/airbytehq/airbyte) | Open-source ELT platform with 600+ data connectors. | 🟣 OSS | 22.6k |
| [datasets](https://github.com/huggingface/datasets) | The largest hub of ready-to-use datasets for AI models with fast, easy-to-use and efficient data manipulation tools. | 🟣 OSS | 22.3k |
| [faker](https://github.com/joke2k/faker) | Library for generating realistic fake data in Python. | 🟣 OSS | 19.6k |
| [cvat](https://github.com/cvat-ai/cvat) | Computer Vision Annotation Tool (CVAT) is a leading platform for building high-quality visual. | 🟣 OSS | 17.3k |
| [labelme](https://github.com/wkentaro/labelme) | Image annotation with polygons and AI-assisted labeling. | 🟣 OSS | 16.4k |
| [OpenMetadata](https://github.com/open-metadata/OpenMetadata) | Data catalog and governance platform that supplies context to AI assistants and agents. | 🟣 OSS | 16.1k |
| [languagetool](https://github.com/languagetool-org/languagetool) | Grammar and style checker for 30+ languages. | 🟣 OSS | 15.4k |
| [easy-dataset](https://github.com/ConardLi/easy-dataset) | Tool for building datasets for LLM fine-tuning, RAG and evaluation. | 🟣 OSS | 15.2k |
| [nltk](https://github.com/nltk/nltk) | Python toolkit for natural language processing with text-processing libraries and corpora. | 🟣 OSS | 14.8k |
| [flair](https://github.com/flairNLP/flair) | NLP framework with state-of-the-art sequence labeling. | 🟣 OSS | 14.4k |
| [dask](https://github.com/dask/dask) | Parallel computing library scaling Python data workflows. | 🟣 OSS | 14k |

➡️ **[See all 100 datasets & synthetic data tools](categories/data.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

## 🤖 Ready-Made Agents

*Agents and products you can use or fork as-is.*

### Coding Agents

IDE, terminal and autonomous software-engineering agents.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Claude Code](https://github.com/anthropics/claude-code) | Anthropic's agentic coding tool in the terminal. | 🔵 Paid | 160k |
| [OpenAI Codex CLI](https://github.com/openai/codex) | Lightweight coding agent in your terminal. | 🟣 OSS | 139.5k |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli) | Google's open-source terminal AI agent. | 🟣 OSS | 110.2k |
| [OpenCode](https://github.com/anomalyco/opencode) | Open-source, provider-agnostic coding agent. | 🟣 OSS | 235k |
| [Aider](https://github.com/Aider-AI/aider) | AI pair programming in your terminal. | 🟣 OSS | 50.6k |
| [Cline](https://github.com/cline/cline) | Autonomous coding agent in VS Code. | 🟣 OSS | 72.3k |
| [OpenHands](https://github.com/OpenHands/OpenHands) | Open platform for autonomous software engineering agents. | 🟣 OSS + Cloud | 96k |
| [Cursor](https://cursor.com) | AI-first code editor with background agents. | 🟡 Free tier | — |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [OpenClaw](https://github.com/openclaw/openclaw) | Cross-platform agent that operates the OS, not just the editor. | 🟣 OSS | 396.6k |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | Plugin-first agent harness from DeepSeek. | 🟣 OSS | 298.3k |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | Self-improving general-purpose agent with a large skills ecosystem. | 🟣 OSS | 275.1k |
| [Orca](https://github.com/stablyai/orca) | Agentic Development Environment for running fleets of parallel coding agents. | 🟣 OSS | 201.5k |
| [claw-code](https://github.com/ultraworkers/claw-code) | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyCodex, developed and maintained with no human intervention. | 🟣 OSS | 194.2k |
| [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) | The project that started the autonomous-agent wave; now a platform for building agents. | 🟣 OSS | 188.7k |
| [cc-switch](https://github.com/farion1231/cc-switch) | Desktop switcher for Claude Code, Codex, OpenCode and friends. | 🟣 OSS | 163k |
| [pi](https://github.com/earendil-works/pi) | AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI. | 🟣 OSS | 128k |
| [t3code](https://github.com/pingdotgg/t3code) | Mobile, web and desktop control surface for the coding agents on your machine. | 🟣 OSS | 107.4k |
| [zed](https://github.com/zed-industries/zed) | High-performance editor with built-in agentic coding. | 🟣 OSS | 97.4k |

➡️ **[See all 408 coding agents tools](categories/coding-agents.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Research Agents

Deep-research and analysis agents.

**Start here**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [GPT Researcher](https://github.com/assafelovic/gpt-researcher) | Autonomous agent for deep research reports with citations. | 🟣 OSS | 31.3k |
| [Open Deep Research](https://github.com/langchain-ai/open_deep_research) 🗄️ | Configurable open-source deep research agent. | 🟣 OSS | 12.7k |
| [STORM](https://github.com/stanford-oval/storm) | Writes Wikipedia-style articles from internet research. | 🟣 OSS | 32.1k |
| [DeerFlow](https://github.com/bytedance/deer-flow) | ByteDance deep-research and super-agent framework. | 🟣 OSS | 86.7k |
| [Vane (formerly Perplexica)](https://github.com/ItzCrazyKns/Vane) | Open-source, self-hostable AI answering engine. | 🟣 OSS | 38.6k |

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [gptacademic](https://github.com/binary-husky/gpt_academic) | LLM interface optimized for paper reading and writing. | 🟣 OSS | 71.8k |
| [BettaFish](https://github.com/666ghj/BettaFish) | Multi-agent public opinion analysis system built from scratch without agent frameworks. | 🟣 OSS | 42.9k |
| [DB-GPT](https://github.com/eosphoros-ai/DB-GPT) | Open-source agentic AI data assistant for the next generation of AI + Data products. | 🟣 OSS | 20.4k |
| [DeepResearch](https://github.com/Alibaba-NLP/DeepResearch) | Tongyi Deep Research, an open-source web research agent. | 🟣 OSS | 20.2k |
| [WrenAI](https://github.com/Canner/WrenAI) | Text-to-SQL GenBI that turns natural-language questions into SQL, charts and dashboards. | 🟣 OSS | 18.6k |
| [data-formulator](https://github.com/microsoft/data-formulator) | Interactive AI-powered data analysis tool to connect, explore and visualize data. | 🟣 OSS | 17.8k |
| [scira](https://github.com/zaidmukaddam/scira) | Minimalistic AI-powered search engine that finds information on the web and cites sources. | 🟣 OSS | 12k |
| [feynman](https://github.com/Companion-Inc/feynman) | Open-source CLI research agent for literature review and arXiv paper work. | 🟣 OSS | 10.3k |
| [local-deep-research](https://github.com/LearningCircuit/local-deep-research) | Local deep research assistant supporting self-hosted LLMs and many search sources. | 🟣 OSS | 9.9k |
| [morphic](https://github.com/miurla/morphic) | AI-powered search engine with a generative UI. | 🟣 OSS | 9.4k |

➡️ **[See all 44 research agents tools](categories/research-agents.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Personal Assistants & General Agents

General-purpose and personal agents.

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [career-ops](https://github.com/career-ops-hq/career-ops) | AI job-search agent that scores listings, tailors CVs, tracks applications. | 🟣 OSS | 89.8k |
| [ppt-master](https://github.com/hugohe3/ppt-master) | Agentic workflow that generates fully editable PowerPoint presentations. | 🟣 OSS | 86k |
| [ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) | The job search that runs on your machine: an AI job application framework built on Claude Code that evaluates postings, tailors CVs and writes cover letters. | 🟣 OSS | 76.7k |
| [airi](https://github.com/moeru-ai/airi) | Self-hosted AI companion with voice, avatars and game-playing abilities. | 🟣 OSS | 52.5k |
| [nanobot](https://github.com/HKUDS/nanobot) | Ultra-lightweight, open-source, self-hosted personal AI agent framework in Python with WebUI. | 🟣 OSS | 50.9k |
| [AstrBot](https://github.com/AstrBotDevs/AstrBot) | AI agent assistant and development framework integrating many messaging platforms. | 🟣 OSS | 48.7k |
| [OpenHuman](https://github.com/tinyhumansai/openhuman) | Local-first personal AI agent harness with persistent memory. | 🟣 OSS | 43.3k |
| [mindshub](https://github.com/mindsdb/mindshub) | Unified workspace where open-source AI models automate real work. | 🟣 OSS | 39.9k |
| [QwenPaw](https://github.com/agentscope-ai/QwenPaw) | Personal AI assistant workstation deployable locally or in the cloud. | 🟣 OSS | 38.6k |
| [Khoj-ai](https://github.com/khoj-ai/khoj) | Your AI second brain. Self-hostable. Get answers from the web or your docs. Build custom agents. | 🟣 OSS | 38.5k |
| [zeroclaw](https://github.com/zeroclaw-labs/zeroclaw) | Rust infrastructure for a small, autonomous personal AI assistant that runs on any OS. | 🟣 OSS | 33.9k |
| [meetily](https://github.com/Zackriya-Solutions/meetily) | Local, privacy-first meeting note taker with live Whisper and Parakeet transcription. | 🟣 OSS | 33.6k |
| [OpenMausBot](https://github.com/milind-soni/OpenMausBot) | Open-source Grok Bot alternative with a virtual machine that bots can use. | 🟣 OSS | 33k |
| [nanoclaw](https://github.com/nanocoai/nanoclaw) | A lightweight alternative to OpenClaw that runs in containers for security. | 🟣 OSS | 31.3k |
| [AiToEarn](https://github.com/yikart/AiToEarn) | AI content creation and auto-publishing across social platforms. | 🟣 OSS | 30.8k |

➡️ **[See all 198 personal assistants & general agents tools](categories/assistants.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Support, Sales & Business Agents

Customer support, CRM, sales and back-office agents.

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [postiz-app](https://github.com/gitroomhq/postiz-app) | The ultimate agentic social media scheduling tool. | 🟣 OSS | 44.3k |
| [chatwoot](https://github.com/chatwoot/chatwoot) | Open-source omnichannel live chat and support desk. | 🟣 OSS | 41.7k |
| [LangBot](https://github.com/langbot-app/LangBot) | Platform for building agentic bots on Discord, Slack, Telegram, WeChat, DingTalk, QQ and more. | 🟣 OSS | 26.5k |
| [kirara-ai](https://github.com/lss233/kirara-ai) | Multimodal chatbot supporting multiple messaging platforms, web search, and workflows. | 🟣 OSS | 19.7k |
| [hubot](https://github.com/hubotio/hubot) | A customizable life embetterment robot. | 🟣 OSS | 16.8k |
| [chatgpttelegrambot](https://github.com/father-bot/chatgpt_telegram_bot) | Feature-rich ChatGPT Telegram bot frontend. | 🟣 OSS | 5.6k |
| [builderbot](https://github.com/codigoencasa/builderbot) | A framework for building WhatsApp chatbots using AI. | 🟣 OSS | 3k |
| [vercel/chat](https://github.com/vercel/chat) | TypeScript chat layer for building bots and agents across Slack, Discord, Teams and Google Chat. | 🟣 OSS | 2.5k |
| [openilink-hub](https://github.com/openilink/openilink-hub) | Self-hosted WeChat bot platform with app marketplace and multi-platform support. | 🟣 OSS | 1.6k |
| [chatgpt-plugin](https://github.com/ikechan8370/chatgpt-plugin) | Intelligent chat plugin for the Yunzai-bot ecosystem. | 🟣 OSS | 1.1k |
| [crisphive-mcp](https://github.com/crisphive/crisphive-mcp) 🔌 🎖️ | Field-service dispatch and technician scheduling: book jobs against live availability, quote and confirm, and reschedule around emergencies. | 🟣 OSS | 3 |
| [mcp-bridge](https://github.com/asyntai/mcp-bridge) 🔌 🎖️ | Manage your website's Asyntai AI support agent: knowledge base, agent instructions, conversations and leads, live visitor replies and plan usage. | 🟣 OSS | 1 |

➡️ **[See all 41 support, sales & business agents tools](categories/business-agents.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Domain-Specific Agents

Agents for finance, health, security, science, games and more.

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [TradingAgents](https://github.com/TauricResearch/TradingAgents) | Multi-agent LLM financial-trading framework; a good study in role-specialized agents. | 🟣 OSS | 127k |
| [autoresearch](https://github.com/karpathy/autoresearch) | AI agents autonomously running research on single-GPU LLM training. | 🟣 OSS | 102.7k |
| [dailystockanalysis](https://github.com/ZhuLinsen/daily_stock_analysis) | LLM-driven multi-market stock analysis with market data, news, a dashboard and scheduled alerts. | 🟣 OSS | 78k |
| [DeepTutor](https://github.com/HKUDS/DeepTutor) | DeepTutor: Lifelong Personalized Tutoring. https://deeptutor.info/. | 🟣 OSS | 68.6k |
| [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund) | Multi-agent hedge fund: analyst, researcher, risk, and portfolio manager agents. | 🟣 OSS | 65.2k |
| [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | Claude Code skill suite covering the full academic research pipeline. | 🟣 OSS | 61.4k |
| [qlib](https://github.com/microsoft/qlib) | Qlib is an AI-oriented Quant investment platform that aims to use AI tech to empower Quant. | 🟣 OSS | 51.3k |
| [Kronos](https://github.com/shiyu-coder/Kronos) | Foundation model for the language of financial markets. | 🟣 OSS | 50.5k |
| [OpenMAIC](https://github.com/THU-MAIC/OpenMAIC) | Multi-agent interactive classroom for immersive learning. | 🟣 OSS | 48.4k |
| [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) | Personal trading agent with multi-agent teams. | 🟣 OSS | 41.4k |
| [FinceptTerminal](https://github.com/Fincept-Corporation/FinceptTerminal) | Finance terminal with market analytics, research and AI agents. | 🟣 OSS | 34.9k |
| [TradingAgents-CN](https://github.com/hsliuping/TradingAgents-CN) | Chinese-enhanced multi-agent LLM framework for financial trading analysis, based on TradingAgents. | 🟣 OSS | 33.4k |
| [JobsApplierAIAgent](https://github.com/feder-cr/Jobs_Applier_AI_Agent) | AI job application bot: automated job search and job hunting, auto-apply to resume-matching jobs while you sleep. | 🟣 OSS | 32.9k |
| [open-seo](https://github.com/every-app/open-seo) 🔌 | Open-source Semrush/Ahrefs alternative with an SEO agent and MCP support. | 🟣 OSS | 31.1k |
| [lerobot](https://github.com/huggingface/lerobot) | Hugging Face library of models, datasets and tools for real-world robotics: train and deploy robot control policies. | 🟣 OSS | 29.6k |

➡️ **[See all 143 domain-specific agents tools](categories/domain-agents.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

## 📚 Learn

*Courses, guides and other curated lists.*

### Learning Resources

Courses, cookbooks, tutorials and reference architectures.

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [prompts.chat](https://github.com/f/prompts.chat) | F.k.a. Awesome ChatGPT Prompts. Share, discover, and collect prompts from the community. Free. | 🟣 OSS | 180.5k |
| [awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 100+ open-source agent, skill and RAG apps. | 🟣 OSS | 148.8k |
| [Microsoft GenAI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | 21 lessons on building with generative AI. | 🟣 OSS | 125.8k |
| [LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | Implement a ChatGPT-like LLM in PyTorch from scratch, step by step. | 🟣 OSS | 110.3k |
| [ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) | 12 weeks, 26 lessons, 52 quizzes, classic Machine Learning for all. | 🟣 OSS | 92.9k |
| [hello-agents](https://github.com/datawhalechina/hello-agents) | Chinese tutorial on agent principles and practice, building agents from scratch. | 🟣 OSS | 90.5k |
| [llm-course](https://github.com/mlabonne/llm-course) | LLM roadmap with Colab notebooks. | 🟣 OSS | 85.9k |
| [ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | Learn it, build it, ship it. | 🟣 OSS | 83.8k |
| [Microsoft: AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | 18 lessons on building agents. | 🟣 OSS | 83.8k |
| [Prompt Engineering Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | Guides, papers, lessons, notebooks and resources for prompt engineering, context engineering, RAG, and AI Agents. | 🟣 OSS | 81k |
| [OpenAI Cookbook](https://github.com/openai/openai-cookbook) | Examples and guides for using the OpenAI API. | 🟣 OSS | 78.6k |
| [minimind](https://github.com/jingyaogong/minimind) | Train a 64M-parameter LLM from scratch in just 2h! | 🟣 OSS | 77.7k |
| [claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | From vibe coding to agentic engineering. | 🟣 OSS | 74.7k |
| [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) | 12-week AI curriculum. | 🟣 OSS | 72.1k |
| [annotateddeeplearningpaperimplementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations) | Paper implementations with line-by-line notes. | 🟣 OSS | 67.9k |

➡️ **[See all 368 learning resources tools](categories/learning.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

### Other Awesome Lists

More curated lists worth following.

**Most popular**

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [awesome-machine-learning](https://github.com/josephmisiti/awesome-machine-learning) | Curated ML frameworks and libraries by language. | 🟣 OSS | 75k |
| [GitHubDaily](https://github.com/GitHubDaily/GitHubDaily) | Curated list of interesting and useful GitHub open-source projects. | 🟣 OSS | 48.8k |
| [awesome-copilot](https://github.com/github/awesome-copilot) | Community instructions, agents, skills and configurations for Copilot. | 🟣 OSS | 42.3k |
| [awesome-deepseek-integration](https://github.com/deepseek-ai/awesome-deepseek-integration) | Curated collection of integrations for the DeepSeek API across software and tools. | 🟣 OSS | 40.2k |
| [awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | Curated collection of agent skills from official dev teams and community. | 🟣 OSS | 38.4k |
| [500-AI-Machine-learning-Deep-learning-Computer-vision-NLP-Projects-with-code](https://github.com/ashishpatel26/500-AI-Machine-learning-Deep-learning-Computer-vision-NLP-Projects-with-code) | Collection of AI, machine learning, and deep learning projects with code. | 🟣 OSS | 38.2k |
| [awesome-ai-research-writing](https://github.com/Leey21/awesome-ai-research-writing) | Curated resources and tools to elevate AI research writing. | 🟣 OSS | 36.9k |
| [awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) | A list of AI autonomous agents. | 🟣 OSS | 31.4k |
| [awesome-datascience](https://github.com/academic/awesome-datascience) | Memo: An awesome Data Science repository to learn and apply for real world problems. | 🟣 OSS | 30.4k |
| [awesome-dsh-plugin](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin) | A curated list of plugins for DeepSeek Harness (dsh). | 🟣 OSS | 27k |
| [best-of-ml-python](https://github.com/lukasmasuch/best-of-ml-python) | A ranked list of awesome machine learning Python libraries. Updated weekly. | 🟣 OSS | 23.9k |
| [Awesome-Chinese-LLM](https://github.com/AiHubCN/Awesome-Chinese-LLM) | Curated collection of Chinese LLM resources. | 🟣 OSS | 22.8k |
| [awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering) 🔌 | A curated collection of AI engineering resources, roadmaps, tools, and projects covering LLMs, RAG, AI Agents, MCP, fine-tuning, evaluatio. | 🟣 OSS | 22.7k |
| [awesome-production-machine-learning](https://github.com/EthicalML/awesome-production-machine-learning) | A curated list of open-source libraries to deploy, monitor, and scale machine learning. | 🟣 OSS | 21.2k |
| [awesome-nlp](https://github.com/keon/awesome-nlp) | Curated list of NLP resources and libraries. | 🟣 OSS | 19.2k |

➡️ **[See all 211 other awesome lists tools](categories/awesome.md)**

<div align="right"><a href="#-contents">↑ back to contents</a></div>

## 💡 Choosing tools: rules of thumb

- **Fewer tools beat more tools.** Tool-selection accuracy drops as the list grows. Start with the smallest set that covers the job.
- **Prefer agent-native search.** APIs such as Tavily, Exa or Jina return page content, saving the agent a fetch-and-parse step.
- **Sandbox anything that executes.** Local shell and REPL tools are fine for prototypes; use E2B, Daytona, Modal or a microVM for real users.
- **Scope credentials tightly.** Read-only database roles and single-channel bot tokens turn a prompt-injection into a non-event.
- **Reach for MCP when you can.** One MCP server works in Claude, ChatGPT, Cursor, VS Code and most frameworks, so you write the integration once.
- **Check the meter.** Free tiers change often; confirm limits on the vendor page before you depend on one.

## 🤝 Contributing

Additions and fixes are welcome! Edit [`data/tools.json`](data/tools.json) (one object per tool) and open a PR, or [suggest a tool](../../issues/new?template=suggest-tool.yml) with the issue form. The README, category pages and website are generated by `python3 scripts/build.py`. See [CONTRIBUTING.md](CONTRIBUTING.md) for the inclusion bar.

## 🙏 Sources & acknowledgements

This catalog was bootstrapped by merging, de-duplicating and re-categorizing these community lists. Thank you to their maintainers; many descriptions are adapted from them:

- [tayyabimam1/awesome-ai-agent-stack](https://github.com/tayyabimam1/awesome-ai-agent-stack) (CC BY 4.0, descriptions adapted)
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) (MIT, descriptions adapted)
- [jim-schwoebel/awesome_ai_agents](https://github.com/jim-schwoebel/awesome_ai_agents) (Apache-2.0, descriptions adapted)
- [kaushikb11/awesome-llm-agents](https://github.com/kaushikb11/awesome-llm-agents) (CC0, descriptions adapted)
- [caramaschiHG/awesome-ai-agents-2026](https://github.com/caramaschiHG/awesome-ai-agents-2026) (CC0, descriptions adapted)
- [ARUNAGIRINATHAN-K/ai-agent-registry](https://github.com/ARUNAGIRINATHAN-K/ai-agent-registry) (CC0, descriptions adapted)
- [aloth/awesome-ai-agents](https://github.com/aloth/awesome-ai-agents) (CC0, descriptions adapted)
- [GetStream/ai-agent-tools-catalog](https://github.com/GetStream/ai-agent-tools-catalog) (inspiration and category design; links only)
- [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) (CC BY-NC-SA 4.0; links only, no text reused)
- [kyrolabs/awesome-agents](https://github.com/kyrolabs/awesome-agents) (links only, no text reused)

Star counts are refreshed weekly via the GitHub API.

## 📄 License

The list content is licensed [CC BY 4.0](LICENSE) (it includes material adapted from CC BY 4.0 sources). Scripts in `scripts/` and the website in `docs/` are [MIT](LICENSE-CODE).

<sub>Last generated 2026-12-21 · 5,866 tools · 35 categories</sub>
