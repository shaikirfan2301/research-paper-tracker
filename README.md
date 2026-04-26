---
title: PaperTracker — Semantic Search
emoji: 🔬
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
pinned: false
---

# 🔬 PaperTracker — Research Paper Semantic Search

A **semantic search system** for research papers that goes beyond keyword matching to find papers by **meaning**. Built with **Streamlit**, **Sentence Transformers**, **FAISS**, and **ChromaDB**.

## ✨ Features

- **Semantic Search** — Search papers by natural language meaning, not just keywords
- **Dual Vector Backend** — FAISS for fast search + ChromaDB for persistent storage
- **33 Pre-loaded Papers** — Landmark ML/AI papers from 2012–2023
- **Add Your Own** — Simple form to add any paper with title, abstract, authors, year, link, and tags
- **Browse & Filter** — View all papers, filter by category, sort by year/title
- **Clean UI** — Minimal Streamlit design with similarity score badges

## 🏗️ Architecture

| Component | Technology |
|-----------|------------|
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` (384-dim) |
| Vector Search | FAISS (IndexFlatIP with cosine similarity) |
| Vector Store | ChromaDB (PersistentClient) |
| UI | Streamlit |

## 📝 Sample Queries

- `"attention mechanism in transformer"`
- `"reinforcement learning for games"`
- `"image generation with diffusion"`
- `"low rank adaptation large language models"`
- `"memory efficient attention GPU"`
- `"normalizing layers for faster training"`

## 🛠️ Local Setup

```bash
git clone https://huggingface.co/spaces/Irfan-2301/paper-tracker-semantic-search
cd paper-tracker-semantic-search
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 📂 Project Structure

```
├── app.py              # Streamlit UI
├── backend.py          # FAISS + ChromaDB + embedding logic
├── sample_papers.py    # 33 pre-loaded ML/AI papers
├── requirements.txt    # Dependencies
└── Dockerfile          # HF Space deployment
```

## 🔍 How Semantic Search Works

1. **Abstract → Embedding**: Each paper abstract is encoded into a 384-dimensional vector using `all-MiniLM-L6-v2`
2. **L2 Normalization**: Vectors are normalized so inner product = cosine similarity
3. **FAISS Indexing**: All vectors are indexed in a FAISS `IndexFlatIP` for exact nearest-neighbor search
4. **Query Matching**: Your query is embedded the same way; FAISS returns top-k most similar vectors
5. **Result Ranking**: Papers are scored from 0–1 (cosine similarity) and color-coded:
   - 🟢 **≥0.8** — Excellent Match
   - 🟡 **0.6–0.8** — Good Match
   - 🔴 **<0.6** — Related

## 📝 Sample Queries to Try

- `"attention mechanism in transformer"`
- `"reinforcement learning for games"`
- `"image generation with diffusion"`
- `"low rank adaptation large language models"`
- `"memory efficient attention GPU"`
- `"normalizing layers for faster training"`

## 📄 License

MIT
