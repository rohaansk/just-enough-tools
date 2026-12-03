# Deployment & Agent Infrastructure

[← Back to the catalog](../README.md#deployment--agent-infrastructure) · [Search on the website](https://your_github_username.github.io/awesome-ai-agent-tools/#cat=deploy)

*🧱 Building Blocks* · 102 tools

Host, serve, scale and secure agents in production.

## ★ Start here

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Modal](https://modal.com) | Serverless compute and GPUs for agents and models. | 🟡 Free tier | — |
| [Cloudflare Agents](https://github.com/cloudflare/agents) | Build and deploy stateful agents on Workers. | 🟡 Free tier | 6k |
| [LangGraph Platform](https://www.langchain.com/langgraph-platform) | Managed deployment for long-running agents. | 🔵 Paid | — |
| [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore) | Runtime, memory, identity and gateway for agents on AWS. | 🔵 Paid | — |
| [Trigger.dev](https://github.com/triggerdotdev/trigger.dev) | Background jobs and durable AI tasks in TypeScript. | 🟣 OSS + Cloud | 16.8k |

**Jump to:** [Model serving](#model-serving) (25) · [MLOps platforms & pipelines](#mlops-platforms--pipelines) (22) · [Self-hosting & PaaS](#self-hosting--paas) (13) · [Kubernetes for AI workloads](#kubernetes-for-ai-workloads) (10) · [Durable execution & background agents](#durable-execution--background-agents) (9) · [Experiment tracking](#experiment-tracking) (8) · [Serverless](#serverless) (5) · [GitOps, CI & dev environments](#gitops-ci--dev-environments) (2) · [More tools](#more-tools) (3)

## Model serving

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [FastChat](https://github.com/lm-sys/FastChat) | Open platform for training, serving, and evaluating large language models. | 🟣 OSS | 39.6k |
| [onnx](https://github.com/onnx/onnx) | Open standard format for portable, interoperable ML models. | 🟣 OSS | 21.7k |
| [triton-inference-server/server](https://github.com/triton-inference-server/server) | NVIDIA's multi-framework inference server with dynamic batching and ensembles. | 🟣 OSS | 11.1k |
| [inference](https://github.com/xorbitsai/inference) | Unified production API to serve LLMs, embeddings, and multimodal models. | 🟣 OSS | 9.7k |
| [cog](https://github.com/replicate/cog) | Containers for machine learning: package models reproducibly behind an API. | 🟣 OSS | 9.5k |
| [BentoML](https://github.com/bentoml/BentoML) | Build and serve model inference APIs, job queues, and multi-model pipelines. | 🟣 OSS | 8.9k |
| [dynamo](https://github.com/ai-dynamo/dynamo) | Datacenter-scale distributed inference serving framework from NVIDIA. | 🟣 OSS | 8.5k |
| [ogx](https://github.com/ogx-ai/ogx) | OpenAI-compatible agentic API server; run any model on any infrastructure. | 🟣 OSS | 8.5k |
| [lmdeploy](https://github.com/InternLM/lmdeploy) | Toolkit for compressing, deploying, and serving LLMs at high throughput. | 🟣 OSS | 8.1k |
| [serving](https://github.com/tensorflow/serving) | Flexible, high-performance serving system for machine learning models. | 🟣 OSS | 6.4k |
| [kserve](https://github.com/kserve/kserve) | Standardized serverless inference platform on Kubernetes for predictive and generative AI. | 🟣 OSS | 6.2k |
| [llm-d](https://github.com/llm-d/llm-d) | Kubernetes-native distributed LLM inference with state-of-the-art performance. | 🟣 OSS | 5.3k |
| [aibrix](https://github.com/vllm-project/aibrix) | Cost-efficient, pluggable infrastructure components for GenAI inference. | 🟣 OSS | 5.2k |
| [seldon-core](https://github.com/SeldonIO/seldon-core) | MLOps framework to package, deploy, monitor, and manage production ML models. | 🟣 OSS | 4.8k |
| [CTranslate2](https://github.com/OpenNMT/CTranslate2) | Fast inference engine for Transformer models in C++ and Python. | 🟣 OSS | 4.8k |
| [LightLLM](https://github.com/ModelTC/LightLLM) | Lightweight, easy-to-scale, high-speed Python LLM serving framework. | 🟣 OSS | 4.4k |
| [LitServe](https://github.com/Lightning-AI/LitServe) | Minimal Python framework for building custom AI inference servers with control over batching and scaling. | 🟣 OSS | 4k |
| [vllm-ascend](https://github.com/vllm-project/vllm-ascend) | Community hardware plugin running vLLM on Huawei Ascend NPUs. | 🟣 OSS | 3.1k |
| [leptonai](https://github.com/leptonai/leptonai) | A Pythonic framework to simplify AI service building. | 🟣 OSS | 2.8k |
| [production-stack](https://github.com/vllm-project/production-stack) | Reference system for Kubernetes-native, cluster-wide vLLM deployment. | 🟣 OSS | 2.7k |
| [deepdetect](https://github.com/jolibrain/deepdetect) | Deep learning server and CLI for Torch and TensorRT models. | 🟣 OSS | 2.5k |
| [sonar](https://github.com/dphnAI/sonar) | Large-scale LLM inference engine, successor of the Aphrodite Engine fork. | 🟣 OSS | 1.9k |
| [nndeploy](https://github.com/nndeploy/nndeploy) | High-performance framework for deploying AI models such as LLMs and diffusion models. | 🟣 OSS | 1.9k |
| [rtp-llm](https://github.com/alibaba/rtp-llm) | Alibaba's high-performance LLM inference engine. | 🟣 OSS | 1.4k |
| [truss](https://github.com/basetenlabs/truss) | The simplest way to package and serve AI/ML models in production. | 🟣 OSS | 1.2k |

## MLOps platforms & pipelines

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Airflow](https://github.com/apache/airflow) | The de-facto platform for orchestrating ML and data pipelines in production. | 🟣 OSS | 47.5k |
| [ray](https://github.com/ray-project/ray) | Ray is an AI compute engine. Ray consists of a core distributed runtime and a set of AI Libraries for accelerating ML workloads. | 🟣 OSS | 44.3k |
| [Argo-Workflows](https://github.com/argoproj/argo-workflows) | Kubernetes-native workflow engine for orchestrating ML and agent pipelines. | 🟣 OSS | 17.1k |
| [kubeflow](https://github.com/kubeflow/kubeflow) | Machine Learning Toolkit for Kubernetes. | 🟣 OSS | 16k |
| [skypilot](https://github.com/skypilot-org/skypilot) | Multi-cloud AI compute orchestration for training and serving. | 🟣 OSS | 10.8k |
| [metaflow](https://github.com/Netflix/metaflow) | Build, Manage and Deploy AI/ML Systems. | 🟣 OSS | 10.3k |
| [reef](https://github.com/Human-Agent-Society/reef) | Serves agent traffic, records feedback, and publishes versioned weight or harness updates. | 🟣 OSS | 7.8k |
| [rainbond](https://github.com/goodrain/rainbond) | An open-source container platform for deploying and managing applications and AI services. | 🟣 OSS | 6.3k |
| [gpustack](https://github.com/gpustack/gpustack) | GPU cluster manager for vLLM/SGLang serving and on-demand GPU instances. | 🟣 OSS | 6.1k |
| [zenml](https://github.com/zenml-io/zenml) | ZenML : One AI Platform from Pipelines to Agents. https://zenml.io. | 🟣 OSS | 5.6k |
| [pipelines](https://github.com/kubeflow/pipelines) | Portable, scalable machine learning workflows on Kubernetes. | 🟣 OSS | 4.3k |
| [cml](https://github.com/iterative/cml) | CI/CD tool for machine learning projects. | 🟣 OSS | 4.2k |
| [csghub](https://github.com/OpenCSGs/csghub) | Open-source platform for managing LLMs, datasets, and AI assets with Hugging Face compatibility. | 🟣 OSS | 4.1k |
| [FedML](https://github.com/FedML-AI/FedML) | Unified library for distributed training, model serving, and federated learning. | 🟣 OSS | 4.1k |
| [huggingfacehub](https://github.com/huggingface/huggingface_hub) | Official CLI and Python client for the Hugging Face model Hub. | 🟣 OSS | 4.1k |
| [polyaxon](https://github.com/polyaxon/polyaxon) | AI orchestration and control plane for ML workloads. | 🟣 OSS | 3.7k |
| [dstack](https://github.com/dstackai/dstack) | Orchestrate training and inference across GPU clouds, K8s, and bare metal. | 🟣 OSS | 2.3k |
| [tfx](https://github.com/tensorflow/tfx) | End-to-end platform for deploying production ML pipelines. | 🟣 OSS | 2.2k |
| [mlrun](https://github.com/mlrun/mlrun) | MLOps platform for continuous ML applications across their lifecycle. | 🟣 OSS | 1.7k |
| [kitops](https://github.com/kitops-ml/kitops) | CNCF tool for packaging and versioning AI/ML models, datasets and code as OCI artifacts. | 🟣 OSS | 1.4k |
| [kaito](https://github.com/kaito-project/kaito) | Kubernetes AI Toolchain Operator for managing AI workloads on Kubernetes. | 🟣 OSS | 1k |
| [csghub-server](https://github.com/OpenCSGs/csghub-server) | Backend server for managing datasets, models, inference, fine-tuning, and application spaces. | 🟣 OSS | 1k |

## Self-hosting & PaaS

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [CodexBar](https://github.com/steipete/CodexBar) | Menu-bar usage tracker for Codex and other coding agents. | 🟣 OSS | 23.2k |
| [sealos](https://github.com/labring/sealos) | Kubernetes-based cloud platform that deploys projects from GitHub or an AI coding agent. | 🟣 OSS | 18.4k |
| [peon-ping](https://github.com/PeonPing/peon-ping) | Warcraft III Peon voice notifications for Claude Code, Codex, IDEs and any AI agent, so you can stop babysitting your terminal. | 🟣 OSS | 5.1k |
| [cli-printing-press](https://github.com/mvanhorn/cli-printing-press) | Finds every API's hidden identity, absorbs competing tools' features, then builds the GOAT CLI, designed for AI agents first. | 🟣 OSS | 5k |
| [vapi-network](https://github.com/vAPI-Network/vapi-network) | Buyer-controlled client for x402 API payments in USDC on Base, so agents can pay for APIs. | 🟣 OSS | 4.8k |
| [claude-swap](https://github.com/realiti4/claude-swap) | Switch between multiple Claude Code accounts, with automatic rate-limit rotation, usage dashboard, and parallel sessions. | 🟣 OSS | 4.7k |
| [floorplan](https://github.com/haydenschmitty/floorplan) | See how your app actually fits together: an interactive, plain-English map of your codebase, drawn by Claude or Codex. | 🟣 OSS | 4.6k |
| [reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) | Reverse engineer any website into a typed API client. Works with Claude Code, Codex, Cursor and OpenCode. | 🟣 OSS | 3.7k |
| [Lithe-IDEA](https://github.com/1lck/Lithe-IDEA) | A lightweight, cross-platform IDE for the AI era, with on-demand tools and services. | 🟣 OSS | 2.6k |
| [unigit-ecosystem](https://github.com/adtexterry-lgtm/unigit-ecosystem) | UNIGIT public brand and ecosystem hub: AI should work for everyone. | 🟣 OSS | 2.3k |
| [gortex](https://github.com/zzet/gortex) | High-performance code-intelligence engine for AI agents and IDEs, supporting 257 languages across multiple repositories. | 🟣 OSS | 2.1k |
| [uniterm](https://github.com/ys-ll/uniterm) | All-in-one terminal covering 30+ protocols (SSH, RDP, SFTP, databases, Kubernetes) with a built-in AI assistant. | 🟣 OSS | 1.2k |
| [pgschema](https://github.com/pgplex/pgschema) | Terraform-style, declarative Postgres schema migration. Agent friendly. | 🟣 OSS | 1.1k |

## Kubernetes for AI workloads

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [vcluster](https://github.com/loft-sh/vcluster) | Virtual Kubernetes clusters for multi-tenant AI and inference workloads. | 🟣 OSS | 11.4k |
| [keda](https://github.com/kedacore/keda) | Event-driven autoscaling for Kubernetes, including scale-to-zero GPU inference. | 🟣 OSS | 10.7k |
| [volcano](https://github.com/volcano-sh/volcano) | Cloud-native batch scheduling system for AI and HPC workloads. | 🟣 OSS | 6.1k |
| [kueue](https://github.com/kubernetes-sigs/kueue) | Kubernetes-native job queueing for batch AI and ML workloads. | 🟣 OSS | 3.2k |
| [kuberay](https://github.com/kuberay-project/kuberay) | Toolkit to run Ray AI applications on Kubernetes. | 🟣 OSS | 2.8k |
| [trainer](https://github.com/kubeflow/trainer) | Distributed model training and LLM fine-tuning on Kubernetes. | 🟣 OSS | 2.3k |
| [dlrover](https://github.com/intelligent-machine-learning/dlrover) | Distributed deep learning system for LLM training on Kubernetes. | 🟣 OSS | 1.7k |
| [KAI-Scheduler](https://github.com/kai-scheduler/KAI-Scheduler) | Kubernetes-native scheduler for large-scale AI workloads. | 🟣 OSS | 1.6k |
| [kubeai](https://github.com/kubeai-project/kubeai) | Kubernetes operator for serving LLM, VLM, embedding, and speech models in production. | 🟣 OSS | 1.3k |
| [yunikorn-core](https://github.com/apache/yunikorn-core) | Apache YuniKorn scheduler core for big-data and ML job placement. | 🟣 OSS | 1k |

## Durable execution & background agents

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [conductor](https://github.com/conductor-oss/conductor) | Conductor is an event driven agentic workflow engine providing durable and highly resilient execution engine for applications and AI Agents. | 🟣 OSS | 32.5k |
| [loopx](https://github.com/loopx-project/loopx) | Control plane with durable state kernel for long-horizon agents. | 🟣 OSS | 6.7k |
| [julep](https://github.com/julep-ai/julep) | Durable, composable AI agents with crash-and-resume flows. | 🟣 OSS | 6.6k |
| [inngest](https://github.com/inngest/inngest) | Event-driven durable functions with first-class AI step support. | 🟣 OSS | 6k |
| [restate](https://github.com/restatedev/restate) | Resilient applications with durable workflows that tolerate any failure. | 🟣 OSS | 4.7k |
| [rivet-dev/agents](https://github.com/rivet-dev/agents) | Runs each agent as a durable process whose memory survives restarts. | 🟣 OSS | 1.6k |
| [chidori](https://github.com/ThousandBirdsInc/chidori) | Agent framework where every run is durable, replayable and resumable. | 🟣 OSS | 1.4k |
| [agent-foundation](https://github.com/converge-ai-labs/agent-foundation) | Platform to build, run, and manage AI agents at scale with durable execution. | 🟣 OSS | 1.3k |
| [sre](https://github.com/SmythOS/sre) | Cloud-native runtime environment for building, running and managing intelligent agents. | 🟣 OSS | 1.3k |

## Experiment tracking

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [mlflow](https://github.com/mlflow/mlflow) | The open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams of. | 🟣 OSS | 28.8k |
| [marimo](https://github.com/marimo-team/marimo) | A reactive notebook for Python — run reproducible experiments, query with SQL, execute as a. | 🟣 OSS | 23.6k |
| [optuna](https://github.com/optuna/optuna) | Automatic hyperparameter optimization framework for ML. | 🟣 OSS | 15k |
| [wandb](https://github.com/wandb/wandb) | The AI developer platform. Use Weights & Biases to train and fine-tune models, and manage models from experimentation to production. | 🟣 OSS | 11.3k |
| [clearml](https://github.com/clearml/clearml) | ClearML - Auto-Magical CI/CD to streamline your AI workload. Experiment Management, Data. | 🟣 OSS | 6.9k |
| [aim](https://github.com/aimhubio/aim) | Self-hostable experiment tracker built for high-volume run comparison. | 🟣 OSS | 6.3k |
| [SwanLab](https://github.com/SwanHubX/SwanLab) | Experiment tracking and visualization for AI training. | 🟣 OSS | 4.4k |
| [katib](https://github.com/kubeflow/katib) | Automated hyperparameter tuning and neural architecture search on K8s. | 🟣 OSS | 1.7k |

## Serverless

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [faas](https://github.com/openfaas/faas) | Serverless functions made simple, on Kubernetes or faasd. | 🟣 OSS | 26.3k |
| [fission](https://github.com/fission/fission) | Fast and simple serverless functions for Kubernetes. | 🟣 OSS | 8.9k |
| [nuclio](https://github.com/nuclio/nuclio) | High-performance serverless event and data processing platform. | 🟣 OSS | 5.8k |
| [tau](https://github.com/taubyte/tau) | Fullstack workspace for humans and machines. | 🟣 OSS | 5.2k |
| [open-compute](https://github.com/elliothux/open-compute) | A self-hosted platform providing Cloudflare Workers-compatible runtime services. | 🟣 OSS | 3.7k |

## GitOps, CI & dev environments

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [argo-cd](https://github.com/argoproj/argo-cd) | GitOps continuous delivery for Kubernetes; how agents ship to clusters. | 🟣 OSS | 24.6k |
| [Moltworker](https://github.com/cloudflare/moltworker) | Run OpenClaw/Moltbot agents on Cloudflare Workers. | 🟣 OSS | 9.9k |

## More tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Cerebras Inference](https://www.cerebras.ai) | Fastest LLM inference delivering 1000+ tokens per second on Llama 3.3 70B with a free tier. | — | — |
| [Northflank](https://northflank.com) | Full-stack platform with GPU orchestration, Git-based CI/CD, and bring-your-own-cloud support. | — | — |
| [Railway](https://railway.com) | One-click deploy from GitHub with persistent volumes and databases for stateful agent deployments. | — | — |
