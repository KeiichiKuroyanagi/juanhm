# 🧠 JuanHM: AI Document Intelligence Engine

[![AI Engineering](https://img.shields.io/badge/Focus-AI%20Engineering-blue.svg)]()
[![OpenAI](https://img.shields.io/badge/Tech-OpenAI%20%2F%20GPT--4o-green.svg)]()
[![Computer Vision](https://img.shields.io/badge/Tech-OCR%20%2F%20Vision-orange.svg)]()

**JuanHM** is a production-grade **AI Document Intelligence Engine** designed to automate the extraction, analysis, and semantic understanding of complex documents. It bridges the gap between raw unstructured data (PDFs, images) and structured, actionable insights using state-of-the-art Deep Learning and LLMs.

## 🌟 Key Features

- **Automated Document Parsing:** Integrated OCR (Optical Character Recognition) to extract text from scanned images and PDFs.
- **Semantic Search & RAG:** Built-in vector database support for high-precision semantic search across indexed documents.
- **LLM-Based Summarization:** Intelligent, context-aware summarization using GPT-4o and LangChain.
- **Metadata Extraction:** Automatically identifies and extracts key entities (dates, amounts, names) from unstructured text.
- **Scalable Pipeline:** Modular architecture optimized for both batch processing and real-time inference.

## 🛠️ System Architecture

1.  **Ingestion:** Highly-efficient document loading and text normalization.
2.  **Vision Layer:** OCR-driven text extraction with layout awareness.
3.  **Embedding Engine:** Vectorization of text chunks for semantic indexing.
4.  **Inference Layer:** LLM-powered analysis, summarization, and query resolution.

## 🚀 Getting Started

`ash
# Clone the repository
git clone https://github.com/juan19808/juanhm.git

# Install requirements
pip install -r requirements.txt

# Configure your API keys
export OPENAI_API_KEY='your-key-here'

# Run the analysis engine
python main.py --input data/report.pdf --action summarize
`

## 📜 Roadmap

- [ ] Support for multi-lingual OCR in over 50 languages.
- [ ] Integration with Graph Databases for cross-document relationship mapping.
- [ ] Edge-deployment support for on-premise document security.

---
Developed with 🚀 by [Keiichi Kuroyanagi](https://www.linkedin.com/in/keiichi-kuroyanagi-24b606103/)