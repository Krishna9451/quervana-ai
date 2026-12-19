# Quervana AI

Quervana AI is a RAG-based customer support chatbot that answers customer questions using company policy documents.

## Features

- PDF document ingestion and chunking
- Semantic search using FAISS
- Hugging Face embeddings
- AI-generated answers using Groq
- Document source references
- FastAPI REST API
- Streamlit chatbot interface
- Session-based chat history
- Basic error handling

## Architecture

```text
PDF Documents
      ↓
Document Chunking
      ↓
Hugging Face Embeddings
      ↓
FAISS Vector Store

Customer Question
      ↓
Streamlit Frontend
      ↓
FastAPI Backend
      ↓
Similarity Search
      ↓
Retrieved Context + Question
      ↓
Groq LLM
      ↓
Answer with Source References
```

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| RAG Framework | LangChain |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| LLM | GPT-OSS-20B via Groq |
| Backend | FastAPI |
| Frontend | Streamlit |
| Package Manager | uv |

## Project Structure

```text
quervana-ai/
├── backend/
│   ├── ingestion.py
│   ├── embeddings.py
│   ├── retrieval.py
│   ├── rag.py
│   ├── schemas.py
│   └── main.py
├── frontend/
│   └── app.py
├── data/
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── README.md
```

## Installation

Install dependencies:

```bash
uv sync
```

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
```

Generate the FAISS vector store:

```bash
uv run python backend/embeddings.py
```

Start the backend:

```bash
uv run uvicorn backend.main:app --reload
```

Start the frontend in a separate terminal:

```bash
uv run streamlit run frontend/app.py
```

## Access the Application

- Frontend: http://localhost:8501
- Backend: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Current Limitations

- Uses a local vector store.
- Chat history is session-based.
- Questions are processed independently.
- Designed as a basic RAG application rather than a production-ready system.

## Author

Shri Krishna Yadav