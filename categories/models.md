# Models, Gateways & Inference

[← Back to the catalog](../README.md#models-gateways--inference) · [Search on the website](https://rohaansk.github.io/just-enough-tools/#cat=models)

*🧱 Building Blocks* · 354 tools

LLM APIs, routers, gateways, local runners and open models.

## ★ Start here

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [OpenRouter](https://openrouter.ai) | One API for hundreds of models with fallbacks and routing. | 🔵 Paid | — |
| [LiteLLM](https://github.com/BerriAI/litellm) | Call 100+ LLM APIs in OpenAI format; proxy with budgets. | 🟣 OSS | 66.3k |
| [Ollama](https://github.com/ollama/ollama) | Run open models locally with one command. | 🟣 OSS | 191.7k |
| [vLLM](https://github.com/vllm-project/vllm) | High-throughput LLM serving engine. | 🟣 OSS | 99.8k |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | LLM inference in C/C++ on almost any hardware. | 🟣 OSS | 141.1k |
| [Groq](https://groq.com) | Very fast inference for open models. | 🟡 Free tier | — |
| [Portkey Gateway](https://github.com/Portkey-AI/gateway) | AI gateway with routing, retries and guardrails. | 🟣 OSS + Cloud | 13.6k |

**Jump to:** [Serving](#serving) (97) · [On-device, mobile & browser](#on-device-mobile--browser) (50) · [Training & fine-tuning](#training--fine-tuning) (42) · [AI gateways](#ai-gateways) (31) · [KV cache, kernels & speculative decoding](#kv-cache-kernels--speculative-decoding) (29) · [Apple Silicon & MLX](#apple-silicon--mlx) (20) · [Hardware fit & benchmarks](#hardware-fit--benchmarks) (19) · [Quantization & compression](#quantization--compression) (16) · [Coding-agent & API translation proxies](#coding-agent--api-translation-proxies) (12) · [Smart model routers](#smart-model-routers) (6) · [Router research & benchmarks](#router-research--benchmarks) (4) · [Free LLM API directories](#free-llm-api-directories) (3) · [Free-tier routers & gateways](#free-tier-routers--gateways) (3) · [More tools](#more-tools) (15)

## Serving

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Strata](https://github.com/Niko1221/Strata) | One-click local inference engine for Qwen models with OpenAI and Anthropic APIs. | 🟣 OSS | 70.8k |
| [colibri](https://github.com/JustVugg/colibri) | Pure C inference engine that runs large mixture-of-experts models by streaming experts from disk. | 🟣 OSS | 57.9k |
| [LocalAI](https://github.com/mudler/LocalAI) | LocalAI is the open-source AI engine. Run any model - LLMs, vision, voice, image, video - on any hardware. No GPU required. | 🟣 OSS | 51.2k |
| [exo](https://github.com/exo-explore/exo) | Run frontier AI models locally across a cluster of everyday devices. | 🟣 OSS | 49k |
| [airllm](https://github.com/lyogavin/airllm) | AirLLM 70B inference with single 4GB GPU. | 🟣 OSS | 44.7k |
| [BitNet](https://github.com/microsoft/BitNet) | Official inference framework for 1-bit LLMs. | 🟣 OSS | 43.1k |
| [sglang](https://github.com/sgl-project/sglang) | Fast serving with structured generation and prefix caching. | 🟣 OSS | 40.3k |
| [Qwen3.6-Plus](https://github.com/QwenLM/Qwen3) | Qwen3 is the large language model series developed by Qwen team, Alibaba Cloud. | 🟣 OSS | 27.8k |
| [Llamafile](https://github.com/mozilla-ai/llamafile) | Distribute and run LLMs with a single file. | 🟣 OSS | 27k |
| [magnitude](https://github.com/magnitudedev/magnitude) | Agent inference engine that tunes its kernels to your hardware. | 🟣 OSS | 25.8k |
| [ds4](https://github.com/antirez/ds4) | Local inference engine for DeepSeek 4 on Metal, CUDA and ROCm. | 🟣 OSS | 25.4k |
| [mlc-llm](https://github.com/mlc-ai/mlc-llm) | Universal LLM Deployment Engine with ML Compilation. | 🟣 OSS | 23.7k |
| [candle](https://github.com/huggingface/candle) | Minimalist ML framework for Rust with CUDA and inference support. | 🟣 OSS | 21.6k |
| [gpt-oss](https://github.com/openai/gpt-oss) | Open-weight gpt-oss-120b and gpt-oss-20b language models from OpenAI. | 🟣 OSS | 20.7k |
| [ktransformers](https://github.com/kvcache-ai/ktransformers) | CPU-GPU heterogeneous inference for giant MoE models on modest hardware. | 🟣 OSS | 19.8k |
| [FreeToken](https://github.com/FlashML-org/FreeToken) | Datacenter-scale model serving on your desktop for massive local models. | 🟣 OSS | 18.2k |
| [Qwen3-Coder](https://github.com/QwenLM/Qwen3-Coder) | Open-weights code language model series from the Qwen team. | 🟣 OSS | 16.9k |
| [burn](https://github.com/tracel-ai/burn) | Next-generation deep learning framework for Rust: flexible and portable. | 🟣 OSS | 16.5k |
| [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) | NVIDIA's official optimized inference engine for LLMs on CUDA GPUs. | 🟣 OSS | 15.4k |
| [tvm](https://github.com/apache/tvm) | An open machine learning compiler framework. | 🟣 OSS | 14k |
| [OpenLLM](https://github.com/bentoml/OpenLLM) | Run any open-source LLMs, such as DeepSeek and Llama, as OpenAI compatible API endpoint in the cloud. | 🟣 OSS | 12.6k |
| [llama-cpp-python](https://github.com/abetlen/llama-cpp-python) | Python bindings for llama.cpp with an OpenAI-compatible API server. | 🟣 OSS | 10.7k |
| [basalt](https://github.com/jesdga95/basalt) | A local inference engine optimized for NVIDIA Blackwell GPUs. | 🟣 OSS | 10.7k |
| [PowerInfer](https://github.com/Tiiny-AI/PowerInfer) | High-speed LLM serving for local deployment on consumer GPUs. | 🟣 OSS | 9.9k |
| [ChatRWKV](https://github.com/BlinkDL/ChatRWKV) | Open-source ChatGPT-style chatbot powered by the RWKV RNN language model. | 🟣 OSS | 9.5k |
| [oneflow](https://github.com/Oneflow-Inc/oneflow) | Deep learning framework designed for scalability and efficiency. | 🟣 OSS | 9.4k |
| [vllm-omni](https://github.com/vllm-project/vllm-omni) | Framework for efficient inference with omni-modality models. | 🟣 OSS | 8.7k |
| [mistral.rs](https://github.com/EricLBuehler/mistral.rs) | Fast, flexible LLM inference engine in Rust with an OpenAI-compatible API. | 🟣 OSS | 8k |
| [Mooncake](https://github.com/kvcache-ai/Mooncake) | KVCache-centric disaggregated LLM serving platform behind Moonshot AI's Kimi. | 🟣 OSS | 7.4k |
| [gemma.cpp](https://github.com/google/gemma.cpp) | Lightweight standalone C++ inference engine for Google's Gemma models. | 🟣 OSS | 7.1k |
| [llama-swap](https://github.com/mostlygeek/llama-swap) | Reliably hot-swap models behind any OpenAI-compatible local server. | 🟣 OSS | 6.6k |
| [shimmy](https://github.com/Michael-A-Kuykendall/shimmy) | Pure-Rust WebGPU inference engine, GGUF-native and OpenAI-API compatible. | 🟣 OSS | 6.1k |
| [lms](https://github.com/lmstudio-ai/lms) | CLI for LM Studio's local model server. | 🟣 OSS | 5.5k |
| [audio.cpp](https://github.com/0xShug0/audio.cpp) | Pure C++ inference engine for audio models, built on ggml. | 🟣 OSS | 5.2k |
| [xla](https://github.com/openxla/xla) | A machine learning compiler for GPUs, CPUs, and ML accelerators. | 🟣 OSS | 4.7k |
| [exllamav2](https://github.com/turboderp-org/exllamav2) | A fast inference library for running LLMs locally on modern consumer-class GPUs. | 🟣 OSS | 4.7k |
| [Qwen3.8](https://github.com/QwenLM/Qwen3.8) | Qwen3.8 is the large language model series developed by Qwen team, Alibaba Group. | 🟣 OSS | 4.6k |
| [project-maya](https://github.com/mw00/project-maya) | Inference engine and API server for running large MoE models privately on one to 16 GPUs. | 🟣 OSS | 4.6k |
| [zml](https://github.com/zml/zml) | Compiler for AI models across any hardware. | 🟣 OSS | 4.6k |
| [GLM-4.5](https://github.com/zai-org/GLM-4.5) | Open foundation model focused on agentic, reasoning, and coding capabilities. | 🟣 OSS | 4.4k |
| [smollm](https://github.com/huggingface/smollm) | Collection of small language and vision models. | 🟣 OSS | 4k |
| [FastDeploy](https://github.com/PaddlePaddle/FastDeploy) | High-performance inference and deployment toolkit for LLMs and VLMs. | 🟣 OSS | 3.7k |
| [ninfer](https://github.com/Neroued/ninfer) | High-performance single-GPU inference for selected models. | 🟣 OSS | 3.7k |
| [ikllama.cpp](https://github.com/ikawrakow/ik_llama.cpp) | Fork of llama.cpp with state-of-the-art quantization formats and faster inference. | 🟣 OSS | 3.7k |
| [optimum](https://github.com/huggingface/optimum) | Hardware optimization tools to accelerate inference and training of Transformers and Diffusers. | 🟣 OSS | 3.6k |
| [PolyStrata](https://github.com/simplexai-labs/PolyStrata) | Run large AI models on your own PC with OpenAI/Anthropic API on localhost. | 🟣 OSS | 3.3k |
| [distributed-llama](https://github.com/b4rtaz/distributed-llama) | Distributed LLM inference that clusters home devices to run larger models faster. | 🟣 OSS | 3.2k |
| [ramalama](https://github.com/containers/ramalama) | Serve local AI models through familiar container workflows, from any model source. | 🟣 OSS | 3.1k |
| [cake](https://github.com/evilsocket/cake) | Distributed inference for mobile, desktop and server. | 🟣 OSS | 3.1k |
| [lucebox](https://github.com/Luce-Org/lucebox) | Speculative LLM inference server tuned for heterogeneous hardware and consumer GPUs. | 🟣 OSS | 3.1k |
| [luminal](https://github.com/luminal-ai/luminal) | Fast ML inference library written in Rust. | 🟣 OSS | 3.1k |
| [chitu](https://github.com/thu-pacman/chitu) | High-performance LLM inference framework focused on efficiency, flexibility and availability. | 🟣 OSS | 3k |
| [TensorRT](https://github.com/pytorch/TensorRT) | Compiler that speeds up PyTorch models on NVIDIA GPUs using TensorRT. | 🟣 OSS | 3k |
| [HyperQwen](https://github.com/syv-ai/HyperQwen) | Serves large Qwen models quickly on consumer 24 GB GPUs. | 🟣 OSS | 2.9k |
| [xDiT](https://github.com/xdit-project/xDiT) | Scalable inference engine for Diffusion Transformers with massive parallelism support. | 🟣 OSS | 2.8k |
| [ml-ane-transformers](https://github.com/apple-aiml-research/ml-ane-transformers) | Transformer architecture implementation optimized for Apple Neural Engine. | 🟣 OSS | 2.8k |
| [ort](https://github.com/pykeio/ort) | Fast ML inference and training for ONNX models in Rust. | 🟣 OSS | 2.7k |
| [sqliteai/warp](https://github.com/sqliteai/warp) | Embeddable C inference engine streaming model weights from NVMe to run large models beyond RAM. | 🟣 OSS | 2.6k |
| [DirectML](https://github.com/microsoft/DirectML) | High-performance, hardware-accelerated DirectX 12 library for machine learning. | 🟣 OSS | 2.6k |
| [sglang-omni](https://github.com/sgl-project/sglang-omni) | High-performance serving framework for audio and unified multimodal models. | 🟣 OSS | 2.5k |
| [kalosm](https://github.com/floneum/kalosm) | Rust library for running controllable, local pre-trained AI models. | 🟣 OSS | 2.2k |
| [llama2.mojo](https://github.com/tairov/llama2.mojo) | Llama 2 inference in a single file of pure Mojo. | 🟣 OSS | 2.1k |
| [exllamav3](https://github.com/turboderp-org/exllamav3) | Optimized quantization and inference library for LLMs on consumer GPUs. | 🟣 OSS | 2.1k |
| [onediff](https://github.com/siliconflow/onediff) | An out-of-the-box acceleration library for diffusion models. | 🟣 OSS | 2k |
| [TileRT](https://github.com/tile-ai/TileRT) | Tile-based runtime for ultra-low-latency LLM inference. | 🟣 OSS | 1.9k |
| [local-llm](https://github.com/jamesob/local-llm) | Practical notes and scripts for running LLMs locally. | 🟣 OSS | 1.9k |
| [local-studio](https://github.com/sybil-solutions/local-studio) | Control panel for local vLLM, SGLang, llama.cpp, and exllamav3 servers. | 🟣 OSS | 1.9k |
| [kvmem](https://github.com/kvmem/kvmem) | Virtualizes KV memory across inference backends for ultra-long-context local AI. | 🟣 OSS | 1.9k |
| [gollama](https://github.com/sammcj/gollama) 🗄️ | Terminal manager for your Ollama models, written in Go. | 🟣 OSS | 1.9k |
| [rknn-llm](https://github.com/airockchip/rknn-llm) | LLM inference on Rockchip NPU using RKNN toolkit. | 🟣 OSS | 1.8k |
| [StartLux-Decision](https://github.com/StartLuxLabs/StartLux-Decision) | Open decision models for calibrated probability outputs and lightweight reasoning. | 🟣 OSS | 1.8k |
| [1Cat-vLLM](https://github.com/1CatAI/1Cat-vLLM) | VLLM fork for LLM inference focused on NVIDIA V100 (SM70) GPUs. | 🟣 OSS | 1.8k |
| [Vitis-AI](https://github.com/Xilinx/Vitis-AI) | Xilinx's development stack for AI inference on Xilinx hardware platforms. | 🟣 OSS | 1.8k |
| [nobodywho](https://github.com/nobodywho-ooo/nobodywho) | Inference engine for running LLMs locally and efficiently on any device. | 🟣 OSS | 1.7k |
| [paddler](https://github.com/intentee/paddler) | Open-source LLM and VLM load balancer for self-hosting at scale. | 🟣 OSS | 1.7k |
| [LlamaEdge](https://github.com/LlamaEdge/LlamaEdge) | Run customized and fine-tuned LLMs locally or on the edge. | 🟣 OSS | 1.7k |
| [trnrt](https://github.com/RunanywhereAI/trnrt) | OpenAI-compatible LLM inference server optimized for AWS Trainium. | 🟣 OSS | 1.7k |
| [xllm](https://github.com/xLLM-AI/xllm) | High-performance inference engine for LLM, VLM and DiT models on diverse accelerators. | 🟣 OSS | 1.7k |
| [llama-modchip](https://github.com/synchopate/llama-modchip) | Run large models on CPU using speculative decoding and optimized kernels. | 🟣 OSS | 1.5k |
| [mamba.py](https://github.com/alxndrTL/mamba.py) | A simple and efficient Mamba implementation in pure PyTorch and MLX. | 🟣 OSS | 1.5k |
| [AMD-SHARK-Studio](https://github.com/nod-ai/AMD-SHARK-Studio) | Web UI for high performance machine learning distribution. | 🟣 OSS | 1.4k |
| [parallax](https://github.com/GradientHQ/parallax) | Distributed model serving framework to build your own AI cluster anywhere. | 🟣 OSS | 1.4k |
| [nixl](https://github.com/ai-dynamo/nixl) | NVIDIA Inference Xfer Library (NIXL). | 🟣 OSS | 1.4k |
| [heterogeneous-gpu-pd-lab](https://github.com/Soulmate-Halo/heterogeneous-gpu-pd-lab) | Heterogeneous GPU prefill-decode lab for accelerating large-memory hosts with dense compute cards. | 🟣 OSS | 1.4k |
| [ollama-docker](https://github.com/mythrantic/ollama-docker) | Docker Compose setup for running Ollama with its dependencies in containers. | 🟣 OSS | 1.4k |
| [OllamaSharp](https://github.com/awaescher/OllamaSharp) | NET library for integrating Ollama's local LLM serving into C# applications. | 🟣 OSS | 1.4k |
| [vLLM-2080Ti-Definitive](https://github.com/weicj/vLLM-2080Ti-Definitive) | Optimized vLLM runtime for dual RTX 2080 Ti setups. | 🟣 OSS | 1.4k |
| [cache-dit](https://github.com/vipshop/cache-dit) | PyTorch-native inference engine with cache, parallelism, quantization for diffusion models. | 🟣 OSS | 1.3k |
| [EdgeRock](https://github.com/rockmatrix-ai/EdgeRock) | Multimodal models with constant memory generation and persistent history. | 🟣 OSS | 1.3k |
| [tiny-vllm](https://github.com/jmaczan/tiny-vllm) | Build your own high performance LLM inference engine in C++ and CUDA. | 🟣 OSS | 1.2k |
| [mlx-engine](https://github.com/lmstudio-ai/mlx-engine) | LM Studio Apple MLX inference engine. | 🟣 OSS | 1.2k |
| [litert-torch](https://github.com/google-ai-edge/litert-torch) | PyTorch model conversion with LiteRT. | 🟣 OSS | 1.1k |
| [inferssd](https://github.com/wici-ai/inferssd) | Run models larger than RAM or VRAM by streaming MoE experts from SSD. | 🟣 OSS | 1.1k |
| [raft](https://github.com/NVIDIA/raft) | CUDA-accelerated primitives for machine learning and information retrieval. | 🟣 OSS | 1.1k |
| [optimum-nvidia](https://github.com/huggingface/optimum-nvidia) | Hugging Face library for optimizing and running models on NVIDIA GPUs. | 🟣 OSS | 1k |
| [Tutel](https://github.com/microsoft/Tutel) | Optimized mixture-of-experts inference library for PyTorch. | 🟣 OSS | 1k |
| [ssd](https://github.com/tanishqkumar/ssd) | Lightweight inference engine supporting speculative decoding. | 🟣 OSS | 1k |

## On-device, mobile & browser

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [mediapipe](https://github.com/google-ai-edge/mediapipe) | Cross-platform ML solutions for live and streaming media. | 🟣 OSS | 38.4k |
| [gallery](https://github.com/google-ai-edge/gallery) | Showcase of on-device machine learning and generative AI use cases. | 🟣 OSS | 25.9k |
| [ncnn](https://github.com/Tencent/ncnn) | High-performance neural network inference optimized for mobile. | 🟣 OSS | 24.3k |
| [web-llm](https://github.com/mlc-ai/web-llm) | High-performance In-browser LLM Inference Engine. | 🟣 OSS | 19.5k |
| [tfjs](https://github.com/tensorflow/tfjs) | WebGL-accelerated JavaScript library for training and deploying machine learning models. | 🟣 OSS | 19.2k |
| [MNN](https://github.com/alibaba/MNN) | Blazing-fast lightweight inference engine for on-device and edge AI. | 🟣 OSS | 16.9k |
| [transformers.js](https://github.com/huggingface/transformers.js) | State-of-the-art Machine Learning for the web. Run Transformers directly in your browser, with no need for a server! | 🟣 OSS | 16.5k |
| [ggml](https://github.com/ggml-org/ggml) | Tensor library for machine learning, used for local on-device model inference. | 🟣 OSS | 16.5k |
| [cactus](https://github.com/cactus-compute/cactus) | Quantization, kernels, and inference runtime for phones, wearables, and robots. | 🟣 OSS | 15.7k |
| [openvino](https://github.com/openvinotoolkit/openvino) | Optimize and deploy AI inference across Intel hardware. | 🟣 OSS | 14k |
| [MiniCPM](https://github.com/OpenBMB/MiniCPM) | Small yet powerful on-device language models for phones and PCs. | 🟣 OSS | 12.2k |
| [Edge0](https://github.com/Edge0-AI/Edge0) | Streaming mixture-of-experts inference with SSD expert offload on any device. | 🟣 OSS | 10.5k |
| [runanywhere-sdks](https://github.com/RunanywhereAI/runanywhere-sdks) | Production-ready SDKs for running AI models locally on device. | 🟣 OSS | 10.4k |
| [GenieX](https://github.com/qualcomm/GenieX) | Run frontier LLMs and VLMs locally across Qualcomm NPU, GPU, and CPU. | 🟣 OSS | 8.7k |
| [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) | Google inference framework for running LLMs on edge and mobile devices. | 🟣 OSS | 7.3k |
| [lemonade](https://github.com/lemonade-sdk/lemonade) | Discover and run local AI apps serving optimized LLMs on your GPU or NPU. | 🟣 OSS | 6.5k |
| [AidLearning-FrameWork](https://github.com/aidlearning/AidLearning-FrameWork) | AIoT platform enabling deep learning inference and Linux environments on Android. | 🟣 OSS | 5.8k |
| [coremltools](https://github.com/apple/coremltools) | Tools for Core ML model conversion, editing, and validation. | 🟣 OSS | 5.5k |
| [executorch](https://github.com/pytorch/executorch) | On-device AI across mobile and embedded for PyTorch models. | 🟣 OSS | 5.3k |
| [jetson-containers](https://github.com/dusty-nv/jetson-containers) | Machine learning containers for NVIDIA Jetson edge deployment. | 🟣 OSS | 4.9k |
| [Atomic-Chat](https://github.com/AtomicBot-ai/Atomic-Chat) | Local AI app and inference engine for running open-weight LLMs privately. | 🟣 OSS | 4.8k |
| [local-dream](https://github.com/xororz/local-dream) | Android app that runs Stable Diffusion locally with Snapdragon NPU, CPU or GPU acceleration. | 🟣 OSS | 4.5k |
| [OGAM](https://github.com/off-grid-ai/OGAM) | Offline mobile AI app for chat, vision, speech and image generation on-device. | 🟣 OSS | 4k |
| [LLamaSharp](https://github.com/SciSharp/LLamaSharp) | C# and .NET bindings for llama.cpp to run LLMs locally. | 🟣 OSS | 3.8k |
| [LiteRT](https://github.com/google-ai-edge/LiteRT) | Google's on-device runtime for ML and GenAI on edge platforms, successor to TensorFlow Lite. | 🟣 OSS | 3.8k |
| [tflite-micro](https://github.com/tensorflow/tflite-micro) | Runs ML models on microcontrollers, DSPs and other low-power embedded targets. | 🟣 OSS | 3.2k |
| [tract](https://github.com/sonos/tract) | Self-contained Rust inference engine for TensorFlow and ONNX models. | 🟣 OSS | 3.2k |
| [maid](https://github.com/Mobile-Artificial-Intelligence/maid) | Free open-source app for running llama.cpp models locally on mobile and desktop. | 🟣 OSS | 2.8k |
| [XNNPACK](https://github.com/google/XNNPACK) | Floating-point neural network inference operators optimized for mobile, server and web CPUs. | 🟣 OSS | 2.6k |
| [FastFlowLM](https://github.com/ROCm/FastFlowLM) | Run LLMs on AMD Ryzen AI NPUs, purpose-built and deeply optimized. | 🟣 OSS | 2.2k |
| [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) | Node.js bindings for llama.cpp to run AI models locally with JSON schema output. | 🟣 OSS | 2.2k |
| [picolm](https://github.com/RightNow-AI/picolm) 🗄️ | Run a 1-billion-parameter LLM on a $10 board with 256MB of RAM. | 🟣 OSS | 2.2k |
| [OnnxStream](https://github.com/vitoplantamura/OnnxStream) | Lightweight C++ ONNX inference library that runs Stable Diffusion XL and Mistral 7B in low memory. | 🟣 OSS | 2.1k |
| [LLMFarm](https://github.com/guinmoon/LLMFarm) | Run Llama and other large language models offline on iOS and MacOS using GGML. | 🟣 OSS | 2.1k |
| [webdnn](https://github.com/mil-tokyo/webdnn) | High-speed deep neural network execution framework for web browsers. | 🟣 OSS | 2k |
| [CoreML-Models](https://github.com/john-rocky/CoreML-Models) | Core ML model zoo for iOS and macOS with conversion scripts and sample apps. | 🟣 OSS | 1.9k |
| [react-native-executorch](https://github.com/software-mansion/react-native-executorch) | On-device AI inference library for React Native built on ExecuTorch. | 🟣 OSS | 1.8k |
| [mllm](https://github.com/UbiquitousLearning/mllm) | Runs multimodal LLMs quickly on mobile devices. | 🟣 OSS | 1.7k |
| [nativ](https://github.com/Neywa-Labs/nativ) | Nativ is an open-source local AI app for Mac that runs open models on Apple Silicon. | 🟣 OSS | 1.7k |
| [BerryNet](https://github.com/DT42/BerryNet) | Deep learning gateway for Raspberry Pi and edge devices. | 🟣 OSS | 1.6k |
| [Mobilellm](https://github.com/facebookresearch/MobileLLM) | Optimizes sub-billion parameter language models for on-device use. | 🟣 OSS | 1.5k |
| [wllama](https://github.com/ngxson/wllama) | WebAssembly bindings for llama.cpp enabling in-browser LLM inference. | 🟣 OSS | 1.5k |
| [callstackincubator/ai](https://github.com/callstackincubator/ai) | On-device LLM execution in React Native apps with Vercel AI SDK compatibility. | 🟣 OSS | 1.5k |
| [BrowserAI](https://github.com/sauravpanda/BrowserAI) | Run local LLMs and speech models directly in the browser via WebGPU. | 🟣 OSS | 1.5k |
| [airunner](https://github.com/Capsize-Games/airunner) | Offline inference engine for art generation, voice conversations and LLM chatbots. | 🟣 OSS | 1.3k |
| [react-native-fast-tflite](https://github.com/margelo/react-native-fast-tflite) | High-performance TensorFlow Lite library for React Native with GPU acceleration for on-device ML. | 🟣 OSS | 1.2k |
| [Languagemodels](https://github.com/jncraton/languagemodels) | Explore LLMs in 512MB of RAM. | 🟣 OSS | 1.2k |
| [laya](https://github.com/receptron/laya) | Run the Laya decision model from Node.js and TypeScript using ONNX Runtime. | 🟣 OSS | 1.1k |
| [Box](https://github.com/jegly/Box) | Offline Android AI suite for running local LLMs and vision models via LiteRT and llama.cpp. | 🟣 OSS | 1.1k |
| [llama.rn](https://github.com/mybigday/llama.rn) | React Native bindings for llama.cpp. | 🟣 OSS | 1.1k |

## Training & fine-tuning

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [tensorflow](https://github.com/tensorflow/tensorflow) | Google's open-source machine learning framework. | 🟣 OSS | 200.4k |
| [transformers](https://github.com/huggingface/transformers) | The model library; everything starts here. | 🟣 OSS | 170.5k |
| [pytorch](https://github.com/pytorch/pytorch) | Tensors and neural networks in Python with GPU acceleration. | 🟣 OSS | 106.5k |
| [unsloth](https://github.com/unslothai/unsloth) | Fine-tune and run LLMs locally, fast and memory-efficient. | 🟣 OSS | 85.6k |
| [LlamaFactory](https://github.com/hiyouga/LlamaFactory) | Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024). | 🟣 OSS | 76.7k |
| [DeepSpeed](https://github.com/deepspeedai/DeepSpeed) | DeepSpeed is a deep learning optimization library that makes distributed training and inference easy, efficient, and effective. | 🟣 OSS | 43.5k |
| [Colossal-AI](https://github.com/hpcaitech/ColossalAI) | Making large AI models cheaper, faster and more accessible. | 🟣 OSS | 41.4k |
| [pytorch-lightning](https://github.com/Lightning-AI/pytorch-lightning) | Pretrain, finetune ANY AI model of ANY size on 1 or 10,000+ GPUs with zero code changes. | 🟣 OSS | 31.6k |
| [open-r1](https://github.com/huggingface/open-r1) | Open reproduction of DeepSeek-R1 reasoning training. | 🟣 OSS | 26.5k |
| [peft](https://github.com/huggingface/peft) | LoRA and other parameter-efficient fine-tuning methods. | 🟣 OSS | 22.1k |
| [Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | Research framework for training large transformer models at scale. | 🟣 OSS | 18.9k |
| [RWKV-LM](https://github.com/BlinkDL/RWKV-LM) | RNN-based language model with transformer-style parallel training and linear-time inference. | 🟣 OSS | 14.8k |
| [litgpt](https://github.com/Lightning-AI/litgpt) | Hackable LLM training and finetuning codebase. | 🟣 OSS | 13.8k |
| [axolotl](https://github.com/axolotl-ai-cloud/axolotl) | Config-driven fine-tuning for many architectures. | 🟣 OSS | 12.8k |
| [ludwig](https://github.com/ludwig-ai/ludwig) | Low-code framework for building custom LLMs, neural networks and other AI models. | 🟣 OSS | 11.8k |
| [LMFlow](https://github.com/OptimalScale/LMFlow) | Extensible toolkit for finetuning and inference of large foundation models. | 🟣 OSS | 8.5k |
| [gpt-neox](https://github.com/EleutherAI/gpt-neox) | Model-parallel autoregressive transformer training library for GPUs, built on Megatron and DeepSpeed. | 🟣 OSS | 7.5k |
| [Chinese-LLaMA-Alpaca-2](https://github.com/ymcui/Chinese-LLaMA-Alpaca-2) | Chinese LLaMA-2 and Alpaca-2 language models with 64K long context training. | 🟣 OSS | 7.1k |
| [corenet](https://github.com/apple/corenet) | Apple's library for training deep neural networks. | 🟣 OSS | 7k |
| [OLMo](https://github.com/allenai/OLMo) | Modeling, training, evaluation, and inference codebase for the open OLMo language model. | 🟣 OSS | 6.8k |
| [Liger-Kernel](https://github.com/linkedin/Liger-Kernel) | Triton kernels for LLM training. | 🟣 OSS | 6.8k |
| [torchtitan](https://github.com/pytorch/torchtitan) | PyTorch-native platform for training generative AI models. | 🟣 OSS | 6.1k |
| [torchtune](https://github.com/meta-pytorch/torchtune) | PyTorch-native LLM finetuning library. | 🟣 OSS | 5.8k |
| [alignment-handbook](https://github.com/huggingface/alignment-handbook) | Robust recipes for training aligned language models. | 🟣 OSS | 5.7k |
| [h2o-llmstudio](https://github.com/h2oai/h2o-llmstudio) | No-code GUI for LLM finetuning. | 🟣 OSS | 5.2k |
| [llama3-Chinese-chat](https://github.com/CrazyBoyM/llama3-Chinese-chat) | Chinese-tuned version of the Llama 3 model. | 🟣 OSS | 4.1k |
| [Fengshenbang-LM](https://github.com/IDEA-CCNL/Fengshenbang-LM) | Open-source Chinese foundational large language models for AIGC and cognitive intelligence. | 🟣 OSS | 4.1k |
| [open-instruct](https://github.com/allenai/open-instruct) | Open toolkit for instruction-tuning language models. | 🟣 OSS | 4k |
| [FlagAI](https://github.com/FlagAI-Open/FlagAI) | Toolkit for training, fine-tuning and running large-scale AI models. | 🟣 OSS | 3.9k |
| [DualPipe](https://github.com/deepseek-ai/DualPipe) | Bidirectional pipeline parallelism algorithm for overlapping computation and communication during training. | 🟣 OSS | 3.1k |
| [dreamzero](https://github.com/dreamzero0/dreamzero) | Code for training, fine-tuning, and evaluating DreamZero models. | 🟣 OSS | 2.8k |
| [xTuring](https://github.com/stochasticai/xTuring) | Library for fine-tuning and personalizing open-source LLMs, from data prep to LoRA. | 🟣 OSS | 2.7k |
| [maxtext](https://github.com/AI-Hypercomputer/maxtext) | JAX library for training and fine-tuning large language models. | 🟣 OSS | 2.5k |
| [lion-pytorch](https://github.com/lucidrains/lion-pytorch) | PyTorch implementation of the Lion optimizer discovered by Google Brain. | 🟣 OSS | 2.2k |
| [Qwen-VL-Series-Finetune](https://github.com/2U1/Qwen-VL-Series-Finetune) | Open-source implementation for fine-tuning Qwen-VL series models. | 🟣 OSS | 2k |
| [Olmo-core](https://github.com/allenai/Olmo-core) | PyTorch building blocks and utilities for training and fine-tuning the OLMo language models. | 🟣 OSS | 1.9k |
| [flexflow-train](https://github.com/flexflow/flexflow-train) | Framework for automatically discovering parallelization strategies for distributed deep learning training. | 🟣 OSS | 1.9k |
| [Pai-Megatron-Patch](https://github.com/alibaba/Pai-Megatron-Patch) | Large scale training framework for LLMs and VLMs. | 🟣 OSS | 1.6k |
| [GongBU](https://github.com/Bolin97/GongBU) | Platform for domain-specific LLM fine-tuning. | 🟣 OSS | 1.2k |
| [Automodel](https://github.com/NVIDIA-NeMo/Automodel) | A distributed training library that simplifies fine-tuning large language and vision models on PyTorch. | 🟣 OSS | 1.2k |
| [DistillKit](https://github.com/arcee-ai/DistillKit) | An open source toolkit for LLM distillation. | 🟣 OSS | 1.1k |
| [veScale](https://github.com/volcengine/veScale) | Byted PyTorch Distributed for Hyperscale Training of LLMs and RLs. | 🟣 OSS | 1.1k |

## AI gateways

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [new-api](https://github.com/QuantumNous/new-api) | A unified AI model hub for aggregation & distribution. It supports cross-converting various LLMs. | 🟣 OSS | 54.3k |
| [kong](https://github.com/Kong/kong) | Cloud-native API gateway with AI proxy, routing and rate limiting for LLM traffic. | 🟣 OSS | 44.6k |
| [one-api](https://github.com/songquanpeng/one-api) | LLM API management & distribution system supporting OpenAI, Azure, Anthropic Claude, Google Gemini and more, through a single unified gateway. | 🟣 OSS | 37.6k |
| [experiential](https://github.com/experientiallabs/experiential) | Open-source, zero-markup BYOK gateway, self-hosted with 1000+ marketplace models; learns from traffic to cut costs and recommend better models. | 🟣 OSS | 26.5k |
| [apisix](https://github.com/apache/apisix) | Cloud-native API gateway with AI plugins for LLM proxying, load balancing and rate limits. | 🟣 OSS | 17.5k |
| [casdoor](https://github.com/casdoor/casdoor) 🔌 | An open-source Agent-first Identity and Access Management (IAM) /LLM MCP & agent gateway and auth server with web UI supporting OpenClaw, MC. | 🟣 OSS | 15.2k |
| [tyk](https://github.com/TykTechnologies/tyk) 🔌 | Open Source API and AI Gateway supporting REST, GraphQL, TCP, gRPC and MCP (Model Context Protocol). | 🟣 OSS | 10.9k |
| [Bifrost](https://github.com/maximhq/bifrost) | Enterprise AI gateway with adaptive load balancing. | 🟣 OSS | 10.7k |
| [higress](https://github.com/higress-group/higress) | AI-native API gateway with LLM routing, caching, and guardrails. | 🟣 OSS | 10k |
| [coai](https://github.com/coaidev/coai) | Multi-tenant AI gateway and chat platform with admin, billing and model channel management. | 🟣 OSS | 9.3k |
| [Manifest](https://github.com/mnfst/llm-gateway) | Connect Your Agents And Harnesses With Any Provider. | 🟣 OSS | 7.7k |
| [gpt-load](https://github.com/tbphp/gpt-load) | Self-hosted AI gateway with multi-key scheduling, failover, and usage logs. | 🟣 OSS | 7.3k |
| [plano](https://github.com/katanemo/plano) | AI-native proxy and data plane with smart LLM routing and observability for agentic apps. | 🟣 OSS | 7.2k |
| [kgateway](https://github.com/kgateway-dev/kgateway) | Cloud-native API gateway and AI gateway built on Envoy. | 🟣 OSS | 5.8k |
| [axonhub](https://github.com/looplj/axonhub) | Open-source AI gateway for calling 100+ LLMs with failover, load balancing and tracing. | 🟣 OSS | 5.6k |
| [OrcaRouter-Lite](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite) | Self-hosted OpenAI-compatible LLM router with BYOK and a managed safety net. | 🟣 OSS | 4.5k |
| [optillm](https://github.com/algorithmicsuperintelligence/optillm) | Optimizing inference proxy for LLMs. | 🟣 OSS | 4.4k |
| [CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus) | A self-hosted management panel and AI gateway observability dashboard for API usage and costs. | 🟣 OSS | 4.2k |
| [Switchyard](https://github.com/NVIDIA-NeMo/Switchyard) | Routes LLM traffic across models and providers with native OpenAI and Anthropic API compatibility. | 🟣 OSS | 3.9k |
| [openai-gemini](https://github.com/PublicAffairs/openai-gemini) | Gemini to OpenAI API proxy for serverless environments. | 🟣 OSS | 3.7k |
| [one-hub](https://github.com/MartialBE/one-hub) | OpenAI API management and distribution fork. | 🟣 OSS | 2.9k |
| [octopus](https://github.com/bestruirui/octopus) | Self-hosted LLM API aggregation gateway that unifies many providers behind one endpoint. | 🟣 OSS | 2.8k |
| [agent-router](https://github.com/theagentrouter/agent-router) | Envoy-powered control plane for AI and agent traffic, formerly Envoy AI Gateway. | 🟣 OSS | 2.6k |
| [APIPark](https://github.com/APIParkLab/APIPark) | High-performance AI and API gateway for LLM API management and distribution. | 🟣 OSS | 1.8k |
| [llmgateway](https://github.com/theopenco/llmgateway) | Route, manage, and analyze LLM requests across providers through one unified API. | 🟣 OSS | 1.8k |
| [GoModel](https://github.com/ENTERPILOT/GoModel) | Go AI gateway exposing a unified OpenAI-compatible API over many model providers. | 🟣 OSS | 1.5k |
| [TokenHub](https://github.com/astaxie/TokenHub) | Private enterprise gateway that unifies AI model access, quotas and governance. | 🟣 OSS | 1.5k |
| [gemini-business2api](https://github.com/yukkcat/gemini-business2api) | OpenAI-compatible gateway for Gemini Business. | 🟣 OSS | 1.3k |
| [uni-api](https://github.com/yym68686/uni-api) | Unified API for managing multiple LLM backend services with load balancing. | 🟣 OSS | 1.3k |
| [VoAPI](https://github.com/VoAPI/VoAPI) | A high-performance AI large-model API aggregation and distribution system. | 🟣 OSS | 1.1k |
| [AI-Gateway](https://github.com/Azure-Samples/AI-Gateway) 🔌 | Labs for exploring AI models, MCP servers, and agents via Azure API Management gateway. | 🟣 OSS | 1k |

## KV cache, kernels & speculative decoding

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [flash-attention](https://github.com/Dao-AILab/flash-attention) | Memory-efficient exact attention kernels for training and running transformers. | 🟣 OSS | 25.5k |
| [triton](https://github.com/triton-lang/triton) | Language and compiler for writing custom GPU kernels for machine learning. | 🟣 OSS | 20.8k |
| [FlashMLA](https://github.com/deepseek-ai/FlashMLA) | DeepSeek's efficient multi-head latent attention kernels. | 🟣 OSS | 13.4k |
| [LMCache](https://github.com/LMCache/LMCache) | KV cache layer that accelerates LLM serving across inference engines. | 🟣 OSS | 12.7k |
| [xformers](https://github.com/facebookresearch/xformers) | Hackable, optimized and composable building blocks for Transformer models. | 🟣 OSS | 10.6k |
| [DeepGEMM](https://github.com/deepseek-ai/DeepGEMM) | BLAS kernel library for GPUs. | 🟣 OSS | 9.3k |
| [tilelang](https://github.com/tile-ai/tilelang) | Language for writing high-performance GPU and accelerator kernels. | 🟣 OSS | 9.2k |
| [DeepSpec](https://github.com/deepseek-ai/DeepSpec) | Full-stack codebase for training and evaluating speculative decoding algorithms. | 🟣 OSS | 7.4k |
| [flashinfer](https://github.com/flashinfer-ai/flashinfer) | Kernel library with high-performance attention kernels for LLM serving. | 🟣 OSS | 7.2k |
| [dflash](https://github.com/z-lab/dflash) | Block diffusion method for flash speculative decoding. | 🟣 OSS | 6.3k |
| [AITemplate](https://github.com/facebookincubator/AITemplate) | Python framework that renders neural networks into fast CUDA and HIP C++ code for GPU inference. | 🟣 OSS | 4.7k |
| [SageAttention](https://github.com/thu-ml/SageAttention) | Quantized attention kernels 2-5x faster than FlashAttention without accuracy loss. | 🟣 OSS | 4.1k |
| [RedKnot](https://github.com/rednote-machine-learning/RedKnot) | Efficient long-context LLM serving with head-aware KV cache reuse. | 🟣 OSS | 2.8k |
| [mirage-project/mirage](https://github.com/mirage-project/mirage) | Compiler that turns LLM inference into a single persistent megakernel. | 🟣 OSS | 2.7k |
| [SafeAILab/EAGLE](https://github.com/SafeAILab/EAGLE) | Speculative decoding implementation (EAGLE-1/2/3) for faster LLM inference. | 🟣 OSS | 2.6k |
| [kvcached](https://github.com/ovg-project/kvcached) | Virtualized elastic KV cache for dynamic GPU sharing across LLM servers. | 🟣 OSS | 2k |
| [turboquant](https://github.com/0xSero/turboquant) | Near-optimal KV cache quantization for LLM inference with vLLM integration. | 🟣 OSS | 1.8k |
| [autokernel](https://github.com/RightNow-AI/autokernel) 🗄️ | Agent loop that turns a PyTorch model into optimized Triton GPU kernels automatically. | 🟣 OSS | 1.7k |
| [KVCache-Factory](https://github.com/Zefan-Cai/KVCache-Factory) | Unified implementations of KV cache compression methods for autoregressive models. | 🟣 OSS | 1.4k |
| [SpecForge](https://github.com/sgl-project/SpecForge) | Train speculative decoding models and port them to SGLang serving. | 🟣 OSS | 1.3k |
| [kvpress](https://github.com/NVIDIA/kvpress) | LLM KV cache compression made easy. | 🟣 OSS | 1.3k |
| [SpargeAttn](https://github.com/thu-ml/SpargeAttn) | A training-free sparse attention that accelerates any model inference. | 🟣 OSS | 1.3k |
| [R-KV](https://github.com/Zefan-Cai/R-KV) | Redundancy-aware KV cache compression for reasoning models. | 🟣 OSS | 1.2k |
| [EAGLE-4](https://github.com/eagle-hq/EAGLE-4) | Official inference code for EAGLE-4 speculative decoding to accelerate LLM token generation. | 🟣 OSS | 1.2k |
| [hpc-ops](https://github.com/Tencent/hpc-ops) | High Performance LLM Inference Operator Library. | 🟣 OSS | 1.2k |
| [FlagGems](https://github.com/flagos-ai/FlagGems) | Triton-based operator library providing optimized kernels for large language model inference. | 🟣 OSS | 1.2k |
| [Fast-dLLM](https://github.com/NVlabs/Fast-dLLM) | Training-free acceleration for diffusion LLMs using KV cache and parallel decoding. | 🟣 OSS | 1.1k |
| [rotorquant](https://github.com/scrya-com/rotorquant) | KV cache compression via block-diagonal rotation with llama.cpp integration. | 🟣 OSS | 1.1k |
| [turboquant-pytorch](https://github.com/tonbistudio/turboquant-pytorch) | PyTorch implementation of TurboQuant for LLM KV cache compression. | 🟣 OSS | 1k |

## Apple Silicon & MLX

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [mlx](https://github.com/ml-explore/mlx) | Array framework for machine learning on Apple silicon. | 🟣 OSS | 29.7k |
| [omlx](https://github.com/jundot/omlx) | LLM inference server for Apple Silicon with continuous batching and SSD caching. | 🟣 OSS | 26.5k |
| [mlx-examples](https://github.com/ml-explore/mlx-examples) | Examples demonstrating the MLX framework. | 🟣 OSS | 9.1k |
| [mlx-lm](https://github.com/ml-explore/mlx-lm) | Run large language models on Apple silicon using MLX. | 🟣 OSS | 8.1k |
| [turbo-fieldfare](https://github.com/drumih/turbo-fieldfare) | Runs Gemma 4 26B-A4B in about 2 GB of RAM on M-series MacBooks. | 🟣 OSS | 7.5k |
| [ANE](https://github.com/maderix/ANE) | Training neural networks on Apple Neural Engine via reverse-engineered APIs. | 🟣 OSS | 7.3k |
| [laya-mlx](https://github.com/mizorewww/laya-mlx) | Native MLX runtime for Laya typed decision models. | 🟣 OSS | 7.2k |
| [apfel](https://github.com/Arthur-Ficial/apfel) | Free on-device AI for Mac: CLI, OpenAI-compatible server, and chat. | 🟣 OSS | 6.7k |
| [mlx-vlm](https://github.com/Neywa-Labs/mlx-vlm) | Inference and fine-tuning of vision-language models on Mac with MLX. | 🟣 OSS | 6.1k |
| [splash](https://github.com/incoai/splash) | Local inference engine for Apple silicon built around the specific model. | 🟣 OSS | 5.2k |
| [Rapid-MLX](https://github.com/raullenchai/Rapid-MLX) | Fast local AI engine for Apple Silicon with tool calling and prompt caching. | 🟣 OSS | 4.3k |
| [h3.c](https://github.com/antirez/h3.c) | An inference engine designed for Mac computers. | 🟣 OSS | 3.2k |
| [MTPLX](https://github.com/youssofal/MTPLX) | Fast local inference of Qwen models on Apple Silicon Macs using multi-token prediction. | 🟣 OSS | 3.1k |
| [mlx-serve](https://github.com/ddalcu/mlx-serve) | Native Apple Silicon LLM inference server, OpenAI and Anthropic API compatible. | 🟣 OSS | 3k |
| [vllm-metal](https://github.com/vllm-project/vllm-metal) | Community hardware plugin that enables vLLM on Apple Silicon. | 🟣 OSS | 2.1k |
| [vllm-mlx](https://github.com/waybarrios/vllm-mlx) | OpenAI-compatible LLM inference server for Apple Silicon built on MLX. | 🟣 OSS | 1.7k |
| [laya-coreml](https://github.com/mizorewww/laya-coreml) | Runs local typed decision models on Apple Core ML and Neural Engine. | 🟣 OSS | 1.7k |
| [mlx-tune](https://github.com/ARahim3/mlx-tune) | Fine-tune LLMs on Apple Silicon with MLX: SFT, DPO, GRPO, vision, TTS, STT and more. | 🟣 OSS | 1.5k |
| [backburner](https://github.com/StayLameBro/backburner) | Run 27B models on Mac with iPhone assistance over USB-C. | 🟣 OSS | 1.2k |
| [SiliconScope](https://github.com/kennss/SiliconScope) | Sudoless Apple Silicon system monitor tracking ANE, media engine and memory bandwidth in a SwiftUI GUI. | 🟣 OSS | 1.1k |

## Hardware fit & benchmarks

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [llmfit](https://github.com/AlexsJones/llmfit) | One command to find which models fit your hardware. | 🟣 OSS | 42.1k |
| [DeepInfer](https://github.com/deepseek-ai/DeepInfer) | DeepSeek's inference engine. | 🟣 OSS | 28.3k |
| [gpu-unlock](https://github.com/Zagitta/gpu-unlock) | Driver patch to unlock full tensor throughput on consumer GPUs for AI workloads. | 🟣 OSS | 25.1k |
| [kimi-k3-in-c](https://github.com/FareedKhan-dev/kimi-k3-in-c) | The 2.78-trillion-parameter Kimi K3 running inference on a single CPU in 8.24 GB of RAM, in portable C99. | 🟣 OSS | 13.8k |
| [Soup](https://github.com/MakazhanAlpamys/Soup) | Fine-tune LLMs from one YAML. Layer streaming trains an 8B model on a 4 GB laptop GPU. | 🟣 OSS | 11.4k |
| [whichllm](https://github.com/Andyyyy64/whichllm) | Benchmark local LLMs on your own hardware to find the one that actually runs. | 🟣 OSS | 7k |
| [mesh-llm](https://github.com/Mesh-LLM/mesh-llm) | Distributed AI/LLM for the people: share compute privately or publicly to power your agents and chat. | 🟣 OSS | 4.4k |
| [uzu](https://github.com/trymirai/uzu) | LLM inference engine for Apple Silicon. | 🟣 OSS | 3.7k |
| [tokenspeed](https://github.com/lightseekorg/tokenspeed) | Speed-of-light LLM inference engine. | 🟣 OSS | 3.2k |
| [llm-checker](https://github.com/signerless/llm-checker) | Scan your hardware and get exact runnable-model recommendations. | 🟣 OSS | 3.1k |
| [TensorFold](https://github.com/ashhart/TensorFold) | LLM Inference Engine for Metal, CUDA and Vulkan. | 🟣 OSS | 2.9k |
| [coralnpu](https://github.com/google-coral/coralnpu) | A machine learning accelerator core designed for energy-efficient AI at the edge. | 🟣 OSS | 2.8k |
| [club-3090](https://github.com/noonghunna/club-3090) | Community recipes for serving LLMs on RTX 3090, 4090, and 5090 GPUs. | 🟣 OSS | 2.6k |
| [coreai-models](https://github.com/apple/coreai-models) | Model export recipes, Python primitives and Swift runtime utilities for on-device AI. | 🟣 OSS | 2.5k |
| [hls4ml](https://github.com/fastmachinelearning/hls4ml) | Machine learning on FPGAs using HLS. | 🟣 OSS | 2.3k |
| [InferenceX](https://github.com/SemiAnalysisAI/InferenceX) | Open-source inference benchmarking platform comparing LLM serving across hardware. | 🟣 OSS | 2.2k |
| [Llama-macOS](https://github.com/ggml-org/Llama-macOS) | Local LLM app for macOS from the ggml team. | 🟣 OSS | 2k |
| [guidellm](https://github.com/vllm-project/guidellm) | Benchmark and optimize LLM deployments for real-world inference needs. | 🟣 OSS | 1.9k |
| [halogen-flash-server](https://github.com/peonist-ai/halogen-flash-server) | The fastest way to run Qwen3.8-Flash-Next on Strix Halo (gfx1151): AMD ROCm LLM inference engine. | 🟣 OSS | 1.7k |

## Quantization & compression

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) | K-bit quantization for PyTorch to run large models on limited VRAM. | 🟣 OSS | 8.6k |
| [Model-Optimizer](https://github.com/NVIDIA/Model-Optimizer) | Unified library of quantization, pruning, and distillation for model deployment. | 🟣 OSS | 5.9k |
| [llm-compressor](https://github.com/vllm-project/llm-compressor) | Production-grade LLM compression toolkit built for vLLM inference. | 🟣 OSS | 4.1k |
| [nunchaku](https://github.com/nunchux-ai/nunchaku) | 4-bit quantization for diffusion models that absorbs outliers with low-rank components. | 🟣 OSS | 4k |
| [Torch-Pruning](https://github.com/VainF/Torch-Pruning) | Structural pruning library for deep learning models including LLMs and vision models. | 🟣 OSS | 3.4k |
| [ao](https://github.com/pytorch/ao) | PyTorch-native quantization and sparsity for training and inference. | 🟣 OSS | 3.1k |
| [adapters](https://github.com/adapter-hub/adapters) | A Unified Library for Parameter-Efficient and Modular Transfer Learning. | 🟣 OSS | 2.8k |
| [aimet](https://github.com/qualcomm/aimet) | Library for quantization and compression of neural networks. | 🟣 OSS | 2.8k |
| [Neural-Compressor](https://github.com/intel/neural-compressor) | Low-bit quantization and sparsity toolkit for PyTorch, TensorFlow, and ONNX. | 🟣 OSS | 2.7k |
| [AngelSlim](https://github.com/Tencent/AngelSlim) | Model compression toolkit engineered for usability and efficiency. | 🟣 OSS | 1.9k |
| [auto-round](https://github.com/intel/auto-round) | Post-training quantization toolkit for high-accuracy low-bit LLM inference. | 🟣 OSS | 1.7k |
| [PaddleSlim](https://github.com/PaddlePaddle/PaddleSlim) | Open-source library for deep model compression and architecture search. | 🟣 OSS | 1.6k |
| [model-optimization](https://github.com/tensorflow/model-optimization) | TensorFlow and Keras toolkit for model quantization and pruning. | 🟣 OSS | 1.6k |
| [AQLM](https://github.com/Vahe1994/AQLM) | Extreme LLM compression via additive quantization with official PyTorch code. | 🟣 OSS | 1.3k |
| [GPTQModel](https://github.com/ModelCloud/GPTQModel) | LLM quantization toolkit with hardware acceleration for NVIDIA, AMD, and Intel. | 🟣 OSS | 1.3k |
| [nncf](https://github.com/openvinotoolkit/nncf) | A neural network compression framework that applies quantization and pruning to optimize model inference. | 🟣 OSS | 1.2k |

## Coding-agent & API translation proxies

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [magpie](https://github.com/yetone/magpie) | Menu-bar app to run Codex, Claude Code and other agents on any model. | 🟣 OSS | 53.1k |
| [9router](https://github.com/decolua/9router) | Free AI coding router: one endpoint for 40+ providers with auto-fallback for coding agents. | 🟣 OSS | 33.7k |
| [opencodex](https://github.com/lidge-jun/opencodex) | Universal provider proxy that lets OpenAI Codex and Claude Code use any LLM backend. | 🟣 OSS | 19.2k |
| [harnessrouter](https://github.com/HarnessRouter/harnessrouter) | Self-hosted unified interface running coding harnesses through one API with failover. | 🟣 OSS | 4.8k |
| [codex-router](https://github.com/duolahypercho/codex-router) | External-model router for Codex with Kimi and DeepSeek support plus safe migration. | 🟣 OSS | 4k |
| [ccx](https://github.com/BenedictKing/ccx) | An API proxy that translates between Claude, Codex and Gemini model endpoints. | 🟣 OSS | 4k |
| [claude-code-proxy](https://github.com/1rgs/claude-code-proxy) | Proxy that lets Claude Code run on OpenAI-compatible models. | 🟣 OSS | 3.8k |
| [DeepClaude](https://github.com/ErlichLiu/DeepClaude) | High-performance AI proxy combining DeepSeek R1 and Claude models. | 🟣 OSS | 2.9k |
| [litellm-agent-control-plane](https://github.com/LiteLLM-Labs/litellm-agent-control-plane) | Single control plane to call coding agents and agent APIs through one interface. | 🟣 OSS | 1.4k |
| [CliRelay](https://github.com/kittors/CliRelay) | Self-hosted AI gateway giving coding CLIs one OpenAI/Claude/Gemini/Codex endpoint. | 🟣 OSS | 1.1k |
| [ccflare](https://github.com/snipeship/ccflare) | Proxy for Claude and Codex APIs providing unified access and translation for coding agents. | 🟣 OSS | 1.1k |
| [ThinkWatch-Lite](https://github.com/ThinkWatchProject/ThinkWatch-Lite) | Local gateway for Claude Code and Codex to switch upstreams and track cost. | 🟣 OSS | 915 |

## Smart model routers

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [semantic-router](https://github.com/vllm-project/semantic-router) | Programmable mixture-of-models router for heterogeneous LLM inference on vLLM. | 🟣 OSS | 7k |
| [dsh-routing-suite](https://github.com/yjh051108/dsh-routing-suite) | Runtime injector and task-aware reasoning mode router preset for LLM workflows. | 🟣 OSS | 6.7k |
| [ClawRouter](https://github.com/BlockRunAI/ClawRouter) | The agent-native LLM router for autonomous agents. Every frontier model behind one wallet, \<1ms. | 🟣 OSS | 6.7k |
| [router](https://github.com/weave-os/router) | Model router for agentic systems routing each prompt to the right model in under 50ms. | 🟣 OSS | 6.5k |
| [LLMRouter](https://github.com/ulab-uiuc/LLMRouter) | Open-source library for routing LLM requests across models and providers. | 🟣 OSS | 3.1k |
| [Personal-AI-Router](https://github.com/NVIDIA/Personal-AI-Router) | Router that distributes inference across connected devices in the home. | 🟣 OSS | 1.9k |

## Router research & benchmarks

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute) | Never stop coding. Free MIT AI gateway: one endpoint, 375 providers (150+ free), 1,400+ models. Works with Claude Code, Codex, Cursor,. | 🟣 OSS | 97.3k |
| [monid](https://github.com/monid-ai/monid) | OpenRouter for agent tools: one API across tool providers. | 🟣 OSS | 5.6k |
| [agent2api](https://github.com/aimod-cc/agent2api) | Agent-to-API bridge for exposing agents behind a standard API. | 🟣 OSS | 4.2k |
| [deepseek-recipe](https://github.com/deepseek-ai/deepseek-recipe) | Rust libraries and Python bindings that convert API request formats into conversation format for serving DeepSeek models. | 🟣 OSS | 3.1k |

## Free LLM API directories

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [free-coding-models](https://github.com/vava-nessa/free-coding-models) | Find, benchmark and install 170+ free coding models from the CLI. | 🟣 OSS | 3k |
| [no-cost-ai](https://github.com/zebbern/no-cost-ai) | 80+ free AI services for chat, image, video and voice. | 🟣 OSS | 2.5k |
| [Free-LLM](https://github.com/nejib1/Free-LLM) | Directory of free LLM APIs, synced daily. | 🟣 OSS | 1.5k |

## Free-tier routers & gateways

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [freellmapi](https://github.com/tashfeenahmed/freellmapi) | Stack 34 free-tier providers behind one /v1 endpoint. | 🟣 OSS | 70k |
| [pollinations](https://github.com/pollinations/pollinations) | Free generative AI API for text and images. | 🟣 OSS | 5.4k |
| [AgnesAI-Models](https://github.com/AgnesAI-Labs/AgnesAI-Models) | Agnes AI gateway and model catalog with OpenAI-compatible text, image and video APIs. | 🟣 OSS | 5.3k |

## More tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [DeepSeek V3/R1](https://github.com/deepseek-ai/DeepSeek-V3) | 68x cheaper. Strong reasoning. V4 Lite in preview. | 🟣 OSS | 105.1k |
| [GPT4All](https://github.com/nomic-ai/gpt4all) | OSS local chat. Consumer hardware. | 🟣 OSS | 77.3k |
| [Gemma 4](https://github.com/google-deepmind/gemma) | NEW (Apr 2026) Consumer/IoT optimized. E2B, E4B variants. | 🟣 OSS | 6k |
| [Avelina](https://avelina.ai) | Self-hosted personal AI assistant on your own VPS that lives in Telegram, with persistent long-term memory, voice, and Claude-powered reasoning. | — | — |
| [Baichuan 3](https://huggingface.co/baichuan-inc) | Chinese-optimized open model family with strong domain performance for multilingual agent deployments. | — | — |
| [Cerebras Inference](https://inference.cerebras.ai) | Fastest LLM inference. Llama 3.3 70B at 1000+ tok/s. Free tier. | — | — |
| [Command R+](https://cohere.com/command) | Cohere's 104B parameter model optimized specifically for RAG and enterprise tool use in agent workflows. | — | — |
| [Falcon 3](https://huggingface.co/tiiuae) | Efficient open model from TII UAE with strong multilingual support across 10B to 180B parameter variants. | — | — |
| [Fireworks AI](https://fireworks.ai) | Serverless LLM inference. Fine-tuning. RAG. Free credits. | — | — |
| [Groq Cloud](https://console.groq.com) | Ultra-fast LPU inference. Mixtral, Llama, Gemma. Free API tier. | — | — |
| [LM Studio](https://lmstudio.ai) | Desktop app for local LLMs. Beautiful UI. All platforms. | — | — |
| [Mistral Large](https://mistral.ai) | Function calling, JSON mode. European. | — | — |
| [Mistral Large 2](https://mistral.ai/research) | European open model at 123B parameters with strong function calling for agent workflows. | — | — |
| [Phi-4](https://huggingface.co/microsoft/phi-4) | Microsoft's compact 14B parameter model delivering strong reasoning for on-device and edge agent deployments. | — | — |
| [Together AI](https://www.together.ai) | 200+ open models. Fast inference API. Free tier. | — | — |
