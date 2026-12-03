# Workflow Automation & Low-Code Builders

[← Back to the catalog](../README.md#workflow-automation--low-code-builders) · [Search on the website](https://your_github_username.github.io/awesome-ai-agent-tools/#cat=workflow)

*🧱 Building Blocks* · 154 tools

Visual builders and workflow engines for agent pipelines.

## ★ Start here

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [n8n](https://github.com/n8n-io/n8n) | Workflow automation with native AI agent nodes; 400+ integrations. | 🟣 OSS + Cloud | 210.6k |
| [Dify](https://github.com/langgenius/dify) | Platform for agentic workflows with a visual builder. | 🟣 OSS + Cloud | 161.3k |
| [Langflow](https://github.com/langflow-ai/langflow) | Visual builder for agents and AI workflows. | 🟣 OSS + Cloud | 156.7k |
| [Flowise](https://github.com/FlowiseAI/Flowise) | Drag-and-drop LLM flows and agents. | 🟣 OSS + Cloud | — |
| [Temporal](https://github.com/temporalio/temporal) | Durable execution for long-running agent workflows. | 🟣 OSS + Cloud | 24.4k |
| [Activepieces](https://github.com/activepieces/activepieces) 🔌 | Open-source Zapier alternative with MCP support. | 🟣 OSS + Cloud | 25.6k |

**Jump to:** [Task queues & schedulers](#task-queues--schedulers) (34) · [AI workflow platforms](#ai-workflow-platforms) (30) · [Data pipeline orchestration](#data-pipeline-orchestration) (23) · [Visual & low-code builders](#visual--low-code-builders) (11) · [BPM & process engines](#bpm--process-engines) (8) · [Durable workflow engines](#durable-workflow-engines) (8) · [CI/CD & event automation](#cicd--event-automation) (7) · [n8n templates & tooling](#n8n-templates--tooling) (6) · [More tools](#more-tools) (21)

## Task queues & schedulers

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [celery](https://github.com/celery/celery) | Distributed task queue for Python with scheduling and retries. | 🟣 OSS | 29.2k |
| [nomad](https://github.com/hashicorp/nomad) | Flexible workload orchestrator for containers and batch jobs. | 🟣 OSS | 17.1k |
| [bull](https://github.com/OptimalBits/bull) | Premium Redis-backed queue for distributed jobs in Node.js. | 🟣 OSS | 16.3k |
| [asynq](https://github.com/hibiken/asynq) | Simple, reliable, and efficient distributed task queue in Go. | 🟣 OSS | 13.8k |
| [sidekiq](https://github.com/sidekiq/sidekiq) | Simple, efficient background processing for Ruby. | 🟣 OSS | 13.6k |
| [rq](https://github.com/rq/rq) | Simple Redis-backed job queues for Python. | 🟣 OSS | 10.7k |
| [healthchecks](https://github.com/healthchecks/healthchecks) | Monitor cron jobs and background tasks with dead-man switches. | 🟣 OSS | 10.5k |
| [Hangfire](https://github.com/HangfireIO/Hangfire) | Easy background job processing for .NET applications. | 🟣 OSS | 10.2k |
| [agenda](https://github.com/agenda/agenda) | Lightweight MongoDB-backed job scheduling for Node.js. | 🟣 OSS | 9.7k |
| [bullmq](https://github.com/taskforcesh/bullmq) | Message queue and batch processing for Node.js and Python. | 🟣 OSS | 9.6k |
| [resque](https://github.com/resque/resque) | Redis-backed Ruby library for background jobs and queues. | 🟣 OSS | 9.5k |
| [MassTransit](https://github.com/MassTransit/MassTransit) | Distributed application framework and message bus for .NET. | 🟣 OSS | 7.8k |
| [quartz](https://github.com/quartz-scheduler/quartz) | Feature-rich job scheduling library for Java. | 🟣 OSS | 6.8k |
| [rundeck](https://github.com/rundeck/rundeck) | Self-service operations automation and job scheduling. | 🟣 OSS | 6.4k |
| [faktory](https://github.com/contribsys/faktory) | Language-agnostic persistent background job server. | 🟣 OSS | 6.2k |
| [huey](https://github.com/coleifer/huey) | A little task queue for Python backed by Redis. | 🟣 OSS | 6.1k |
| [river](https://github.com/riverqueue/river) | Fast, reliable background jobs for Go on Postgres. | 🟣 OSS | 5.9k |
| [Cronicle](https://github.com/jhuckaby/Cronicle) | Distributed task scheduler and runner with a web UI. | 🟣 OSS | 5.9k |
| [dramatiq](https://github.com/Bogdanp/dramatiq) | Fast and reliable background task processing for Python 3. | 🟣 OSS | 5.3k |
| [pg-boss](https://github.com/timgit/pg-boss) | Queue jobs in Postgres from Node.js like a boss. | 🟣 OSS | 4.1k |
| [bee-queue](https://github.com/bee-queue/bee-queue) | Simple, fast, robust Redis-backed task queue for Node.js. | 🟣 OSS | 4k |
| [ofelia](https://github.com/mcuadros/ofelia) | Docker job scheduler, like crontab for containers. | 🟣 OSS | 4k |
| [oban](https://github.com/oban-bg/oban) | Robust job processing in Elixir backed by Postgres. | 🟣 OSS | 4k |
| [pgcron](https://github.com/citusdata/pg_cron) | Run periodic jobs directly inside PostgreSQL. | 🟣 OSS | 3.9k |
| [arq](https://github.com/python-arq/arq) | Fast async job queuing and RPC in Python with Redis. | 🟣 OSS | 3k |
| [goodjob](https://github.com/bensheldon/good_job) | Multithreaded Postgres-based Active Job backend for Rails. | 🟣 OSS | 3k |
| [Rebus](https://github.com/rebus-org/Rebus) | Simple, lean service bus implementation for .NET. | 🟣 OSS | 2.7k |
| [solidqueue](https://github.com/rails/solid_queue) | Database-backed Active Job backend for Ruby on Rails. | 🟣 OSS | 2.5k |
| [worker](https://github.com/graphile/worker) | High-performance Node.js/Postgres job queue. | 🟣 OSS | 2.4k |
| [quantum-core](https://github.com/quantum-elixir/quantum-core) | Cron-like job scheduler for Elixir. | 🟣 OSS | 2.4k |
| [taskiq](https://github.com/taskiq-python/taskiq) | Distributed async task queue for Python. | 🟣 OSS | 2.4k |
| [procrastinate](https://github.com/procrastinate-org/procrastinate) | Postgres-based task queue for Python. | 🟣 OSS | 1.5k |
| [pgtimetable](https://github.com/cybertec-postgresql/pg_timetable) | Advanced cron-style scheduling for PostgreSQL. | 🟣 OSS | 1.4k |
| [openai-cpa](https://github.com/wenfxl/openai-cpa) | Enterprise Distributed Automation Platform for massive concurrent workload execution. | 🟣 OSS | 1.4k |

## AI workflow platforms

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [huginn](https://github.com/huginn/huginn) | Agents that monitor and act on your behalf. | 🟣 OSS | 50.6k |
| [kestra](https://github.com/kestra-io/kestra) | Declarative orchestration platform with AI steps. | 🟣 OSS | 30.2k |
| [sim](https://github.com/simstudioai/sim) | Collaborative workspace to build, deploy, and monitor AI agents. | 🟣 OSS | 30.1k |
| [node-red](https://github.com/node-red/node-red) | Low-code visual programming for event-driven applications. | 🟣 OSS | 23.9k |
| [MaxKB](https://github.com/1Panel-dev/MaxKB) | Open-source platform for building enterprise-grade AI agents. | 🟣 OSS | 23.2k |
| [automa](https://github.com/AutomaApp/automa) | Browser extension that automates the web with visual blocks. | 🟣 OSS | 21.7k |
| [Windmill](https://github.com/windmill-labs/windmill) | Open-source developer platform for scripts, workflows and UIs. | 🟣 OSS | 18.6k |
| [automatisch](https://github.com/automatisch/automatisch) | Open-source Zapier alternative. | 🟣 OSS | 14k |
| [pipedream](https://github.com/PipedreamHQ/pipedream) | Connect APIs remarkably fast with event-driven workflows. | 🟣 OSS | 11.8k |
| [typebot.io](https://github.com/baptisteArno/typebot.io) | Self-hostable visual builder for conversational chatbots. | 🟣 OSS | 10.6k |
| [flowgram.ai](https://github.com/bytedance/flowgram.ai) | Extensible workflow development framework with built-in canvas and forms. | 🟣 OSS | 8.6k |
| [baserow](https://github.com/baserow/baserow) | An open-source no-code platform to build databases, automations, and AI-powered apps. | 🟣 OSS | 6.3k |
| [Pyspur](https://github.com/PySpur-Dev/pyspur) | Visual playground for building and iterating agentic workflows. | 🟣 OSS | 5.8k |
| [Ironclad/rivet](https://github.com/Ironclad/rivet) | Open-source visual AI programming environment and TS library. | 🟣 OSS | 4.7k |
| [Noria](https://github.com/AhmadHassan-BTed/Noria) | An agentic extractor for messaging platforms. | 🟣 OSS | 4.6k |
| [workflow-use](https://github.com/browser-use/workflow-use) | Create and run deterministic browser workflows from recorded actions. | 🟣 OSS | 4.3k |
| [AIMedia](https://github.com/Anning01/AIMedia) | Automated content pipeline that crawls trends, generates articles with AI, and publishes to social platforms. | 🟣 OSS | 2.6k |
| [AIWriteX](https://github.com/iniwap/AIWriteX) | Automated WeChat official account content generation and multi-platform publishing tool. | 🟣 OSS | 2.3k |
| [loonflow](https://github.com/blackholll/loonflow) | An intelligent and visual process automation system for ticket and workflow management. | 🟣 OSS | 2.1k |
| [CloudFlare-AI-Insight-Daily](https://github.com/justlovemaki/CloudFlare-AI-Insight-Daily) | Generates a daily AI news digest using Cloudflare Workers and Gemini. | 🟣 OSS | 1.8k |
| [node-banana](https://github.com/shrimbly/node-banana) | Free and open node based generative workflows. | 🟣 OSS | 1.7k |
| [patchwork](https://github.com/patched-codes/patchwork) | Agentic AI framework for enterprise workflow automation. | 🟣 OSS | 1.6k |
| [postiz-cheap](https://github.com/SamurAIGPT/postiz-cheap) | Self-hosted social media scheduler with AI post writer and multi-platform publishing. | 🟣 OSS | 1.4k |
| [workflow-builder-template](https://github.com/vercel-labs/workflow-builder-template) | A visual platform for building AI-driven workflow automations. | 🟣 OSS | 1.2k |
| [okou](https://github.com/okou-ai/okou) | Agent runtime that connects team tools and executes work across functions. | 🟣 OSS | 1.2k |
| [rebuild](https://github.com/getrebuild/rebuild) | Enterprise management system with AI integration for business operations and workflow automation. | 🟣 OSS | 1.1k |
| [BubbleLab](https://github.com/bubblelabai/BubbleLab) | Open-core workflow engine for AI agents, runnable and extensible on its own. | 🟣 OSS | 1.1k |
| [bytechef](https://github.com/bytechefhq/bytechef) | Open-source AI agents and workflow automation platform. | 🟣 OSS | 1.1k |
| [tersa](https://github.com/vercel-labs/tersa) | An open-source canvas for building AI workflows. | 🟣 OSS | 1k |
| [tongflow](https://github.com/tong-io/tongflow) | Enterprise-level GenAI workflow platform with multi-modal support. | 🟣 OSS | 1k |

## Data pipeline orchestration

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Prefect](https://github.com/PrefectHQ/prefect) | Workflow orchestration for resilient data and agent pipelines. | 🟣 OSS | 24.2k |
| [Luigi](https://github.com/spotify/luigi) | Python module for building complex pipelines of batch jobs. | 🟣 OSS | 18.8k |
| [Dagster](https://github.com/dagster-io/dagster) | Orchestration platform for data, ML, and long-running agent pipelines. | 🟣 OSS | 16.4k |
| [Dolphinscheduler](https://github.com/apache/dolphinscheduler) | Modern distributed data orchestration platform. | 🟣 OSS | 14.6k |
| [dbt](https://github.com/dbt-labs/dbt) | Transform data in your warehouse with SQL-based DAG pipelines. | 🟣 OSS | 14.2k |
| [kedro](https://github.com/kedro-org/kedro) | Toolbox for production-ready, reproducible data science pipelines. | 🟣 OSS | 11.1k |
| [mage-ai](https://github.com/mage-ai/mage-ai) | Build, run, and manage data pipelines with a notebook UI. | 🟣 OSS | 8.8k |
| [flyte](https://github.com/flyteorg/flyte) | Dynamic, resilient orchestration for data, models, and compute. | 🟣 OSS | 7.8k |
| [apache/camel](https://github.com/apache/camel) | Open-source integration framework with 350+ connectors. | 🟣 OSS | 6.4k |
| [nifi](https://github.com/apache/nifi) | Data integration platform with visual flow-based programming. | 🟣 OSS | 6.3k |
| [orange3](https://github.com/biolab/orange3) | Visual programming for interactive data analysis and ML. | 🟣 OSS | 5.8k |
| [dagu](https://github.com/dagucloud/dagu) | Self-hostable workflow orchestrator with a web UI and DAGs. | 🟣 OSS | 4.6k |
| [Netflix/maestro](https://github.com/Netflix/maestro) | Netflix's workflow orchestrator for data pipelines. | 🟣 OSS | 3.9k |
| [nextflow](https://github.com/nextflow-io/nextflow) | DSL for data-driven computational pipelines. | 🟣 OSS | 3.5k |
| [sqlmesh](https://github.com/SQLMesh/sqlmesh) | Scalable data transformation with backwards-compatible pipelines. | 🟣 OSS | 3.4k |
| [snakemake](https://github.com/snakemake/snakemake) | Workflow management system for reproducible data analysis. | 🟣 OSS | 2.9k |
| [Hamilton](https://github.com/apache/hamilton) | Define testable, modular dataflows and agent pipelines in Python. | 🟣 OSS | 2.6k |
| [duckle](https://github.com/slothflowlabs/duckle) | Open-source ETL/ELT you deploy on your own servers or cloud. Built on DuckDB. | 🟣 OSS | 1.6k |
| [hop](https://github.com/apache/hop) | Visual data orchestration platform for pipelines. | 🟣 OSS | 1.5k |
| [arkflow](https://github.com/arkflow-rs/arkflow) | High-performance Rust stream processing engine with integrated AI capabilities. | 🟣 OSS | 1.3k |
| [botflow](https://github.com/kkyon/botflow) | Python fast dataflow programming framework for data pipeline work. | 🟣 OSS | 1.2k |
| [Juggle](https://github.com/somta/Juggle) | A low-code microservice orchestration and system integration platform. | 🟣 OSS | 1.2k |
| [cromwell](https://github.com/broadinstitute/cromwell) | Scientific workflow engine for simple, scalable pipelines. | 🟣 OSS | 1.1k |

## Visual & low-code builders

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [coze-studio](https://github.com/coze-dev/coze-studio) | An AI agent development platform with all-in-one visual tools, simplifying agent creation, debugging, and deployment like never before. Coze. | 🟣 OSS | 21.8k |
| [Botpress](https://github.com/botpress/botpress) | Open-source hub to build and deploy GPT/LLM agents. | 🟣 OSS | 15k |
| [Astron](https://github.com/iflytek/astron-agent) 🔌 | Enterprise agentic workflow platform for building multi-agent apps with low-code and MCP. | 🟣 OSS | 8.9k |
| [nexent](https://github.com/ModelEngine-Group/nexent) | Zero-code platform for generating AI agents with unified tools, skills, memory and orchestration. | 🟣 OSS | 6.2k |
| [comfyuiLLMparty](https://github.com/heshengtao/comfyui_LLM_party) 🔌 | ComfyUI nodes for building LLM agent workflows with MCP, TTS, OCR and local model support. | 🟣 OSS | 2.4k |
| [oinone-pamirs](https://github.com/oinone/oinone-pamirs) | AI-powered low-code framework for building enterprise intelligent applications. | 🟣 OSS | 2.3k |
| [DemoGPT](https://github.com/melih-unsal/DemoGPT) | Create agentic apps in a second with your prompts. Everything you need to create an LLM Agent - tools, prompts, frameworks, and models - a. | 🟣 OSS | 1.9k |
| [inkeep/agents](https://github.com/inkeep/agents) | Build agents in a visual builder or TypeScript SDK with two-way sync. | 🟣 OSS | 1.5k |
| [centaur](https://github.com/paradigmxyz/centaur) | Frontier agentic infrastructure you own; open-source agent cloud. | 🟣 OSS | 1.4k |
| [agentstack](https://github.com/i-am-bee/agentstack) | Deploy and share agents on open infrastructure, free from vendor lock-in. | 🟣 OSS | 1.2k |
| [archive](https://github.com/dp-archive/archive) | Agent builder and runtime platform for skill-powered agents without workflow graphs or CLI. | 🟣 OSS | 1.1k |

## BPM & process engines

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [xstate](https://github.com/statelyai/xstate) | State machines, statecharts, and actors for complex app logic. | 🟣 OSS | 30.5k |
| [Activiti](https://github.com/Activiti/Activiti) | Lightweight workflow and BPM platform for Java. | 🟣 OSS | 10.6k |
| [flowable-engine](https://github.com/flowable/flowable-engine) | Compact, efficient workflow and BPM platform for Java. | 🟣 OSS | 9.7k |
| [Elsa-Core](https://github.com/elsa-workflows/elsa-core) | Workflow engine for .NET with a visual designer. | 🟣 OSS | 7.9k |
| [camunda](https://github.com/camunda/camunda) | Process orchestration framework for BPMN workflows at scale. | 🟣 OSS | 4.4k |
| [jbpm](https://github.com/kiegroup/jbpm) | Business process management suite for Java. | 🟣 OSS | 1.7k |
| [rulego](https://github.com/rulego/rulego) | Lightweight embedded rule engine and component orchestration framework for Go. | 🟣 OSS | 1.6k |
| [sequential-workflow-designer](https://github.com/nocode-js/sequential-workflow-designer) | No-code component for building flow-based programming applications and workflows. | 🟣 OSS | 1.5k |

## Durable workflow engines

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [dapr](https://github.com/dapr/dapr) | Portable runtime for distributed apps with workflow orchestration. | 🟣 OSS | 26.2k |
| [orleans](https://github.com/dotnet/orleans) | Cloud-native .NET framework with virtual actors for workflows. | 🟣 OSS | 10.9k |
| [cadence](https://github.com/cadence-workflow/cadence) | Distributed, durable orchestration for long-running workflows. | 🟣 OSS | 9.6k |
| [hatchet](https://github.com/hatchet-dev/hatchet) | Postgres-backed orchestration engine for durable tasks, DAGs, and AI agents. | 🟣 OSS | 8.3k |
| [pgdurable](https://github.com/microsoft/pg_durable) | PostgreSQL in-database durable execution for AI workflows. | 🟣 OSS | 2.9k |
| [durabletask](https://github.com/Azure/durabletask) | Durable Task Framework for long-running .NET orchestrations. | 🟣 OSS | 1.7k |
| [dbos-transact-py](https://github.com/dbos-inc/dbos-transact-py) | Database-backed durable workflows for Python. | 🟣 OSS | 1.7k |
| [golem](https://github.com/golemcloud/golem) | Agent-native platform for durable AI agents and services. | 🟣 OSS | 1.5k |

## CI/CD & event automation

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [postiz-app](https://github.com/gitroomhq/postiz-app) | The ultimate agentic social media scheduling tool. | 🟣 OSS | 41.7k |
| [aidlc-workflows](https://github.com/awslabs/aidlc-workflows) | AWS AI-Driven Life Cycle (AI-DLC) adaptive workflow steering rules for AI coding agents. | 🟣 OSS | 6.1k |
| [Y2A-Auto](https://github.com/fqscfqj/Y2A-Auto) | Automated tool for migrating YouTube videos to AcFun and Bilibili with AI translation and moderation. | 🟣 OSS | 5k |
| [eko](https://github.com/FellouAI/eko) | Eko (Eko Keeps Operating) - Build Production-ready Agentic Workflow with Natural Language - eko.fellou.ai. | 🟣 OSS | 5k |
| [itsaplan](https://github.com/croffasia/itsaplan) | Planning tool for agent workflows. | 🟣 OSS | 2.3k |
| [LoopForge](https://github.com/Tencent/LoopForge) | Self-hosted workflows for coding-agent delivery. Orchestrate CodeBuddy, Codex and Claude Code with scripts and human approval gates. | 🟣 OSS | 2.1k |
| [tg-signer](https://github.com/amchii/tg-signer) | Automated Telegram tasks including message monitoring, forwarding, and AI replies. | 🟣 OSS | 1.1k |

## n8n templates & tooling

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [n8n-workflows](https://github.com/Zie619/n8n-workflows) | Large searchable archive of n8n workflows. | 🟣 OSS | 57.3k |
| [awesome-n8n-templates](https://github.com/enescingoz/awesome-n8n-templates) | 280+ ready-to-use n8n workflow templates for email, chat, AI agents, RAG and DevOps. | 🟣 OSS | 26.4k |
| [self-hosted-ai-starter-kit](https://github.com/n8n-io/self-hosted-ai-starter-kit) | Template that sets up a local, self-hosted AI environment for building n8n AI workflows. | 🟣 OSS | 15.4k |
| [cc-wf-studio](https://github.com/breaking-brake/cc-wf-studio) | Visual workflow editor for Claude Code. | 🟣 OSS | 5.5k |
| [n8n-ai-automations](https://github.com/lucaswalter/n8n-ai-automations) | Collection of n8n workflows and templates for AI automation and agents. | 🟣 OSS | 1.7k |
| [n8n-as-code](https://github.com/EtienneLescot/n8n-as-code) | Gives AI agents n8n node schemas and templates to build workflows as code. | 🟣 OSS | 1.7k |

## More tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [ADAS](https://github.com/ShengranHu/ADAS) | Automated Design of Agentic Systems. github. | 🟣 OSS | — |
| [AgentGPT](https://github.com/reworkd/AgentGPT) | Deploy AI agents in the browser with zero local setup required. | 🟣 OSS | — |
| [AgentK](https://github.com/mikekelly/AgentK) | An autoagentic AGI that is self-evolving and modular. github. | 🟣 OSS | — |
| [Amazon Bedrock Agents](https://aws.amazon.com/bedrock/agents) | AWS managed agent service. | — | — |
| [Azure AI Foundry](https://ai.azure.com) | Full-stack AI platform with agent capabilities. | — | — |
| [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) | Anthropic's hosted agent execution environment (public beta, April 2026). Stateful sessions, built-in sandboxing, and tool execution without managing your own… | — | — |
| [Google Gemini Enterprise Agent Platform](https://cloud.google.com/products/gemini-enterprise-agent-platform) | Google Cloud's agent development platform (formerly Vertex AI Agent Builder). | — | — |
| [Kwant](https://github.com/alexsergivan/kwant) | Open-source, self-hosted team of AI agents in one Rust binary with spaces, local models, @mention handoffs and approvals. | 🟣 OSS | — |
| [LazyMind](https://github.com/LazyAGI/LazyMind) | Self-hosted skill runtime for workflows with persisted state and artifacts. | 🟣 OSS | — |
| [Lindy](https://www.lindy.ai) | No-code agents. 3000+ integrations. | — | — |
| [LlamaIndex Workflows](https://developers.llamaindex.ai/python/llamaagents/workflows) | Event-driven orchestration framework for building complex agentic systems. | — | — |
| [LLMGraph](https://llmgraph.ai) | Visual canvas for building RAG chatbots and AI agents with one-click deploy to REST API or chat widget. | — | — |
| [Make](https://www.make.com/en) | Visual workflow automation platform with AI capabilities and drag-and-drop scenario builder. | — | — |
| [Microsoft Copilot Studio](https://copilotstudio.microsoft.com) | Low-code agent builder. Integrates with M365, Dynamics, Power Platform. | — | — |
| [OpenAI Assistants API](https://platform.openai.com/docs/assistants/overview) | OpenAI's managed agent platform with tools and retrieval. | — | — |
| [Relevance AI](https://relevanceai.com) | No-code agents for sales, support, research. | — | — |
| [RestGPT](https://github.com/Yifan-Song793/RestGPT) | An LLM-based autonomous agent controlling real-world applications via RESTful APIs. github. | 🟣 OSS | — |
| [Syl](https://www.usesyl.com) 🔌 | Hosted app for building teams of AI teammates that share conversations, keep memory, and run scheduled routines. | — | — |
| [Wordware](https://www.wordware.ai) | Web-hosted IDE where domain experts collaborate with AI engineers to build agent workflows. | — | — |
| [Workato Agent Studio](https://www.workato.com/agentstudio) | No-code platform for building, deploying, and governing enterprise AI agents that reason, orchestrate multi-step workflows, and take actions across… | — | — |
| [Zapier AI](https://zapier.com) | Connects 7000+ apps with natural language workflow creation for no-code agent automation. | — | — |
