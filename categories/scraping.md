# Web Scraping & Crawling

[← Back to the catalog](../README.md#web-scraping--crawling) · [Search on the website](https://your_github_username.github.io/awesome-ai-agent-tools/#cat=scraping)

*🔧 Tools Your Agent Can Call* · 83 tools

Turn pages and whole sites into clean text or structured data the model can read.

## ★ Start here

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Firecrawl](https://github.com/firecrawl/firecrawl) | Crawl and scrape whole sites into clean markdown or structured JSON. | 🟣 OSS + Cloud | 202.2k |
| [Crawl4AI](https://github.com/unclecode/crawl4ai) | Open-source, LLM-friendly crawler and scraper. | 🟣 OSS | 87.4k |
| [Jina Reader](https://github.com/jina-ai/reader) | Convert any URL to LLM-friendly input with a simple prefix. | 🟣 OSS + Cloud | 12.3k |
| [ScrapeGraphAI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) | Describe the data you want; an LLM builds the scraping pipeline. | 🟣 OSS + Cloud | 32.8k |
| [Apify](https://apify.com) | Marketplace of 5,000+ ready-made scrapers ("Actors") with an MCP server. | 🟡 Free tier | — |
| [Scrapy](https://github.com/scrapy/scrapy) | Batteries-included Python framework for large crawls. | 🟣 OSS | 65.4k |
| [Trafilatura](https://github.com/adbar/trafilatura) | Extract main text and metadata from web pages. | 🟣 OSS | 7.1k |
| [Bright Data](https://brightdata.com) | Proxy network, unblocker and scraping APIs for hard targets. | 🔵 Paid | — |

**Jump to:** [Browser, search & scraping servers](#browser-search--scraping-servers) (21) · [Scraping & crawling](#scraping--crawling) (20) · [HTTP & HTML parsing](#http--html-parsing) (11) · [Web archiving](#web-archiving) (9) · [Web content extraction](#web-content-extraction) (7) · [Framework built-in tools](#framework-built-in-tools) (4) · [More tools](#more-tools) (3)

## Browser, search & scraping servers

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [apify-mcp-server](https://github.com/apify/apify-mcp-server) 🔌 | Official Apify MCP server exposing thousands of web scrapers and crawlers. | 🟣 OSS | 16.5k |
| [mcp-chrome](https://github.com/hangwin/mcp-chrome) 🔌 | Chrome MCP Server is a Chrome extension-based Model Context Protocol (MCP) server that exposes your Chrome browser functionality to AI assis. | 🟣 OSS | 12.5k |
| [Firecrawl MCP Server](https://github.com/firecrawl/firecrawl-mcp-server) 🔌 🎖️ | Official Firecrawl MCP server for web scraping and search. | 🟣 OSS | 7.8k |
| [browser-tools-mcp](https://github.com/AgentDeskAI/browser-tools-mcp) 🔌 | MCP server that lets Cursor and other MCP-compatible IDEs monitor browser logs. | 🟣 OSS | 7.3k |
| [bb-browser](https://github.com/epiral/bb-browser) 🔌 | Your browser is the API. CLI + MCP server for AI agents to control Chrome with your login state. | 🟣 OSS | 6.3k |
| [mcp-playwright](https://github.com/executeautomation/mcp-playwright) 🔌 | Playwright MCP server for browser and API automation in AI IDEs. | 🟣 OSS | 5.7k |
| [wigolo](https://github.com/KnockOutEZ/wigolo) 🔌 | The go-to web for your AI coding agent — local-first search, fetch, crawl & research over MCP. No API keys, no cloud, $0/query. Public beta. | 🟣 OSS | 5.5k |
| [exa-mcp-server](https://github.com/exa-labs/exa-mcp-server) 🔌 🎖️ | Official Exa MCP server for web search, crawling, and research tools. | 🟣 OSS | 5.2k |
| [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) 🔌 | Local MCP server for arXiv literature work with LaTeX and BibTeX support. | 🟣 OSS | 3.3k |
| [js-reverse-mcp](https://github.com/zhizhuodemao/js-reverse-mcp) 🔌 | MCP server for JS reverse engineering with Chrome debugging, breakpoints and network analysis. | 🟣 OSS | 3.1k |
| [brightdata-mcp](https://github.com/brightdata/brightdata-mcp) 🔌 | All-in-one MCP server for public web access and data collection. | 🟣 OSS | 2.7k |
| [modelcontextprotocol](https://github.com/perplexityai/modelcontextprotocol) 🔌 | Official MCP server for the Perplexity API Platform. | 🟣 OSS | 2.6k |
| [tavily-mcp](https://github.com/tavily-ai/tavily-mcp) 🔌 | MCP server for real-time web search, content extraction, site mapping and crawling. | 🟣 OSS | 2.5k |
| [jshookmcp](https://github.com/vmoranv/jshookmcp) 🔌 | MCP server with 735 tools across 36 domains for JavaScript reverse engineering by AI agents. | 🟣 OSS | 2.1k |
| [anysearch-mcp-server](https://github.com/anysearch-ai/anysearch-mcp-server) 🔌 | MCP server for web and vertical search, parallel batch search and full-page content extraction. | 🟣 OSS | 2.1k |
| [open-webSearch](https://github.com/Aas-ee/open-webSearch) 🔌 | Multi-engine MCP server and CLI for agent web search and content retrieval without API keys. | 🟣 OSS | 1.9k |
| [GrokSearch](https://github.com/GuDaStudio/GrokSearch) 🔌 | MCP server that exposes Grok real-time search as a tool for Claude and other MCP clients. | 🟣 OSS | 1.8k |
| [brave-search-mcp-server](https://github.com/brave/brave-search-mcp-server) 🔌 | MCP server that gives agents access to Brave Search. | 🟣 OSS | 1.6k |
| [duckduckgo-mcp-server](https://github.com/nickclyde/duckduckgo-mcp-server) 🔌 | MCP server for DuckDuckGo web search with content fetching and parsing. | 🟣 OSS | 1.6k |
| [mcp-searxng](https://github.com/ihor-sokoliuk/mcp-searxng) 🔌 | Private web search for AI assistants via SearXNG — supports Claude, Cursor, and any MCP client. | 🟣 OSS | 1.4k |
| [agentql-mcp](https://github.com/tinyfish-io/agentql-mcp) 🔌 🎖️ | MCP server integrating AgentQL's structured web data extraction. | 🟣 OSS | 184 |

## Scraping & crawling

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Scrapling](https://github.com/D4Vinci/Scrapling) | An adaptive Web Scraping framework that handles everything from a single request to a. | 🟣 OSS | 103.5k |
| [EasySpider](https://github.com/NaiboWang/EasySpider) | Visual no-code web crawler and data scraping automation software. | 🟣 OSS | 44.8k |
| [crawlee](https://github.com/apify/crawlee) | Crawlee—A web scraping and browser automation library for Node.js to build reliable crawlers. In. | 🟣 OSS | 26.5k |
| [maxun](https://github.com/getmaxun/maxun) | Turns any website into a structured API for extraction and monitoring. | 🟣 OSS | 18.5k |
| [katana](https://github.com/projectdiscovery/katana) | Next-generation crawling and spidering framework with headless mode. | 🟣 OSS | 17.9k |
| [crawlee-python](https://github.com/apify/crawlee-python) | Python web scraping and browser automation library for reliable crawlers. | 🟣 OSS | 9.7k |
| [autoscraper](https://github.com/alirezamika/autoscraper) | Smart, automatic, fast, and lightweight web scraper for Python. | 🟣 OSS | 8.1k |
| [llm-scraper](https://github.com/mishushakov/llm-scraper) | Turn any webpage into structured data using LLMs with Zod schemas. | 🟣 OSS | 7k |
| [Website-downloader](https://github.com/AhmadIbrahiim/Website-downloader) | Pull the complete source of any website. | 🟣 OSS | 6.1k |
| [ferret](https://github.com/MontFerret/ferret) | Declarative data automation language and Go runtime for extraction workflows. | 🟣 OSS | 6k |
| [scrapy-redis](https://github.com/rmax/scrapy-redis) | Redis-backed queue, scheduler, and dupefilter for distributed Scrapy crawls. | 🟣 OSS | 5.6k |
| [MechanicalSoup](https://github.com/MechanicalSoup/MechanicalSoup) | A Python library for automating interaction with websites. | 🟣 OSS | 4.9k |
| [anakin](https://github.com/Anakin-Inc/anakin) | Open-source web scraping API. Turn any website into clean markdown or structured JSON. | 🟣 OSS | 3.9k |
| [CyberScraper-2077](https://github.com/itsOwen/CyberScraper-2077) | LLM-powered web scraper supporting OpenAI, Gemini and Ollama. | 🟣 OSS | 3.3k |
| [scrapyd](https://github.com/scrapy/scrapyd) | Service daemon that deploys, schedules, and runs Scrapy spiders. | 🟣 OSS | 3.1k |
| [Spider](https://github.com/spider-rs/spider) | Foundational low latency web data collecting in Rust. | 🟣 OSS | 2.8k |
| [scrapy-playwright](https://github.com/scrapy-plugins/scrapy-playwright) | Scrapy download handler that renders pages with Playwright. | 🟣 OSS | 1.5k |
| [scrapeghost](https://github.com/jamesturk/scrapeghost) | An experimental library that scrapes websites using OpenAI's GPT API for content extraction. | 🟣 OSS | 1.4k |
| [ai-web-scraper](https://github.com/ScrapingBee/ai-web-scraper) | AI scraper API for data extraction and clean JSON outputs. | 🟣 OSS | 1.4k |
| [proxy-chain](https://github.com/apify/proxy-chain) | Proxy server library with SSL, SOCKS5, and upstream proxy chaining. | 🟣 OSS | 1.1k |

## HTTP & HTML parsing

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [requests](https://github.com/psf/requests) | Simple, elegant HTTP library for Python scraping and automation. | 🟣 OSS | 54.7k |
| [cheerio](https://github.com/cheeriojs/cheerio) | Fast jQuery-like library for parsing and manipulating HTML and XML. | 🟣 OSS | 30.5k |
| [jsdom](https://github.com/jsdom/jsdom) | JavaScript implementation of web standards for headless DOM scraping. | 🟣 OSS | 21.8k |
| [aiohttp](https://github.com/aio-libs/aiohttp) | Asynchronous HTTP client/server framework for asyncio in Python. | 🟣 OSS | 16.6k |
| [httpx](https://github.com/encode/httpx) | Next-generation HTTP client for Python with sync/async and HTTP/2. | 🟣 OSS | 15.8k |
| [goquery](https://github.com/PuerkitoBio/goquery) | JQuery-style HTML parsing and traversal library for Go. | 🟣 OSS | 15k |
| [AngleSharp](https://github.com/AngleSharp/AngleSharp) | C# library parsing HTML5, SVG, and CSS into a W3C DOM. | 🟣 OSS | 5.6k |
| [lxml](https://github.com/lxml/lxml) | The lxml XML toolkit for Python. | 🟣 OSS | 3.1k |
| [html5ever](https://github.com/servo/html5ever) | High-performance browser-grade HTML5 parser in Rust. | 🟣 OSS | 2.7k |
| [pyquery](https://github.com/gawel/pyquery) | JQuery-like HTML parsing library for Python scraping pipelines. | 🟣 OSS | 2.4k |
| [selectolax](https://github.com/rushter/selectolax) | Python binding to Modest and Lexbor engines. Fast HTML5 parser with CSS selectors for Python. | 🟣 OSS | 1.7k |

## Web archiving

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) | Self-hosted web archiving: saves pages as HTML, PDFs, media, and WARC. | 🟣 OSS | 29k |
| [SingleFile](https://github.com/gildas-lormeau/SingleFile) | Saves a complete web page as a single self-contained HTML file. | 🟣 OSS | 22.9k |
| [PocketFlow-Tutorial-Codebase-Knowledge](https://github.com/The-Pocket/PocketFlow-Tutorial-Codebase-Knowledge) | Agent that turns a GitHub codebase into a beginner-friendly tutorial. | 🟣 OSS | 12.8k |
| [google-maps-scraper](https://github.com/gosom/google-maps-scraper) | Scrapes data from Google Maps: names, addresses, phone numbers, websites, ratings, reviews, latitude and longitude, and more. | 🟣 OSS | 8.1k |
| [OXR](https://github.com/SoMarkAI/OXR) | An open-source document parsing model with SOTA accuracy and speed, using an RSI loop during post-training. | 🟣 OSS | 3.9k |
| [SnapOtter](https://github.com/snapotter-hq/SnapOtter) | Open-source, self-hosted file-processing tool: convert, compress, OCR, transcribe and run local AI across image, video, audio, PDF and documents. | 🟣 OSS | 3k |
| [WaterCrawl](https://github.com/watercrawl/WaterCrawl) | Transform web content into LLM-ready data. | 🟣 OSS | 2.2k |
| [synthadoc](https://github.com/axoviq-ai/synthadoc) | Synthadoc: An open-source LLM knowledge compilation engine that turns raw documents into structured, queryable knowledge. | 🟣 OSS | 2k |
| [browsertrix-crawler](https://github.com/webrecorder/browsertrix-crawler) | High-fidelity browser-based web archiving crawler in Docker. | 🟣 OSS | 1.2k |

## Web content extraction

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [newspaper](https://github.com/codelucas/newspaper) | News article full-text and metadata extraction for Python 3. | 🟣 OSS | 15.2k |
| [readability](https://github.com/mozilla/readability) | A standalone version of the readability lib. | 🟣 OSS | 11.5k |
| [webclaw](https://github.com/0xMassi/webclaw) 🔌 | Local-first web content extraction for LLMs with scraping, crawling, CLI, REST API and MCP server. | 🟣 OSS | 2.4k |
| [python-markdownify](https://github.com/matthewwithanm/python-markdownify) | Convert HTML to Markdown. | 🟣 OSS | 2.3k |
| [markdowner](https://github.com/supermemoryai/markdowner) | Converts any website into LLM-ready markdown. | 🟣 OSS | 2k |
| [parsera](https://github.com/raznem/parsera) | Lightweight library for scraping websites and extracting data with LLMs. | 🟣 OSS | 1.4k |
| [newspaper4k](https://github.com/AndyTheFactory/newspaper4k) | News article extraction with NLP: titles, authors, dates, summaries. | 🟣 OSS | 1.2k |

## Framework built-in tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc) | Parse HTML you already fetched and pull data out of it. | 🟣 OSS | — |
| [Requests Toolkit](https://requests.readthedocs.io) | Plain HTTP GET/POST tools when no browser is needed. | 🟣 OSS | — |
| [Scrape Element From Website](https://docs.crewai.com/en/tools/web-scraping/scrapeelementfromwebsitetool) | Built-in tool that extracts one CSS-selected element from a page. | 🟣 OSS | — |
| [Selenium Scraping](https://docs.crewai.com/en/tools/web-scraping/seleniumscrapingtool) | Scrape JavaScript-heavy pages by driving a real browser with Selenium. | 🟣 OSS | — |

## More tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [MultiOn (AGI Inc)](https://theagi.company) | Reliable web automation API with CAPTCHA handling for building production browser agents. | 🟡 Free tier | — |
| [MultiOn Toolkit](https://multion.ai) | Reliable web automation API. CAPTCHA handling. | 🟡 Free tier | — |
| [Scrapfly](https://docs.crewai.com/en/tools/web-scraping/scrapflyscrapetool) | Scraping API with proxy rotation and anti-bot handling. | 🟡 Free tier | — |
