# 🧠 RAG-Based Question Answering System (From Scratch)

A fully custom Retrieval-Augmented Generation (RAG) system built from scratch without relying on high-level frameworks like LangChain.  
This project demonstrates deep understanding of document processing, semantic search, reranking, and evaluation.

---

## 🚀 Features

- 📄 **Multi-document ingestion (PDF support)**
- ✂️ **Semantic chunking pipeline**
- 🔍 **FAISS-based vector search**
- 🧠 **Cross-encoder reranking (improves retrieval quality)**
- 💬 **LLM-based answer generation (phi model via API)**
- 📊 **User feedback system (rating-based evaluation)**
- 📈 **Performance visualization using matplotlib**
- 💾 **Persistent FAISS index (save/load support)**

---

## 🏗️ System Architecture

User Query
↓
FAISS Retrieval (Top-K)
↓
Cross-Encoder Reranking
↓
Top Relevant Chunks
↓
LLM (phi)
↓
Answer Generation
↓
User Feedback (0–100 rating)
↓
Performance Tracking + Graph

---

## 🧠 Key Concepts Implemented

- Vector Embeddings using SentenceTransformers
- Approximate Nearest Neighbor Search (FAISS)
- Cross-Encoder Reranking
- Prompt Engineering for grounded responses
- Feedback-driven evaluation system
- Performance visualization

---

## 📂 Project Structure

RAG application/
│
├── README.md
├── requirements.txt
│
├── app/
│ ├── mains.py
│ ├── rag/
│ │ ├── vector_store.py
│ │ ├── retriever.py
│ │ ├── feedback.json
│ │
│ ├── ingestion/
│ │ ├── semantic_chunker.py
│ │ ├── cleaners/
│ │
│ ├── models/
│ │ └── llm.py


---

## ⚙️ Installation

```bash
# Clone repo
git clone <your-repo-link>

# Go into project
cd RAG-application

# Install dependencies
pip install -r requirements.txt

python -m app.mains

Usage
Load existing FAISS index or ingest new documents
Ask questions related to uploaded documents
System retrieves relevant chunks and generates answer
Provide rating (0–100) for evaluation
Type graph to visualize performance

Evaluation System

User provides feedback after each response
Ratings are stored in feedback.json
A line graph shows:
Performance over time
Average baseline
Deviations in system accuracy


⚠️ Limitations
Struggles with exact-match queries (dates, links, timestamps)
May mix multiple chunks, causing partial inaccuracies
Performance depends on chunking strategy and embedding model


🔧 Future Improvements
Hybrid search (keyword + semantic retrieval)
Better chunking for chat-based data
Stronger LLM (Mistral / LLaMA)
Agent-based tool integration