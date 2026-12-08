# ✦ AI DataPro — Intelligent Document Processing & RAG

[![Live Demo](https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B)](https://ai-datapro-rag.streamlit.app/)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![RAG](https://img.shields.io/badge/AI-RAG-purple)
![LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-green)

## Overview

AI DataPro is an AI-powered multi-format document intelligence platform that transforms unstructured documents into actionable insights using Retrieval-Augmented Generation (RAG), semantic search and large language models.

## Key Features

- Multi-format document ingestion
- Semantic search using Hugging Face embeddings
- FAISS vector indexing and retrieval
- LangGraph workflow orchestration
- Source-grounded question answering
- Retrieved-content summarization
- Structured information extraction
- Image text extraction using OCR
- Retrieved evidence visualization
- Downloadable AI-generated answers
- Modern Streamlit user interface

## System Architecture

```mermaid
flowchart TD
    A[Document Upload] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Hugging Face Embeddings]
    D --> E[FAISS Vector Index]
    F[User Query] --> G[LangGraph Retrieval Node]
    E --> G
    G --> H[Top 5 Relevant Chunks]
    H --> I[Groq LLM Generation]
    I --> J[Answer and Source Evidence]
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Frontend | Streamlit |
| LLM Framework | LangChain |
| Workflow | LangGraph |
| Embeddings | Hugging Face MiniLM |
| Vector Search | FAISS |
| LLM | Groq GPT-OSS-20B |
| Document Processing | PyMuPDF, Pandas, python-docx, python-pptx |
| OCR | Tesseract |
| Testing | Pytest |
| Deployment | Streamlit Community Cloud |

## Supported File Formats

PDF, DOCX, PPTX, XLSX, CSV, TXT, Markdown, HTML, XML, JSON, PNG, JPG and JPEG.

Maximum upload size: 10 MB per file.

## RAG Implementation

- Chunk size: 1000 characters
- Chunk overlap: 150 characters
- Embedding model: all-MiniLM-L6-v2
- Embedding normalization enabled
- Retrieval: Top 5 relevant chunks
- LLM temperature: 0
- Context-grounded generation with source labels

## Repository Structure

```text
ai-datapro-rag/
├── .streamlit/
│   └── config.toml
├── tests/
│   └── test_engine.py
├── app.py
├── engine.py
├── requirements.txt
├── packages.txt
├── .gitignore
└── README.md
```

## Installation

```bash
git clone https://github.com/Rajusn/ai-datapro-rag.git
cd ai-datapro-rag
python -m venv .venv
```

Activate the environment on Windows:

```cmd
.venv\Scripts\activate.bat
```

Install dependencies and launch:

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Enter your Groq API key in the application settings.

Install Tesseract separately for image OCR.

## Testing and Validation

```bash
python -m pytest -q
```

Local functional testing demonstrated:

- PDF document processing
- Excel spreadsheet processing
- Generation of 158 indexed chunks from a test spreadsheet
- Semantic retrieval
- AI-generated responses
- Source references and retrieved evidence

Comprehensive retrieval accuracy and performance benchmarking remain future work.

## Security and Privacy

- API credentials are excluded from version control.
- Document indexes are session-based.
- Retrieved excerpts are sent to Groq.
- Users should upload only non-sensitive documents.

## Current Limitations

- No persistent database or authentication.
- Summaries are based on retrieved excerpts.
- Legacy DOC and scanned-PDF OCR are not supported.
- Generated JSON is not schema-validated.
- Source labels require independent verification.
- Cloud end-to-end testing remains pending.

## Future Enhancements

- Supabase PostgreSQL integration
- User authentication and RLS
- Full-document summarization
- AI mind maps
- Website summarization
- Document comparison
- Retrieval evaluation and performance benchmarking

## Live Application

https://ai-datapro-rag.streamlit.app/

## Developer

Raju SN

GitHub: https://github.com/Rajusn

LinkedIn: https://www.linkedin.com/in/raju-sn/
