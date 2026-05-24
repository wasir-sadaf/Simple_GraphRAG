# Simple Graph RAG

A minimal Graph RAG implementation using:

* LangChain
* NetworkX
* Google Gemini 2.5 Flash
* Gemini Embeddings (`models/gemini-embedding-001`)

This project combines:

* semantic retrieval (embeddings)
* graph-based traversal
* LLM generation

into a lightweight Graph RAG pipeline.

---

# Features

* Multi-file ingestion (`.txt` + `.pdf`)
* LangChain-based chunking
* Gemini embeddings
* Knowledge graph using NetworkX
* Hybrid retrieval:

  * vector similarity
  * graph neighbor expansion
* Interactive CLI chat

---

# Project Structure

```plaintext id="readme_struct"
graph-rag/
│
├── data/
│   └── docs/
│
├── storage/
│   └── graph.pkl
│
├── src/
│   ├── ingest.py
│   ├── chunk.py
│   ├── embed.py
│   ├── graph.py
│   ├── retrieve.py
│   ├── llm.py
│   └── pipeline.py
│
├── main.py
├── config.py
├── requirements.txt
├── .env
└── README.md
```

---

# Installation

## 1. Clone the repository

```bash id="clone_repo"
git clone <your-repo-url>
cd graph-rag
```

---

## 2. Create virtual environment

### Windows

```bash id="venv_windows"
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash id="venv_linux"
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install dependencies

```bash id="install_deps"
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env id="env_example"
GEMINI_API_KEY=your_api_key_here
```

Get API key from:

[Google AI Studio](https://aistudio.google.com/app/apikey?utm_source=chatgpt.com)

---

# Add Documents

Put your `.txt` or `.pdf` files inside:

```plaintext id="docs_folder"
data/docs/
```

Example:

```plaintext id="docs_examples"
data/docs/
├── ai_notes.txt
├── rag_paper.pdf
└── graph_theory.txt
```

---

# Run the Project

```bash id="run_project"
python main.py
```

---

# Example

```plaintext id="example_cli"
Chat started. Type 'exit' to quit.

Ask: What is Graph RAG?

Answer:
Graph RAG combines vector retrieval with graph-based relationships
to improve contextual reasoning and retrieval quality.

---
```

---

# How It Works

## 1. Ingestion

Reads all `.txt` and `.pdf` files from `data/docs`.

## 2. Chunking

Uses LangChain `RecursiveCharacterTextSplitter`.

## 3. Embedding

Creates embeddings using Gemini Embeddings.

## 4. Graph Building

Stores chunks as nodes in a NetworkX graph.

## 5. Retrieval

Combines:

* vector similarity search
* graph neighbor expansion

## 6. Generation

Uses Gemini 2.5 Flash to generate answers.

---

# Current Limitations

This is a minimal implementation.

Current graph structure is simple and mainly sequential.

Missing advanced features like:

* entity extraction
* semantic graph edges
* reranking
* persistent vector database
* hybrid scoring weights

---

# Future Improvements

* Entity-based graph construction
* Semantic edge creation
* Better retrieval ranking
* Chroma / FAISS integration
* Multi-hop graph traversal
* Streaming responses
* Web UI

---

# Tech Stack

| Component  | Technology        |
| ---------- | ----------------- |
| LLM        | Gemini 2.5 Flash  |
| Embeddings | Gemini Embeddings |
| Graph      | NetworkX          |
| Chunking   | LangChain         |
| Language   | Python            |

---

# License

MIT License

---

# Notes

This project is intentionally minimal and educational.

Goal:

* understand Graph RAG internals
* avoid unnecessary abstractions
* keep retrieval and graph logic transparent

Because honestly… most “AI frameworks” become architectural lasagna after 3 files.
