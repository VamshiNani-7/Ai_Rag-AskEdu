# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Quick Start

```bash
# Activate virtual environment (Windows)
venv\Scripts\activate

# Run the app
streamlit run app.py
```

Access at http://localhost:8501

## Architecture Overview

AskEdu is a RAG-based AI study companion with 4 modular components:

```
User Input → Question Router → [RAG Pipeline OR Tech Advisor] → Response
                ↓
        Keyword detection decides routing
```

### Core Modules

| Module | Responsibility |
|---|---|
| `app.py` | Streamlit UI, chat history, question routing |
| `document_processor.py` | PDF extraction via PyMuPDF, text chunking (500 char + 50 overlap) |
| `embedding_engine.py` | HuggingFace embeddings (all-MiniLM-L6-v2) + ChromaDB storage |
| `rag_pipeline.py` | RetrievalQA chain with teacher-style prompt, Gemini Pro LLM |
| `tech_advisor.py` | Keyword-based tech question detection, separate Gemini chain |

### Data Flow

1. **Upload**: PDF → `DocumentProcessor` → text chunks
2. **Embed**: Chunks → `EmbeddingEngine` → ChromaDB vector store
3. **Query**: Question → retriever finds top-3 chunks → Gemini generates answer
4. **Route**: `TechAdvisor.is_tech_question()` determines if question bypasses RAG

### Key Design Decisions

- **Single document**: New upload clears ChromaDB (`clear_existing_data()`)
- **Teacher persona**: Prompt template in `rag_pipeline.py` enforces simple language
- **Tech questions**: Bypass RAG entirely, use direct LLM call with advisor prompt
- **CPU-only**: Embedding model runs on CPU (no GPU required)

## Common Commands

```bash
# Clear vector database (if corrupted)
rmdir /s chroma_db

# Reinstall dependencies
pip install -r requirements.txt

# Get fresh API key at https://ai.google.dev/
# Update .env file with: GEMINI_API_KEY=...
```

## API Key

Requires `GEMINI_API_KEY` in `.env`. Get free key at https://ai.google.dev/
