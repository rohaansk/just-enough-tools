# Databases & Data Platforms

[← Back to the catalog](../README.md#databases--data-platforms) · [Search on the website](https://your_github_username.github.io/awesome-ai-agent-tools/#cat=databases)

*🔧 Tools Your Agent Can Call* · 136 tools

Let the agent query real data instead of guessing. Use read-only roles.

## ★ Start here

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Supabase MCP](https://github.com/supabase/mcp) 🔌 🎖️ | Let agents manage Supabase projects, run SQL and inspect schemas. | 🟣 OSS | 3k |
| [Neon](https://neon.com) | Serverless Postgres with branching; popular as an agent backend. | 🟡 Free tier | — |
| [DuckDB](https://github.com/duckdb/duckdb) | In-process analytical SQL over local files. | 🟣 OSS | 43.1k |
| [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) 🔌 | Google's open-source MCP server for Postgres, MySQL, BigQuery, Spanner and more. | 🟣 OSS | 16.9k |
| [Vanna](https://github.com/vanna-ai/vanna) | Text-to-SQL with RAG over your schema. | 🟣 OSS | — |
| [LangChain SQLDatabase Toolkit](https://python.langchain.com/docs/integrations/tools/sql_database) | Inspect schema and run SQL against any SQLAlchemy source. | 🟣 OSS | — |
| [pandas](https://github.com/pandas-dev/pandas) | Load, reshape and aggregate tabular data in memory. | 🟣 OSS | — |
| [SearXNG](https://github.com/searxng/searxng) | Self-hosted metasearch engine that aggregates 70+ search services. | 🟣 OSS | 39.6k |

**Jump to:** [Search engines](#search-engines) (24) · [Storage backends](#storage-backends) (20) · [Database & data servers](#database--data-servers) (16) · [BI & analytics](#bi--analytics) (10) · [Graph databases](#graph-databases) (8) · [Framework built-in tools](#framework-built-in-tools) (5) · [Database clients](#database-clients) (1) · [MCP server](#mcp-server) (32) · [More tools](#more-tools) (12)

## Search engines

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [elasticsearch](https://github.com/elastic/elasticsearch) | Distributed search and analytics engine. | 🟣 OSS | 78.7k |
| [meilisearch](https://github.com/meilisearch/meilisearch) | A lightning-fast search engine API bringing AI-powered hybrid search to your sites and applications. | 🟣 OSS | 59.9k |
| [typesense](https://github.com/typesense/typesense) | Fast typo-tolerant search engine with vector and hybrid search plus built-in RAG. | 🟣 OSS | 27.1k |
| [sonic](https://github.com/valeriansaliou/sonic) | Lightweight schema-less search backend, an Elasticsearch alternative that runs on a few MB of RAM. | 🟣 OSS | 21.4k |
| [tantivy](https://github.com/quickwit-oss/tantivy) | Full-text search engine library in Rust. | 🟣 OSS | 16.4k |
| [OpenSearch](https://github.com/opensearch-project/OpenSearch) | Search and analytics suite, Apache 2.0 fork. | 🟣 OSS | 14k |
| [manticoresearch](https://github.com/manticoresoftware/manticoresearch) | Open-source search database for full-text, vector, and hybrid search. | 🟣 OSS | 12.1k |
| [orama](https://github.com/oramasearch/orama) | A complete search engine and RAG pipeline for browser and server. | 🟣 OSS | 10.6k |
| [paradedb](https://github.com/paradedb/paradedb) | Postgres extension adding BM25 full-text search and hybrid retrieval. | 🟣 OSS | 9.5k |
| [vespa](https://github.com/vespa-engine/vespa) | Large-scale AI search platform for hybrid text and vector retrieval at internet scale. | 🟣 OSS | 7.2k |
| [semble](https://github.com/MinishLab/semble) | Fast and Accurate Code Search for Agents. Uses 99% fewer tokens than grep+read. | 🟣 OSS | 6.4k |
| [riot](https://github.com/vcaesar/riot) | Distributed text and vector search engine written in Go. | 🟣 OSS | 6.1k |
| [marqo](https://github.com/marqo-ai/marqo) | Ecommerce Search and Discovery - marqo.ai. | 🟣 OSS | 5k |
| [mgrep](https://github.com/mixedbread-ai/mgrep) | CLI tool for semantic search across code, images, PDFs, and files. | 🟣 OSS | 4.4k |
| [lucene](https://github.com/apache/lucene) | Apache's open-source Java full-text search library. | 🟣 OSS | 3.6k |
| [swirl-search](https://github.com/swirlai/swirl-search) | Federated AI search and RAG that queries 100+ apps without moving your data. | 🟣 OSS | 3k |
| [SeekStorm](https://github.com/SeekStorm/SeekStorm) | In-process vector and lexical search library and multi-tenant server in Rust. | 🟣 OSS | 1.9k |
| [yt-fts](https://github.com/NotJoeMartinez/yt-fts) | YouTube Full Text Search for searching all of YouTube from the command line. | 🟣 OSS | 1.8k |
| [ck](https://github.com/BeaconBay/ck) | A hybrid BM25 and semantic grep-like search tool designed for both AI and human use. | 🟣 OSS | 1.8k |
| [solr](https://github.com/apache/solr) | Enterprise full-text search platform. | 🟣 OSS | 1.7k |
| [elasticsearch-learning-to-rank](https://github.com/o19s/elasticsearch-learning-to-rank) | Elasticsearch plugin for machine learning-based search relevance ranking. | 🟣 OSS | 1.5k |
| [search-index](https://github.com/fergiemcdowall/search-index) | A persistent, offline-first full-text search library for browsers and Node.js. | 🟣 OSS | 1.4k |
| [SeaGOAT](https://github.com/kantord/SeaGOAT) | Local-first semantic code search engine using embeddings and vector search. | 🟣 OSS | 1.3k |
| [pisa](https://github.com/pisa-engine/pisa) | High-performance inverted index and search engine library for academic information retrieval. | 🟣 OSS | 1.1k |

## Storage backends

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [redis](https://github.com/redis/redis) | In-memory data store for cache and state. | 🟣 OSS | 77.5k |
| [etcd](https://github.com/etcd-io/etcd) | Distributed key-value store for configuration. | 🟣 OSS | 52.6k |
| [surrealdb](https://github.com/surrealdb/surrealdb) | Multi-model cloud database in Rust. | 🟣 OSS | 33.3k |
| [cockroach](https://github.com/cockroachdb/cockroach) | Distributed SQL database that scales. | 🟣 OSS | 32.6k |
| [dragonfly](https://github.com/dragonflydb/dragonfly) | Drop-in Redis replacement built for scale. | 🟣 OSS | 31.9k |
| [valkey](https://github.com/valkey-io/valkey) | Open-source Redis fork for in-memory data. | 🟣 OSS | 27.7k |
| [vitess](https://github.com/vitessio/vitess) | Database clustering for horizontal MySQL scaling. | 🟣 OSS | 21.4k |
| [tikv](https://github.com/tikv/tikv) | Distributed transactional key-value database. | 🟣 OSS | 17k |
| [zookeeper](https://github.com/apache/zookeeper) | Coordination service for distributed systems. | 🟣 OSS | 12.8k |
| [cassandra](https://github.com/apache/cassandra) | Distributed NoSQL wide-column store. | 🟣 OSS | 10.2k |
| [sled](https://github.com/spacejam/sled) | Embedded database in Rust. | 🟣 OSS | 9.1k |
| [obsidian-mind](https://github.com/breferrari/obsidian-mind) | Self-organizing Obsidian vault that gives AI coding agents persistent memory. | 🟣 OSS | 5.5k |
| [obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain) | Persistent memory for Claude Code, Codex and 6 other AI agents, stored as plain markdown in your Obsidian vault. | 🟣 OSS | 5.3k |
| [pipeshub-ai](https://github.com/pipeshub-ai/pipeshub-ai) | The open-source context layer for AI agents: turns company knowledge (Slack, Drive, Jira, GitHub) into agent-ready context. | 🟣 OSS | 4.1k |
| [agent-beacon](https://github.com/Asymptote-Labs/agent-beacon) | Cross-harness, self-improving memory layer for AI agents. | 🟣 OSS | 3.5k |
| [open-ontologies](https://github.com/fabio-rovai/open-ontologies) 🔌 | Plan, apply and roll back changes to a production ontology, with a blast radius report and a proof an auditor can re-check. | 🟣 OSS | 2.9k |
| [omnigraph](https://github.com/ModernRelay/omnigraph) | Graph layer for agent context. | 🟣 OSS | 2.7k |
| [skytable](https://github.com/skytable/skytable) | NoSQL database with a focus on simplicity. | 🟣 OSS | 2.7k |
| [mindfs](https://github.com/a9gent/mindfs) | Virtual file system for accessing personal AI agent and workstation data anywhere. | 🟣 OSS | 1.9k |
| [tradememory-protocol](https://github.com/mnemox-ai/tradememory-protocol) 🔌 | Decision audit trail and persistent memory for AI trading agents. | 🟣 OSS | 1.4k |

## Database & data servers

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [prest](https://github.com/prest/prest) 🔌 | Instant REST and MCP APIs for PostgreSQL and MySQL 8, on existing or new databases. CRUD, custom SQL routes, auth and ACL without writing a. | 🟣 OSS | 4.6k |
| [dbhub](https://github.com/bytebase/dbhub) 🔌 | Token-efficient MCP server for Postgres, MySQL, SQL Server, Oracle, MariaDB and SQLite. | 🟣 OSS | 3.9k |
| [postgres-mcp](https://github.com/crystaldba/postgres-mcp) 🔌 | Postgres MCP server with configurable read/write access and performance analysis. | 🟣 OSS | 3.5k |
| [mcp-server-mysql](https://github.com/benborla/mcp-server-mysql) 🔌 | MCP server giving LLMs read-only access to MySQL schemas and queries. | 🟣 OSS | 2.2k |
| [stock-api](https://github.com/zhangxiangliang/stock-api) 🔌 | Stock market data API for Chinese, US and Hong Kong stocks, accessible via Node.js, browser, CLI or MCP. | 🟣 OSS | 2k |
| [contextplus](https://github.com/forloopcodes/contextplus) 🔌 | Semantic intelligence MCP server combining RAG, AST, and linking. | 🟣 OSS | 2k |
| [pg-aiguide](https://github.com/timescale/pg-aiguide) 🔌 | MCP server and Claude plugin for Postgres skills and documentation. Helps AI coding tools generate better PostgreSQL code. | 🟣 OSS | 1.9k |
| [mcp-brasil](https://github.com/Mcp-Brasil/mcp-brasil) 🔌 | MCP server exposing 70 Brazilian public APIs to AI agents. | 🟣 OSS | 1.9k |
| [datagouv-mcp](https://github.com/datagouv/datagouv-mcp) 🔌 | Official MCP server to search and analyze datasets on France's data.gouv.fr open data portal. | 🟣 OSS | 1.6k |
| [mcp-server-qdrant](https://github.com/qdrant/mcp-server-qdrant) 🔌 | An official Qdrant Model Context Protocol (MCP) server implementation. | 🟣 OSS | 1.6k |
| [aktools](https://github.com/akfamily/aktools) | HTTP API and Model Context Protocol server for fetching financial data from AKShare. | 🟣 OSS | 1.6k |
| [data-api-builder](https://github.com/Azure/data-api-builder) 🔌 | Exposes Azure and on-prem databases as REST and GraphQL endpoints and MCP tools. | 🟣 OSS | 1.5k |
| [mysqlmcpserver](https://github.com/designcomputer/mysql_mcp_server) 🔌 | A Model Context Protocol (MCP) server that enables secure interaction with MySQL databases. | 🟣 OSS | 1.4k |
| [saiku](https://github.com/spiculedata/saiku) 🔌 | Open-source semantic layer exposing OLAP cubes to Excel, dashboards, and AI agents via MCP. | 🟣 OSS | 1.3k |
| [mongodb-mcp-server](https://github.com/mongodb-js/mongodb-mcp-server) 🔌 | MCP server that connects agents to MongoDB databases and Atlas clusters. | 🟣 OSS | 1.2k |
| [code-index-mcp](https://github.com/johnhuang316/code-index-mcp) 🔌 | MCP server that indexes, searches and analyzes code repositories for LLM context. | 🟣 OSS | 1k |

## BI & analytics

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [superset](https://github.com/apache/superset) | Data exploration and visualization platform at scale. | 🟣 OSS | 75.5k |
| [metabase](https://github.com/metabase/metabase) | Open-source BI dashboards anyone can use. | 🟣 OSS | 50.4k |
| [posthog](https://github.com/PostHog/posthog) 🔌 🎖️ | Product analytics and feature flags, self-hostable. | 🟣 OSS | 40.8k |
| [cube](https://github.com/cube-js/cube) | Open-source semantic layer for AI, BI, and embedded analytics. | 🟣 OSS | 21.2k |
| [plotly.py](https://github.com/plotly/plotly.py) | Interactive charts and dashboards in Python. | 🟣 OSS | 18.9k |
| [altair](https://github.com/vega/altair) | Declarative statistical visualization in Python. | 🟣 OSS | 10.5k |
| [evidence](https://github.com/evidence-dev/evidence) | Code-based BI with SQL and Markdown. | 🟣 OSS | 7.1k |
| [lightdash](https://github.com/lightdash/lightdash) | BI on dbt models with version-controlled metrics. | 🟣 OSS | 6.2k |
| [chartbrew](https://github.com/chartbrew/chartbrew) | Open-source reporting platform to build and share live dashboards from APIs and databases. | 🟣 OSS | 4.1k |
| [rill](https://github.com/rilldata/rill) | Open-source business intelligence tool with AI chat, fast data visualization and DuckDB analytics. | 🟣 OSS | 3k |

## Graph databases

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [dgraph](https://github.com/dgraph-io/dgraph) | Distributed GraphQL-native graph database. | 🟣 OSS | 21.8k |
| [neo4j](https://github.com/neo4j/neo4j) | Graph database for connected data. | 🟣 OSS | 17.4k |
| [cayley](https://github.com/cayleygraph/cayley) | Open-source graph database written in Go. | 🟣 OSS | 15.1k |
| [arangodb](https://github.com/arangodb/arangodb) | Multi-model NoSQL database for graphs and documents. | 🟣 OSS | 14.3k |
| [nebula](https://github.com/vesoft-inc/nebula) | Distributed graph database for large graphs. | 🟣 OSS | 12.5k |
| [FalkorDB](https://github.com/FalkorDB/FalkorDB) | Super-fast graph database built on GraphBLAS for sparse graph operations. | 🟣 OSS | 10.5k |
| [helix-db](https://github.com/HelixDB/helix-db) | HelixDB: OLTP graph database with native vector and full-text search. | 🟣 OSS | 6.3k |
| [janusgraph](https://github.com/JanusGraph/janusgraph) | Distributed graph database on Cassandra and HBase. | 🟣 OSS | 5.9k |

## Framework built-in tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Apache Cassandra](https://cassandra.apache.org) | Wide-column distributed database; framework toolkits let agents query it with CQL. | 🟣 OSS | — |
| [MySQL Search](https://docs.crewai.com/en/tools/database-data/mysqltool) | Framework tool for semantic and natural-language search over MySQL tables. | 🟣 OSS | — |
| [PostgreSQL Search](https://docs.crewai.com/en/tools/database-data/pgsearchtool) | Framework tool for semantic search over PostgreSQL tables. | 🟣 OSS | — |
| [Spark SQL](https://spark.apache.org) | Toolkit for agents to run distributed SQL with Apache Spark. | 🟣 OSS | — |
| [SQLDatabase Toolkit](https://docs.langchain.com/oss/python/langchain/overview) | LangChain toolkit to list tables, read schemas and run SQL. | 🟣 OSS | — |

## Database clients

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Chat2DB](https://github.com/OtterMind/Chat2DB) | Chat2DB is a free, cross-platform, local-first database client and SQL workspace for developers. | 🟣 OSS | 28.4k |

## MCP server

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [arcadedb](https://github.com/ArcadeData/arcadedb) 🔌 🎖️ | Built into ArcadeDB, a multi-model database (graph, document, key-value, time-series, vector) with SQL, Cypher, Gremlin and MongoDB QL support. | 🟣 OSS | — |
| [astrofabric-mcp](https://github.com/sam1siam/astrofabric-mcp) 🔌 🎖️ | Business intelligence: company and contact discovery, verification, enrichment, business signals, lists and governed delivery. | 🟣 OSS | — |
| [chartlink-agents](https://github.com/oscarleoo/chartlink-agents) 🔌 🎖️ | Charts, maps and sortable tables with live-updating embed links: draft, preview and publish, then update the data and every embed follows. | 🟣 OSS | — |
| [chroma-mcp](https://github.com/chroma-core/chroma-mcp) 🔌 🎖️ | Access local and cloud Chroma instances for retrieval. | 🟣 OSS | — |
| [civicdataforge-mcp](https://github.com/equinoxaifinance-rgb/civicdataforge-mcp) 🔌 🎖️ | US government records (short-term rental permits, lodging licenses, property violations, healthcare exclusions, EPA ECHO) and Norwegian company data. | 🟣 OSS | — |
| [DataEval/dingo](https://github.com/DataEval/dingo) 🔌 🎖️ | Data quality evaluation with Dingo: run rule-based and LLM-based evaluations and list its rules and prompts. | 🟣 OSS | — |
| [datanika-core](https://github.com/datanika-io/datanika-core) 🔌 🎖️ | Datanika, the open-source ELT and dbt platform: browse connections, preview data, run dbt transforms, monitor runs and manage pipelines. Read-only by default. | 🟣 OSS | — |
| [datris-platform-oss](https://github.com/datris/datris-platform-oss) 🔌 🎖️ | Official MCP server for Datris, the open-source data control plane for AI agents. 78 tools to acquire data with AI-generated taps, validate it with plain-English rules… | 🟣 OSS | — |
| [dbconvert-streams-public](https://github.com/slotix/dbconvert-streams-public) 🔌 🎖️ | Read-only SQL across PostgreSQL, MySQL, S3-compatible storage and Parquet/CSV/JSON files, with cross-source joins federated by DuckDB. | 🟣 OSS | — |
| [dbt-mcp](https://github.com/dbt-labs/dbt-mcp) 🔌 🎖️ | Dbt integration: dbt Core and Cloud CLI, project metadata discovery, model information and semantic layer queries. | 🟣 OSS | — |
| [ephemeris-mcp](https://github.com/TensorLink-AI/ephemeris-mcp) 🔌 🎖️ | Probabilistic time-series forecasting: quantile forecasts from Chronos-2, TimesFM 2.5, Toto 2, TiRex-2 and IBM Granite foundation models, routed to one model, named… | 🟣 OSS | — |
| [faucet](https://github.com/faucetdb/faucet) 🔌 🎖️ | Turn PostgreSQL, MySQL, MariaDB, SQL Server, Oracle, SQLite or Snowflake into MCP tools and a REST API, with API keys and per-table role-based access. | 🟣 OSS | — |
| [greencalculus-mcp](https://github.com/greencalculus/greencalculus-mcp) 🔌 🎖️ | Greenhouse-gas emission factors and carbon calculations (activity, embodied EN 15978, PCAF financed emissions) with source references and data versions. | 🟣 OSS | — |
| [growthbook-mcp](https://github.com/growthbook/growthbook-mcp) 🔌 🎖️ | Create and interact with GrowthBook feature flags and experiments. | 🟣 OSS | — |
| [infino-mcp](https://github.com/infino-ai/infino-mcp) 🔌 🎖️ | Retrieval over your own data with Infino (BM25 full-text, vector, hybrid and SQL), an embedded engine on Apache Parquet over object storage. | 🟣 OSS | — |
| [influxdb3mcpserver](https://github.com/influxdata/influxdb3_mcp_server) 🔌 🎖️ | Interact with InfluxDB 3 Core, Enterprise and Cloud Dedicated. | 🟣 OSS | — |
| [label-studio-mcp-server](https://github.com/HumanSignal/label-studio-mcp-server) 🔌 🎖️ | Create, manage and automate Label Studio projects, tasks and predictions for data labeling workflows. | 🟣 OSS | — |
| [mcp-flowcore-platform](https://github.com/flowcore-io/mcp-flowcore-platform) 🔌 🎖️ | Interact with Flowcore to perform actions, ingest data, and analyze and cross-reference data in your own or public data cores. | 🟣 OSS | — |
| [mcp-hydrolix](https://github.com/hydrolix/mcp-hydrolix) 🔌 🎖️ | Hydrolix time-series datalake integration with schema exploration and query capabilities. | 🟣 OSS | — |
| [mcp-server-couchbase](https://github.com/Couchbase-Ecosystem/mcp-server-couchbase) 🔌 🎖️ | Unified access to Couchbase Capella and self-managed clusters for document operations, SQL++ queries and natural-language data analysis. | 🟣 OSS | — |
| [mcp-server-questdb](https://github.com/questdb/mcp-server-questdb) 🔌 🎖️ | Drive the QuestDB Web Console: notebook cells, SQL queries and charts on live time-series data. | 🟣 OSS | — |
| [mcp-victorialogs](https://github.com/VictoriaMetrics-Community/mcp-victorialogs) 🔌 🎖️ | Integration with VictoriaLogs APIs and documentation for working with logs and debugging VictoriaLogs instances. | 🟣 OSS | — |
| [nhost](https://github.com/nhost/nhost) 🔌 🎖️ | Official Nhost MCP server, bundled with the Nhost CLI. Lets AI coding assistants read your GraphQL schema, run the queries and mutations you allow, manage permissions… | 🟣 OSS | — |
| [openregistry](https://github.com/sophymarine/openregistry) 🔌 🎖️ | Live and raw company profiles, officers, shareholders, financials and filings directly from 90+ official government registries. | 🟣 OSS | — |
| [optuna-mcp](https://github.com/optuna/optuna-mcp) 🔌 🎖️ | Orchestrate hyperparameter search and other optimization tasks with Optuna. | 🟣 OSS | — |
| [SchemaCrawler-MCP-Server-Usage](https://github.com/schemacrawler/SchemaCrawler-MCP-Server-Usage) 🔌 🎖️ | Connect to any relational database to get valid SQL and ask questions about the schema, such as what a column prefix means. | 🟣 OSS | — |
| [seedfast-mcp](https://github.com/seedfast-ai/seedfast-mcp) 🔌 🎖️ | Fill a PostgreSQL database with synthetic test data generated from its live schema: plan, run and track seeds without production data. | 🟣 OSS | — |
| [skysql-mcp](https://github.com/skysqlinc/skysql-mcp) 🔌 🎖️ | Launch and delete serverless MariaDB Cloud databases, execute SQL and use database-level AI agents for text-to-SQL and conversations. | 🟣 OSS | — |
| [sqai-mcp](https://github.com/thyn-ai/sqai-mcp) 🔌 🎖️ | Official SQAI MCP server — three governed tools over structured data: listSources (capability discovery), queryData (deterministic read-only queries + computation with… | 🟣 OSS | — |
| [sugra-api-mcp](https://github.com/Sugra-Systems/sugra-api-mcp) 🔌 🎖️ | World data from primary sources via the Sugra API: markets, macroeconomics, company fundamentals, government, news, climate, maritime and entity screening. | 🟣 OSS | — |
| [vizro-mcp](https://github.com/mckinsey/vizro) 🔌 🎖️ | Create validated, maintainable data charts and dashboards with Vizro tools and templates. | 🟣 OSS | — |
| [ydb-mcp](https://github.com/ydb-platform/ydb-mcp) 🔌 🎖️ | Interact with YDB databases. | 🟣 OSS | — |

## More tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [AI for Database](https://www.aifordatabase.com) | Connect to any database and interact with it in plain English. No SQL needed — get instant insights, build self-refreshing dashboards, and trigger automated workflows… | — | — |
| [Beam](https://beam.ai) | Beam AI offers a platform for Agentic Process Automation, using AI agents to automate workflows, enhancing productivity for businesses of all sizes with features like… | — | — |
| [ClickHouse MCP](https://github.com/ClickHouse/mcp-clickhouse) 🔌 🎖️ | Official MCP server for querying ClickHouse. | 🟣 OSS | — |
| [Hex AI](https://hex.tech) | Collaborative data platform. AI analysis. | — | — |
| [Julius AI](https://julius.ai) | Upload CSV/Excel, ask in natural language. | — | — |
| [MotherDuck / DuckDB MCP](https://github.com/motherduckdb/mcp-server-motherduck) 🔌 🎖️ | Official MCP server for DuckDB and MotherDuck. | 🟣 OSS | — |
| [Neon MCP Server](https://github.com/neondatabase/mcp-server-neon) 🔌 🎖️ | Official MCP server to manage Neon Postgres projects and run SQL. | 🟡 Free tier | — |
| [PandasAI](https://github.com/sinaptik-ai/pandas-ai) | Chat with your data. NL to Pandas/SQL. | 🟣 OSS | — |
| [Redis MCP](https://github.com/redis/mcp-redis) 🔌 🎖️ | Official MCP server for working with data in Redis. | 🟣 OSS | — |
| [Signals CLI](https://signals.dev) | Intent signal CLI detecting LinkedIn engagers, keyword posters, and funding events with JSON output for agent pipelines. | — | — |
| [Snowflake Search](https://docs.crewai.com/en/tools/database-data/snowflakesearchtool) | Framework tool that runs queries against a Snowflake warehouse. | 🔵 Paid | — |
| [TaskWeaver](https://github.com/microsoft/TaskWeaver) | Microsoft. Code-first data analytics agents. | 🟣 OSS | — |
