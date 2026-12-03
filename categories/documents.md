# Document Parsing & File Operations

[← Back to the catalog](../README.md#document-parsing--file-operations) · [Search on the website](https://your_github_username.github.io/awesome-ai-agent-tools/#cat=documents)

*🔧 Tools Your Agent Can Call* · 138 tools

Read PDFs, Office files and images; write outputs back to disk.

## ★ Start here

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Docling](https://github.com/docling-project/docling) | Convert PDFs, Office files and images into structured documents for gen-AI. | 🟣 OSS | 70.6k |
| [MarkItDown](https://github.com/microsoft/markitdown) 🔌 🎖️ | Convert files and Office documents to Markdown. | 🟣 OSS | 195.6k |
| [Unstructured](https://github.com/Unstructured-IO/unstructured) | ETL for unstructured documents into LLM-ready chunks. | 🟣 OSS + Cloud | 15.7k |
| [LlamaParse](https://www.llamaindex.ai/llamaparse) | GenAI-native document parser for complex PDFs and tables. | 🟡 Free tier | — |
| [MinerU](https://github.com/opendatalab/MinerU) | High-quality PDF to Markdown/JSON conversion. | 🟣 OSS | 83.7k |
| [Marker](https://github.com/datalab-to/marker) | Convert PDFs to markdown and JSON quickly and accurately. | 🟣 OSS | 40.9k |
| [Filesystem MCP server](https://github.com/modelcontextprotocol/servers) 🔌 | Reference MCP server for scoped file read/write. | 🟣 OSS | 92k |
| [Reducto](https://reducto.ai) | Document parsing, extraction and splitting API for complex enterprise files. | 🔵 Paid | — |

**Jump to:** [OCR](#ocr) (43) · [Document parsing & conversion](#document-parsing--conversion) (38) · [Structured extraction](#structured-extraction) (14) · [PDF libraries](#pdf-libraries) (13) · [Chunking & data pipelines](#chunking--data-pipelines) (8) · [Media ingestion](#media-ingestion) (5) · [Framework built-in tools](#framework-built-in-tools) (4) · [MCP server](#mcp-server) (3) · [More tools](#more-tools) (2)

## OCR

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | Multilingual OCR toolkit. | 🟣 OSS | 92.8k |
| [tesseract](https://github.com/tesseract-ocr/tesseract) | Tesseract Open Source OCR Engine (main repository). | 🟣 OSS | 77.5k |
| [tesseract.js](https://github.com/naptha/tesseract.js) | Pure Javascript OCR for more than 100 Languages. | 🟣 OSS | 38.8k |
| [OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF) | OCRmyPDF adds an OCR text layer to scanned PDF files, allowing them to be searched. | 🟣 OSS | 35.3k |
| [Unlimited-OCR](https://github.com/baidu/Unlimited-OCR) | Baidu OCR model for one-shot parsing of long documents. | 🟣 OSS | 31.3k |
| [EasyOCR](https://github.com/JaidedAI/EasyOCR) | Ready-to-use OCR with 80+ supported languages and writing scripts. | 🟣 OSS | 30.1k |
| [DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) | Contexts Optical Compression. | 🟣 OSS | 24.2k |
| [Surya](https://github.com/datalab-to/surya) | High-accuracy open OCR model with layout, reading order, and table recognition in 90+ languages. | 🟣 OSS | 21.6k |
| [chandra](https://github.com/datalab-to/chandra) | OCR model for complex tables, forms and handwriting with full layout. | 🟣 OSS | 12.7k |
| [chineseocrlite](https://github.com/DayBreak-u/chineseocr_lite) | Lightweight Chinese OCR with vertical text support and ncnn, MNN and TNN inference. | 🟣 OSS | 12.4k |
| [video-subtitle-extractor](https://github.com/YaoFANGUK/video-subtitle-extractor) | Extracts hard-coded subtitles from videos to SRT files using deep learning OCR. | 🟣 OSS | 9.7k |
| [dots.ocr](https://github.com/studio-dots-ai/dots.ocr) | Multilingual document layout parsing inside a single vision-language model. | 🟣 OSS | 9.2k |
| [Dolphin](https://github.com/bytedance/Dolphin) | Document image parsing model using heterogeneous anchor prompting. | 🟣 OSS | 9.1k |
| [RapidOCR](https://github.com/RapidAI/RapidOCR) | Multi-language OCR toolkits based on ONNX Runtime, OpenVINO, and PyTorch. | 🟣 OSS | 8.5k |
| [GLM-OCR](https://github.com/zai-org/GLM-OCR) | Accurate and fast multimodal OCR model for document understanding. | 🟣 OSS | 7.6k |
| [doctr](https://github.com/mindee/doctr) | Deep-learning OCR library for document text recognition. | 🟣 OSS | 6.4k |
| [pytesseract](https://github.com/madmaze/pytesseract) | A Python wrapper for Google Tesseract. | 🟣 OSS | 6.4k |
| [Text-Grab](https://github.com/TheJoeFin/Text-Grab) | Windows OCR tool for quickly grabbing text, with an optional background process. | 🟣 OSS | 5.1k |
| [DeepSeek-OCR-2](https://github.com/deepseek-ai/DeepSeek-OCR-2) | Vision-based optical character recognition model with visual causal flow. | 🟣 OSS | 3.6k |
| [gosseract](https://github.com/otiai10/gosseract) | Go package for OCR using Tesseract C++ library. | 🟣 OSS | 3.1k |
| [tesseract-ocr-for-php](https://github.com/thiagoalessio/tesseract-ocr-for-php) | PHP wrapper for the Tesseract OCR engine. | 🟣 OSS | 3k |
| [llmaidedocr](https://github.com/Dicklesworthstone/llm_aided_ocr) | Uses LLMs to correct Tesseract OCR errors and format scanned PDFs as markdown. | 🟣 OSS | 3k |
| [manga-ocr](https://github.com/kha-white/manga-ocr) | Optical character recognition for Japanese manga text using deep learning and transformers. | 🟣 OSS | 2.8k |
| [normcap](https://github.com/dynobo/normcap) | OCR powered screen-capture tool to capture information instead of images. | 🟣 OSS | 2.8k |
| [OCRFlux](https://github.com/chatdoc-com/OCRFlux) | Multimodal toolkit for advanced PDF-to-Markdown conversion and table parsing. | 🟣 OSS | 2.5k |
| [llama-ocr](https://github.com/Nutlope/llama-ocr) | OCR library that converts documents to Markdown using Llama 3.2 vision. | 🟣 OSS | 2.4k |
| [SimpleHTR](https://github.com/githubharald/SimpleHTR) | Handwritten text recognition system implemented with TensorFlow. | 🟣 OSS | 2.2k |
| [deepseek-ocr.rs](https://github.com/TimmyOVO/deepseek-ocr.rs) | A high-performance Rust multi-backend OCR and vision-language model engine. | 🟣 OSS | 2.2k |
| [tesserocr](https://github.com/sirfz/tesserocr) | A Python wrapper for the tesseract-ocr API. | 🟣 OSS | 2.2k |
| [iOS-OCR-Server](https://github.com/riddleling/iOS-OCR-Server) | IOS app that serves OCR over HTTP using Apple's Vision framework. | 🟣 OSS | 2.1k |
| [HunyuanOCR](https://github.com/Tencent-Hunyuan/HunyuanOCR) | Lightweight OCR vision-language model from Tencent Hunyuan. | 🟣 OSS | 2.1k |
| [gImageReader](https://github.com/manisandro/gImageReader) | A Gtk/Qt front-end to tesseract-ocr. | 🟣 OSS | 2k |
| [PandaOCR.Pro](https://github.com/miaomiaosoft/PandaOCR.Pro) | Multi-engine OCR tool for text recognition, translation, and image processing. | 🟣 OSS | 1.9k |
| [ocrs](https://github.com/robertknight/ocrs) | Rust library and CLI tool for fast OCR from images. | 🟣 OSS | 1.9k |
| [indra](https://github.com/datalab-to/indra) | A 1M param OCR model that runs on CPU, 15x faster than Tesseract, close to 1B+ param models in accuracy. | 🟣 OSS | 1.9k |
| [AdvancedLiterateMachinery](https://github.com/AlibabaResearch/AdvancedLiterateMachinery) | Collection of OCR and document intelligence algorithms and ideas. | 🟣 OSS | 1.8k |
| [yomitoku](https://github.com/kotaro-kinoshita/yomitoku) | Japanese document image analysis package with OCR and layout analysis. | 🟣 OSS | 1.7k |
| [OpenOCR](https://github.com/Topdu/OpenOCR) | Open-source OCR and document parsing toolkit with training and evaluation benchmarks. | 🟣 OSS | 1.5k |
| [tr](https://github.com/myhub/tr) | Free offline OCR SDK for Chinese text detection and recognition. | 🟣 OSS | 1.4k |
| [calamari](https://github.com/Calamari-OCR/calamari) | Line based ATR Engine based on OCRopy. | 🟣 OSS | 1.2k |
| [TurboOCR](https://github.com/aiptimizer/TurboOCR) | High-speed OCR tool for document text extraction. | 🟣 OSS | 1.2k |
| [filewizard](https://github.com/LoredCast/filewizard) | Web UI for file conversion, OCR, transcription, and text-to-speech. | 🟣 OSS | 1.1k |
| [kraken](https://github.com/mittagessen/kraken) | OCR engine for all the languages. | 🟣 OSS | 1.1k |

## Document parsing & conversion

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | Self-hosted document management with OCR. | 🟣 OSS | 48.2k |
| [pandoc](https://github.com/jgm/pandoc) | Universal markup converter. | 🟣 OSS | 46.9k |
| [opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf) | PDF parser that outputs AI-ready structured data. | 🟣 OSS | 30.3k |
| [anydoc](https://github.com/firecrawl/anydoc) | Rust converter for Word, PowerPoint, Excel, EPUB, CSV and PDF to clean Markdown. | 🟣 OSS | 23.6k |
| [pdf-inspector](https://github.com/firecrawl/pdf-inspector) | Rust library for PDF classification and fast text extraction. | 🟣 OSS | 20k |
| [olmocr](https://github.com/allenai/olmocr) | Toolkit for linearizing PDFs for LLM datasets/training. | 🟣 OSS | 19.8k |
| [gotenberg](https://github.com/gotenberg/gotenberg) | Docker API for converting documents to PDF. | 🟣 OSS | 13.6k |
| [liteparse](https://github.com/run-llama/liteparse) | Fast open source document parser from LlamaIndex. | 🟣 OSS | 13.1k |
| [BabelDOC](https://github.com/funstory-ai/BabelDOC) | Document translator for files such as PDFs. | 🟣 OSS | 9.9k |
| [WeasyPrint](https://github.com/Kozea/WeasyPrint) | Convert HTML and CSS to PDF. | 🟣 OSS | 9.8k |
| [xberg](https://github.com/xberg-io/xberg) | Rust-core document intelligence extracting text, tables, and metadata. | 🟣 OSS | 9.6k |
| [omniparse](https://github.com/adithya-s-k/omniparse) | Ingest, parse, and optimize any data format for GenAI frameworks. | 🟣 OSS | 7.9k |
| [megaparse](https://github.com/The-Vibe-Company/megaparse) | File parser that converts PDFs, Docx and PowerPoint into LLM-ready format. | 🟣 OSS | 7.4k |
| [pdf-craft](https://github.com/oomol-lab/pdf-craft) | Converts PDF files into other formats such as Markdown and EPUB. | 🟣 OSS | 6.8k |
| [Parsr](https://github.com/axa-group/Parsr) | A tool that transforms PDFs, documents, and images into enriched structured data. | 🟣 OSS | 6.2k |
| [chunkr](https://github.com/lumina-ai-inc/chunkr) | Vision infrastructure for converting complex documents into LLM-ready data. | 🟣 OSS | 4.2k |
| [tika](https://github.com/apache/tika) | Toolkit detecting and extracting metadata and text from 1000+ file types. | 🟣 OSS | 4.2k |
| [sumy](https://github.com/miso-belica/sumy) | Python module for automatic text summarization of documents and HTML pages. | 🟣 OSS | 3.7k |
| [AI-reads-books-page-by-page](https://github.com/echohive42/AI-reads-books-page-by-page) | Page-by-page PDF knowledge extractor and summarizer using AI. | 🟣 OSS | 3.4k |
| [Pix2Text](https://github.com/breezedeus/Pix2Text) | Open-source tool recognizing layouts, tables, formulas, and text as Markdown. | 🟣 OSS | 3.3k |
| [deepdoctection](https://github.com/deepdoctection/deepdoctection) | Document AI toolkit for layout analysis and information extraction. | 🟣 OSS | 3.3k |
| [open-parse](https://github.com/Filimoa/open-parse) | Document parser with layout and table detection that prepares files for LLM use. | 🟣 OSS | 3.1k |
| [kordoc](https://github.com/chrisryugj/kordoc) | Read, diff, edit, write, and convert Korean documents across HWP, PDF, and Office formats. | 🟣 OSS | 3k |
| [paperless-gpt](https://github.com/icereed/paperless-gpt) | Use LLMs and vision OCR to handle paperless-ngx document digitalization. | 🟣 OSS | 2.8k |
| [ade-cli](https://github.com/landing-ai/ade-cli) | LandingAI CLI for parsing documents and extracting schema-shaped data from the terminal. | 🟣 OSS | 2.4k |
| [markpdfdown](https://github.com/MarkPDFdown/markpdfdown) | PDF to Markdown converter that reads pages with vision LLMs. | 🟣 OSS | 2.3k |
| [pymupdf4llm](https://github.com/pymupdf/pymupdf4llm) | PyMuPDF-based library that extracts PDF content as Markdown for LLM and RAG use. | 🟣 OSS | 2.3k |
| [deepseekocrapp](https://github.com/rdumasia303/deepseek_ocr_app) | Quick app for DeepSeek OCR. | 🟣 OSS | 1.9k |
| [ebook-GPT-translator](https://github.com/jesselau76/ebook-GPT-translator) | Enjoy reading with your favorite style. | 🟣 OSS | 1.7k |
| [tika-python](https://github.com/chrismattmann/tika-python) | Python client for Apache Tika that extracts text and metadata from documents. | 🟣 OSS | 1.7k |
| [docling-api](https://github.com/drmingler/docling-api) | Deployable backend server that converts PDFs, Office files, HTML and images to Markdown. | 🟣 OSS | 1.5k |
| [ebook-to-mindmap](https://github.com/SSShooter/ebook-to-mindmap) | AI-powered summaries by extracting content from EPUB and PDF. | 🟣 OSS | 1.4k |
| [sourcey](https://github.com/sourcey/sourcey) 🔌 | Documentation generator from OpenAPI, MCP, Doxygen, and Markdown. | 🟣 OSS | 1.4k |
| [easyread](https://github.com/Edwardxlai/easyread) | Translate English PDF papers to Chinese with side-by-side view and AI Q&A. | 🟣 OSS | 1.2k |
| [PaddleOCR2Pytorch](https://github.com/frotms/PaddleOCR2Pytorch) | Run PaddleOCR models in PyTorch. | 🟣 OSS | 1.2k |
| [docx-editor](https://github.com/superdoc/docx-editor) | DOCX editor and agent SDK for reviewing, filling, and editing Word documents. | 🟣 OSS | 1.1k |
| [python-mammoth](https://github.com/mwilliamson/python-mammoth) | Convert Word documents (.docx files) to HTML. | 🟣 OSS | 1.1k |
| [mdream](https://github.com/harlan-zw/mdream) | Fast HTML to Markdown converter optimized for LLMs. | 🟣 OSS | 1k |

## Structured extraction

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [unstract](https://github.com/Zipstack/unstract) | LLM-driven extraction of structured data from unstructured documents. | 🟣 OSS | 7.5k |
| [pdfGPT](https://github.com/bhaskatripathi/pdfGPT) | PDF GPT allows you to chat with the contents of your PDF file by using GPT capabilities. The. | 🟣 OSS | 7.2k |
| [paperless-ai](https://github.com/clusterzx/paperless-ai) | Analyzes and tags Paperless-ngx documents with OpenAI, Ollama, DeepSeek and other LLMs. | 🟣 OSS | 6k |
| [grobid](https://github.com/grobidOrg/grobid) | Machine learning for extracting structured data from scholarly documents. | 🟣 OSS | 5.2k |
| [docetl](https://github.com/ucbepic/docetl) | A system for agentic LLM-powered data processing and ETL. | 🟣 OSS | 4.3k |
| [text-extract-api](https://github.com/CatchTheTornado/text-extract-api) | API to extract text from documents and images into JSON or Markdown. | 🟣 OSS | 3.2k |
| [WebPlotDigitizer](https://github.com/automeris-io/WebPlotDigitizer) | Computer vision tool to extract numerical data from plot images. | 🟣 OSS | 3.2k |
| [NeMo-Retriever](https://github.com/NVIDIA/NeMo-Retriever) | Scalable document content and metadata extraction microservice for downstream generative applications. | 🟣 OSS | 3k |
| [instill-core](https://github.com/instill-ai/instill-core) | Instill Core is a full-stack AI infrastructure tool for data, model and pipeline. | 🟣 OSS | 2.3k |
| [contextgem](https://github.com/shcherbak-ai/contextgem) | Extracts structured data and insights from documents using LLMs and decision models. | 🟣 OSS | 2.1k |
| [docext](https://github.com/NanoNets/docext) | OCR-free unstructured data extraction and markdown conversion toolkit. | 🟣 OSS | 2.1k |
| [Extractthinker](https://github.com/enoch3712/ExtractThinker) | ExtractThinker is a Document Intelligence library for LLMs, offering ORM-style interaction for flexible and powerful document workflows. | 🟣 OSS | 1.6k |
| [thepipe](https://github.com/emcf/thepipe) | Extracts clean data from complex documents using vision-language models. | 🟣 OSS | 1.5k |
| [lift](https://github.com/datalab-to/lift) | Extracts structured data from documents quickly and accurately using AI and OCR. | 🟣 OSS | 1.3k |

## PDF libraries

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF) | 1 PDF Application on GitHub that lets you edit PDFs on any device anywhere. | 🟣 OSS | 96.7k |
| [pdf.js](https://github.com/mozilla/pdf.js) | PDF rendering in the browser with JavaScript. | 🟣 OSS | 54.1k |
| [PDFMathTranslate](https://github.com/PDFMathTranslate/PDFMathTranslate) | AI-powered PDF translation preserving layout; supports Google, DeepL, Ollama, OpenAI. | 🟣 OSS | 38.4k |
| [PyMuPDF](https://github.com/pymupdf/PyMuPDF) | High-performance Python library for PDF data extraction and manipulation. | 🟣 OSS | 11.1k |
| [pdfplumber](https://github.com/jsvine/pdfplumber) | Plumb PDFs for detailed character, rectangle, and table extraction. | 🟣 OSS | 10.9k |
| [pypdf](https://github.com/py-pdf/pypdf) | Pure-Python PDF library for splitting, merging, cropping, and transforming pages. | 🟣 OSS | 10.3k |
| [pdfcpu](https://github.com/pdfcpu/pdfcpu) | PDF tooling for Go and the command line. | 🟣 OSS | 8.9k |
| [pdfminer.six](https://github.com/pdfminer/pdfminer.six) | Community maintained fork of pdfminer - we fathom PDF. | 🟣 OSS | 7.1k |
| [qpdf](https://github.com/qpdf/qpdf) | Qpdf: A content-preserving PDF document transformer. | 🟣 OSS | 5.6k |
| [OpenPDF](https://github.com/LibrePDF/OpenPDF) | Open-source Java PDF library. | 🟣 OSS | 4.4k |
| [camelot](https://github.com/camelot-dev/camelot) | A Python library to extract tabular data from PDFs. | 🟣 OSS | 3.9k |
| [pdfbox](https://github.com/apache/pdfbox) | Java library for working with PDF documents. | 🟣 OSS | 3.1k |
| [pikepdf](https://github.com/pikepdf/pikepdf) | A Python library for reading and writing PDF, powered by QPDF. | 🟣 OSS | 2.8k |

## Chunking & data pipelines

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [magika](https://github.com/google/magika) | AI-powered file-type detection. | 🟣 OSS | 18.8k |
| [dvc](https://github.com/treeverse/dvc) | Data Versioning and ML Experiments. | 🟣 OSS | 16k |
| [chonkie](https://github.com/feyninc/chonkie) | Lightweight ingestion library for fast, efficient, robust RAG pipelines. | 🟣 OSS | 4.8k |
| [smartopen](https://github.com/piskvorky/smart_open) | Stream large files from S3, GCS and HDFS. | 🟣 OSS | 3.5k |
| [datatrove](https://github.com/huggingface/datatrove) | Platform-agnostic pipeline blocks for large-scale data processing. | 🟣 OSS | 3.4k |
| [feedparser](https://github.com/kurtmckee/feedparser) | Universal feed parser for RSS and Atom. | 🟣 OSS | 2.5k |
| [dolma](https://github.com/allenai/dolma) | Data and tools for generating and inspecting OLMo pre-training data. | 🟣 OSS | 1.6k |
| [filesystemspec](https://github.com/fsspec/filesystem_spec) | Unified interface to local and remote filesystems. | 🟣 OSS | 1.4k |

## Media ingestion

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [moviepy](https://github.com/Zulko/moviepy) | Video editing with Python. | 🟣 OSS | 15.2k |
| [Pillow](https://github.com/python-pillow/Pillow) | Imaging library for Python. | 🟣 OSS | 14k |
| [VidBee](https://github.com/nexmoe/VidBee) | Download, transcribe, summarize, and chat with video and audio media. | 🟣 OSS | 11.2k |
| [AI-Media2Doc](https://github.com/hanshuaikang/AI-Media2Doc) | Tool to convert audio and video content into various document formats using AI. | 🟣 OSS | 4.1k |
| [AudioNotes](https://github.com/harry0703/AudioNotes) | Extracts audio and video content with ASR and an LLM into structured Markdown notes. | 🟣 OSS | 2.6k |

## Framework built-in tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Directory Read](https://docs.crewai.com/en/tools/file-document/directoryreadtool) | Built-in tool that lists the files in a folder. | 🟣 OSS | — |
| [File Read](https://docs.crewai.com/en/tools/file-document/filereadtool) | Built-in tool that loads a file into the agent context. | 🟣 OSS | — |
| [File Writer](https://docs.crewai.com/en/tools/file-document/filewritetool) | Built-in tool that saves generated content to disk. | 🟣 OSS | — |
| [PDF Text Writing](https://docs.crewai.com/en/tools/file-document/pdftextwritingtool) | Built-in tool that writes text onto an existing PDF. | 🟣 OSS | — |

## MCP server

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [conv2pdf-mcp](https://github.com/jamalofski/conv2pdf-mcp) 🔌 🎖️ | Convert Office documents, images and e-books on your computer to PDF, convert PDFs to Word or images, and merge, split, compress, protect or number PDFs via the conv2pdf… | 🟣 OSS | — |
| [mcp-server-box-remote](https://github.com/box/mcp-server-box-remote) 🔌 🎖️ | Access Box content: search, ask questions about files and folders, and extract data. | 🟣 OSS | — |
| [obsideo-mcp](https://github.com/Regan-Milne/obsideo-mcp) 🔌 🎖️ | Encrypted S3-compatible object storage with cryptographic possession proofs: put, get, list and delete objects, with optional client-side encryption. | 🟣 OSS | — |

## More tools

| Tool | What it does | Pricing | ⭐ Stars |
|------|--------------|---------|---------:|
| [Amazon Textract](https://aws.amazon.com/textract/) | Managed OCR for text, forms and tables in scanned documents. | 🔵 Paid | — |
| [Mistral OCR](https://docs.mistral.ai/capabilities/document_ai/basic_ocr/) | OCR API that returns text, tables and layout from PDFs and images. | 🔵 Paid | — |
