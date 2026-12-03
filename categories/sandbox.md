# Code Execution & Sandboxes

[← Back to the catalog](../README.md#code-execution--sandboxes) · [Search on the website](https://rohaansk.github.io/just-enough-tools/#cat=sandbox)

*🔧 Tools Your Agent Can Call* · 70 tools

Run model-written code safely. Prefer an isolated sandbox over the host.

## ★ Start here

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [E2B](https://github.com/e2b-dev/e2b) | Secure cloud sandboxes purpose-built for running AI-generated code. | 🟣 OSS + Cloud | 15.1k |
| [Daytona](https://github.com/daytonaio/daytona) 🗄️ | Fast, elastic sandboxes for executing AI-generated code. | 🟣 OSS + Cloud | 71.2k |
| [Modal Sandboxes](https://modal.com/docs/guide/sandbox) | Run untrusted code in isolated containers with GPUs on demand. | 🟡 Free tier | — |
| [Riza](https://riza.io) | WASM-isolated code execution API with no host access. | 🟡 Free tier | — |
| [Azure Container Apps dynamic sessions](https://learn.microsoft.com/azure/container-apps/sessions) | Hyper-V isolated sandboxes that spin up per session. | 🔵 Paid | — |
| [Open Interpreter](https://github.com/openinterpreter/openinterpreter) | Natural-language interface that runs code on your machine. | 🟣 OSS | 69k |
| [microsandbox](https://github.com/zerocore-ai/microsandbox) | Self-hosted microVM sandboxes for untrusted code. | 🟣 OSS | 9.3k |
| [Vercel Sandbox](https://github.com/vercel/sandbox) | Ephemeral Firecracker microVMs for running untrusted and AI-generated code. | 🟡 Free tier | 237 |

**Jump to:** [Sandboxes](#sandboxes) (30) · [Isolation runtimes & dev environments](#isolation-runtimes--dev-environments) (20) · [Framework built-in tools](#framework-built-in-tools) (3) · [MCP server](#mcp-server) (5) · [More tools](#more-tools) (4)

## Sandboxes

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [NemoClaw](https://github.com/NVIDIA/NemoClaw) | Runs agents such as Hermes and OpenClaw inside NVIDIA OpenShell sandboxes with managed inference. | 🟣 OSS | 23.1k |
| [keploy](https://github.com/keploy/keploy) | Open-source platform for creating safe, isolated production sandboxes for API, integration, and E2E testing. | 🟣 OSS | 20.1k |
| [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Secure, Fast, and Extensible Sandbox runtime for AI agents. | 🟣 OSS | 18.1k |
| [CubeSandbox](https://github.com/TencentCloud/CubeSandbox) | Instant, concurrent, secure sandboxes for agents. | 🟣 OSS | 13.5k |
| [nasiko](https://github.com/Nasiko-Labs/nasiko) | Open runtime for running and securing AI agents. | 🟣 OSS | 11.9k |
| [monty](https://github.com/pydantic/monty) | Minimal, secure Python interpreter in Rust for running LLM-written code. | 🟣 OSS | 9.2k |
| [substrate](https://github.com/agent-substrate/substrate) | Secure agent execution runtime for running sandboxes at high density. | 🟣 OSS | 8.7k |
| [smolvm](https://github.com/smol-machines/smolvm) | Embeddable, portable, branchable virtual machine for safely running agents locally. | 🟣 OSS | 7.3k |
| [sandbox](https://github.com/agent-infra/sandbox) 🔌 | All-in-one agent sandbox combining browser, shell, file system, MCP and VSCode server. | 🟣 OSS | 6.4k |
| [agentos](https://github.com/rivet-dev/agentos) | Lightweight Linux-compatible sandboxes powered by WebAssembly. | 🟣 OSS | 4.9k |
| [agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) | Kubernetes controller for isolated, stateful sandboxes for agent workloads. | 🟣 OSS | 4.8k |
| [judge0](https://github.com/judge0/judge0) | Robust sandboxed code execution system for humans and AI agents. | 🟣 OSS | 4.5k |
| [open-terminal](https://github.com/open-webui/open-terminal) | Computer environment for AI agents that you can drive over plain HTTP requests. | 🟣 OSS | 3.7k |
| [mxc](https://github.com/microsoft/mxc) | Policy-driven, layered isolation and containment. | 🟣 OSS | 3.2k |
| [database-build](https://github.com/supabase-community/database-build) | In-browser Postgres sandbox with AI assistance. | 🟣 OSS | 3k |
| [piston](https://github.com/engineer-man/piston) | High performance general purpose code execution engine. | 🟣 OSS | 2.8k |
| [boxlite](https://github.com/boxlite-ai/boxlite) | Embeddable micro-VM sandbox for AI agents, from a laptop to an agentic cloud. | 🟣 OSS | 2.7k |
| [zeroboot](https://github.com/zerobootdev/zeroboot) | Sub-millisecond VM sandboxes for AI agents using copy-on-write forking. | 🟣 OSS | 2.5k |
| [agent-safehouse](https://github.com/eugene1g/agent-safehouse) | Sandbox that limits local AI agents to reading and writing only the files they need. | 🟣 OSS | 2.2k |
| [Dormice](https://github.com/BitMiracle-AI/Dormice) | Self-hosted, E2B-compatible agent sandboxes on one machine; sandboxes persist and idle at no cost. | 🟣 OSS | 2k |
| [runtime](https://github.com/e2b-dev/runtime) | The runtime behind E2B sandboxes, runnable on your own machine. | 🟣 OSS | 1.9k |
| [LitterBox](https://github.com/BlackSnufkin/LitterBox) 🔌 | Self-hosted sandbox for red teams with MCP-driven analysis. | 🟣 OSS | 1.6k |
| [e2b-dev/desktop](https://github.com/e2b-dev/desktop) | E2B sandbox with a desktop graphical environment for LLM-driven computer use. | 🟣 OSS | 1.6k |
| [ai-jail](https://github.com/akitaonrails/ai-jail) | Multi-OS sandbox that runs AI agents under tighter constraints (not fully secure). | 🟣 OSS | 1.6k |
| [kernel-images](https://github.com/kernel/kernel-images) | Browser-as-a-service infrastructure for running web agents and automations. | 🟣 OSS | 1.2k |
| [sandbox-sdk](https://github.com/cloudflare/sandbox-sdk) | Official Cloudflare SDK for secure isolated containers at the edge. | 🟣 OSS | 1.2k |
| [llm-sandbox](https://github.com/vndee/llm-sandbox) | Lightweight, portable Python library providing a sandboxed code interpreter runtime for LLMs. | 🟣 OSS | 1.2k |
| [wuying-agentbay-sdk](https://github.com/agentbay-ai/wuying-agentbay-sdk) | Cloud sandbox SDK for running AI agents in isolated environments. | 🟣 OSS | 1.1k |
| [sablejs](https://github.com/ErosZy/sablejs) | Sandbox for safely executing user plugins, rules, and AI-generated JavaScript in browsers. | 🟣 OSS | 1.1k |
| [clawk](https://github.com/clawkwork/clawk) | Provides coding agents a disposable Linux microVM sandbox instead of a laptop. | 🟣 OSS | 1.1k |

## Isolation runtimes & dev environments

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Docker](https://github.com/moby/moby) | Collaborative container platform project behind Docker for isolation. | 🟣 OSS | 72.3k |
| [compose](https://github.com/docker/compose) | Define and run multi-container applications with Docker. | 🟣 OSS | 39.2k |
| [Firecracker](https://github.com/firecracker-microvm/firecracker) | Secure and fast microVMs for serverless sandbox workloads. | 🟣 OSS | 38.3k |
| [lima](https://github.com/lima-vm/lima) | Linux virtual machines focused on running containers as isolation. | 🟣 OSS | 22.5k |
| [containerd](https://github.com/containerd/containerd) | Open and reliable container runtime for sandbox execution. | 🟣 OSS | 21.6k |
| [wasmer](https://github.com/wasmerio/wasmer) | Fast and lightweight sandboxes for apps and AI agents. | 🟣 OSS | 21.3k |
| [gVisor](https://github.com/gvisor/gvisor) | Application kernel for containers with strong syscall isolation. | 🟣 OSS | 20.2k |
| [wasmtime](https://github.com/bytecodealliance/wasmtime) | Lightweight, fast, secure WebAssembly runtime for sandboxed code. | 🟣 OSS | 18.9k |
| [coder](https://github.com/coder/coder) | Secure remote development environments for developers and their agents. | 🟣 OSS | 17.5k |
| [gitpod](https://github.com/gitpod-io/gitpod) | On-demand cloud development environments for secure coding. | 🟣 OSS | 13.8k |
| [Claude-Cage](https://github.com/Lee-xeo/Claude-Cage) | Lightweight virtual machine purpose-built for Claude that uses a configurable network proxy. Multi-platform, with multi-account management, remote deployment, and mobile… | 🟣 OSS | 10.1k |
| [bubblewrap](https://github.com/containers/bubblewrap) | Unprivileged low-level sandboxing tool used by Flatpak. | 🟣 OSS | 9.7k |
| [Kata Containers](https://github.com/kata-containers/kata-containers) | Lightweight VMs with container UX and VM-level isolation. | 🟣 OSS | 9.3k |
| [docker-py](https://github.com/docker/docker-py) | Python library for the Docker Engine API and container control. | 🟣 OSS | 7.2k |
| [wazero](https://github.com/wazero/wazero) | Zero-dependency WebAssembly runtime for Go developers. | 🟣 OSS | 6.5k |
| [mirrord](https://github.com/metalbear-co/mirrord) | Run any process, on your machine or in an AI agent's environment, as if it were a pod in your Kubernetes cluster: real env vars, DNS, networ. | 🟣 OSS | 5.4k |
| [nsjail](https://github.com/google/nsjail) | Lightweight process isolation using Linux namespaces and seccomp. | 🟣 OSS | 4.2k |
| [Sysbox](https://github.com/nestybox/sysbox) | Next-generation runc running systemd, Docker, and Kubernetes securely. | 🟣 OSS | 4k |
| [layerfs](https://github.com/Ephemeral-AI-Lab/layerfs) | Copy-on-write workspace filesystem for parallel AI agent execution and checkpointing. | 🟣 OSS | 2.9k |
| [dory](https://github.com/Augani/dory) | Apple Silicon dev environment with Docker, Compose, Kubernetes, VMs and agent sandboxes. | 🟣 OSS | 1.6k |

## Framework built-in tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Python](https://python.org) | Built-in tool that writes and runs Python scripts. | 🟣 OSS | — |
| [Python REPL](https://python.langchain.com) | Run Python in-process; fine locally, risky in production. | 🟣 OSS | — |
| [Shell](https://www.gnu.org/software/bash) | Run shell commands; always sandbox this one. | 🟣 OSS | — |

## MCP server

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [mcp-server-js](https://github.com/yepcode/mcp-server-js) 🔌 🎖️ | Run LLM-generated code in a YepCode sandbox and create custom MCP tools in JavaScript or Python with npm and PyPI packages. | 🟣 OSS | 49 |
| [cmdshellmcp](https://github.com/ag88/cmdshellmcp) 🔌 🎖️ | A constrained command and file-operation MCP server for AI agents. Limits command execution through an explicit allowlist, lets every tool be individually disabled, and… | 🟣 OSS | 4 |
| [reachpad-mcp](https://github.com/Reachpad/reachpad-mcp) 🔌 🎖️ | Persistent cloud dev environments for coding agents: create, run commands, checkpoint and fork, with files, services and terminal state kept between calls. | 🟣 OSS | 3 |
| [onlinecompiler-mcp](https://github.com/onlinecompiler-io/onlinecompiler-mcp) 🔌 🎖️ | Run and judge code in 46 languages, each run in a fresh sandbox with no network: run code with input, check it against test cases and judge stored problems. | 🟣 OSS | 1 |
| [sandbox-as-a-service-mcp](https://github.com/fstandhartinger/sandbox-as-a-service-mcp) 🔌 🎖️ | Dedicated Linux VM sandboxes for untrusted, model-generated code: run commands, move files, expose a preview URL and destroy the VM. | 🟣 OSS | — |

## More tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [E2B MCP Server](https://github.com/e2b-dev/mcp-server) 🔌 🎖️ 🗄️ | Official MCP server that gives agents an E2B code sandbox. | 🟡 Free tier | 394 |
| [Ailoy](https://github.com/brekkylab/ailoy) | Open-source agent SDK that runs each agent in its own microVM sandbox, for Python, Node.js and Rust. Apache-2.0. | 🟣 OSS | 239 |
| [CodeSandbox SDK](https://github.com/codesandbox/codesandbox-sdk) | Programmatically create and run microVM sandboxes. | 🟡 Free tier | 116 |
| [AI Mind](https://docs.crewai.com/en/tools/ai-ml/aimindtool) | Natural-language interface that queries many data sources at once (MindsDB). | 🟡 Free tier | — |
