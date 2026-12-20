# Local GDD RAG

A local search-and-answer tool that answers questions from Game Design Document (GDD) Markdown files using **Ollama**, **ChromaDB**, and **pytest**.

## Stack

- **Embeddings:** `nomic-embed-text` (via Ollama)
- **LLM:** `llama3.2:3b` (via Ollama, `temperature=0`)
- **Vector Store:** ChromaDB (saved locally on disk)
- **Testing:** `pytest`

## Core Components

- **`chunker.py`**: Splits `.md` GDD files into overlapping chunks and attaches an `id`, `source` filename, and `text` to each.
- **`ingest.py`**: Creates or loads the ChromaDB collection, turns each chunk into a vector, and saves/updates its `id`, embedding, raw text (`document`), and `metadata`.
- **`retriever.py`**: Turns the user's question into a vector, finds the closest `top_k` matches in ChromaDB, and returns their text, metadata, and distance scores.
- **`rag_assistant.py`**: Calls `retriever.py`, bundles the matching chunks with their source filenames, and sends them with the question and system prompt to `llama3.2:3b`.
- **`test_rag.py`**: Automated tests for search results, answer accuracy, refusals on missing topics, and multi-part questions.

## Guardrails

- **Match-status check**: Stops a small model from contradicting itself (like saying `Match Status: NO` while still making up an answer). Python checks the status line and either keeps the answer (`YES`) or replaces it with `"Not covered in the GDD."` (`NO`).
- **Fixed temperature (`temperature=0`)**: Keeps wording more consistent across runs and cuts down on mashed-up rules.

## Setup & Usage

**Requirements:** Python 3.10+ and [Ollama](https://ollama.com/) running locally.

```bash
# 1. Download the local models
ollama pull nomic-embed-text
ollama pull llama3.2:3b

# 2. Install Python packages (inside your virtual environment)
pip install chromadb ollama pytest

# 3. Load your GDD .md files into ChromaDB
python ingest.py

# 4. Run the assistant
python rag_assistant.py

# 5. Run the tests
python -m pytest -v -s