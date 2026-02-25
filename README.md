# LangGraph PDF RAG

A FastAPI-based **Retrieval-Augmented Generation (RAG)** application that lets you upload PDFs, store them as vector embeddings in Milvus, and ask questions about the content using local LLMs via Ollama.

## Tech Stack

- **FastAPI** — REST API framework
- **Ollama** — Local LLM inference (`qwen2.5:7b` for chat, `qwen3-embedding` for embeddings)
- **Milvus** — Vector database for similarity search
- **PyPDF2** — PDF text extraction
- **Docker** — Containerized deployment

## Project Structure

```
src/
├── main.py                  # FastAPI app entry point
├── controllers/
│   ├── pdf.py               # PDF upload endpoint
│   └── agent.py             # Question-answering endpoint
├── services/
│   ├── pdf_service.py       # PDF parsing & chunking
│   ├── ai_model.py          # Ollama LLM & embedding client
│   ├── vector_db.py         # Milvus vector database client
│   └── agent.py             # RAG orchestration service
├── dto/
├── models/
├── schema/
├── tools/
└── utils/
```

## Prerequisites

- **Python 3.14+**
- **Docker & Docker Compose**
- **Ollama** installed on your machine ([ollama.com](https://ollama.com))

## Setup

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd LangGraph
```

### 2. Pull the required Ollama models

```bash
ollama pull qwen2.5:7b
ollama pull qwen3-embedding
```

### 3. Configure environment variables

Create a `.env` file in the project root (or edit the existing one):

```env
# Milvus Vector DB Configuration
MILVUS_URI=http://localhost:19530
MILVUS_TOKEN=
MILVUS_DB_NAME=default
MILVUS_COLLECTION_NAME=pdf_chunks
MILVUS_EMBEDDING_DIM=4096

# Ollama (OpenAI-compatible API)
OPENAI_API_KEY=ollama
OPENAI_API_URL=http://localhost:11434/v1
```

> **Note:** When running the app inside Docker, change `OPENAI_API_URL` to `http://host.docker.internal:11434/v1` so it can reach Ollama on the host machine.

---

## Running the App

### Option A: Local Development

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
make install
# or: pip install -r requirements.txt

# Start Ollama (if not already running)
ollama serve

# Start Milvus via Docker
docker compose up milvus -d

# Run the dev server (auto-reload)
make dev
# or: uvicorn src.main:app --reload --port 8001
```

The API will be available at **http://localhost:8001**

### Option B: Production (Docker)

```bash
# Build the Docker image
make build

# Start all services (app + Milvus)
make up

# View logs
make logs

# Stop all services
make down

# Full cleanup (removes data volumes too)
make clean
```

The API will be available at **http://localhost:8001**

---

## API Endpoints

### Upload a PDF

```
POST /pdf/upload
```

Upload a PDF file to extract text, generate embeddings, and store them in Milvus.

**Request:** `multipart/form-data` with a `file` field

```bash
curl -X POST http://localhost:8001/pdf/upload \
  -F "file=@document.pdf"
```

**Response:**
```json
{
  "filename": "document.pdf",
  "content_type": "application/pdf",
  "chunks": ["chunk1 text...", "chunk2 text..."],
  "file_path": "uploads/document.pdf",
  "embeddings": [[0.046, -0.015, ...], ...]
}
```

---

### Ask a Question

```
POST /agent/ask
```

Ask a question about the uploaded PDF content. Uses RAG to retrieve relevant chunks and generate an answer.

**Request:** `application/json`

```bash
curl -X POST http://localhost:8001/agent/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What is this document about?"}'
```

**Response:**
```json
{
  "response": "Based on the document, it covers..."
}
```

---

## Makefile Commands

| Command | Description |
|---------|-------------|
| `make install` | Install Python dependencies |
| `make dev` | Start dev server with auto-reload |
| `make build` | Build the Docker image |
| `make up` | Start all services (app + Milvus) |
| `make down` | Stop all services |
| `make logs` | Tail the app container logs |
| `make restart` | Restart the app container |
| `make clean` | Stop services and remove all data volumes |

## API Documentation

Once the server is running, visit:

- **Swagger UI:** http://localhost:8001/docs
- **ReDoc:** http://localhost:8001/redoc
