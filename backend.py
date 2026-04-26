"""
Backend module for Research Paper Tracker with Semantic Search.
Handles paper storage, embedding generation, ChromaDB persistence, and FAISS search.
"""

import os
import json
import uuid
import pickle
from typing import List, Dict, Any, Optional, Tuple

import numpy as np
import faiss
import chromadb
from sentence_transformers import SentenceTransformer


# ── Configuration ─────────────────────────────────────────────────────────
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
DB_PATH = "./chroma_db"
FAISS_INDEX_PATH = "./faiss_index.bin"
PAPERS_JSON_PATH = "./papers_cache.json"
EMBEDDINGS_PATH = "./embeddings_cache.npy"

# ── Globals (loaded lazily) ───────────────────────────────────────────────
_model: Optional[SentenceTransformer] = None
_chroma_client: Optional[chromadb.PersistentClient] = None
_collection = None
_faiss_index: Optional[faiss.Index] = None
_papers_list: List[Dict[str, Any]] = []
_embeddings_matrix: Optional[np.ndarray] = None


def get_model() -> SentenceTransformer:
    """Lazy-load the sentence transformer model."""
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def get_chroma_client() -> chromadb.PersistentClient:
    """Lazy-load ChromaDB persistent client."""
    global _chroma_client
    if _chroma_client is None:
        os.makedirs(DB_PATH, exist_ok=True)
        _chroma_client = chromadb.PersistentClient(path=DB_PATH)
    return _chroma_client


def get_collection():
    """Lazy-load ChromaDB collection."""
    global _collection
    if _collection is None:
        _collection = get_chroma_client().get_or_create_collection(
            name="research_papers",
            metadata={"hnsw:space": "cosine", "description": "Research papers with semantic embeddings"}
        )
    return _collection


def get_faiss_index() -> faiss.Index:
    """Lazy-load FAISS index (or create new)."""
    global _faiss_index
    if _faiss_index is None:
        if os.path.exists(FAISS_INDEX_PATH):
            _faiss_index = faiss.read_index(FAISS_INDEX_PATH)
        else:
            dim = get_model().get_embedding_dimension()
            _faiss_index = faiss.IndexFlatIP(dim)  # inner product = cosine after L2 norm
    return _faiss_index


def _save_faiss_index():
    """Persist FAISS index to disk."""
    if _faiss_index is not None:
        faiss.write_index(_faiss_index, FAISS_INDEX_PATH)


def _save_papers_cache():
    """Persist papers metadata cache."""
    with open(PAPERS_JSON_PATH, "w") as f:
        json.dump(_papers_list, f, indent=2)


def _load_papers_cache() -> List[Dict[str, Any]]:
    """Load papers metadata cache from disk."""
    global _papers_list
    if os.path.exists(PAPERS_JSON_PATH):
        with open(PAPERS_JSON_PATH, "r") as f:
            _papers_list = json.load(f)
    return _papers_list


def _load_embeddings() -> Optional[np.ndarray]:
    """Load embeddings matrix from disk."""
    global _embeddings_matrix
    if _embeddings_matrix is None and os.path.exists(EMBEDDINGS_PATH):
        _embeddings_matrix = np.load(EMBEDDINGS_PATH)
    return _embeddings_matrix


def _save_embeddings(embeddings: np.ndarray):
    """Persist embeddings matrix to disk."""
    global _embeddings_matrix
    _embeddings_matrix = embeddings
    np.save(EMBEDDINGS_PATH, embeddings)


# ── Core Paper Operations ────────────────────────────────────────────────

def add_paper(
    title: str,
    abstract: str,
    authors: str = "",
    year: int = 0,
    link: str = "",
    categories: str = "",
    tags: str = ""
) -> str:
    """
    Add a single paper. Returns the paper_id.
    """
    paper_id = f"paper_{uuid.uuid4().hex[:8]}"

    # Encode abstract
    model = get_model()
    embedding = model.encode([abstract], convert_to_numpy=True)
    faiss.normalize_L2(embedding)
    embedding = embedding.astype("float32")

    # ChromaDB add
    collection = get_collection()
    collection.add(
        ids=[paper_id],
        documents=[abstract],
        metadatas=[{
            "title": title,
            "authors": authors,
            "year": str(year),
            "link": link,
            "categories": categories,
            "tags": tags,
        }],
        embeddings=[embedding[0].tolist()],
    )

    # FAISS add
    index = get_faiss_index()
    index.add(embedding)

    # Update local cache
    paper_record = {
        "id": paper_id,
        "title": title,
        "abstract": abstract,
        "authors": authors,
        "year": year,
        "link": link,
        "categories": categories,
        "tags": tags,
    }
    _papers_list.append(paper_record)

    # Persist
    _save_faiss_index()
    _save_papers_cache()

    # Rebuild embeddings matrix
    _rebuild_embeddings_matrix()

    return paper_id


def add_papers_batch(papers: List[Dict[str, Any]]) -> List[str]:
    """Add multiple papers in one batch."""
    if not papers:
        return []

    model = get_model()
    abstracts = [p["abstract"] for p in papers]
    embeddings = model.encode(abstracts, convert_to_numpy=True)
    faiss.normalize_L2(embeddings)
    embeddings = embeddings.astype("float32")

    ids = [f"paper_{uuid.uuid4().hex[:8]}" for _ in papers]
    metadatas = [{
        "title": p.get("title", ""),
        "authors": p.get("authors", ""),
        "year": str(p.get("year", "")),
        "link": p.get("link", ""),
        "categories": p.get("categories", ""),
        "tags": p.get("tags", ""),
    } for p in papers]

    # ChromaDB batch add
    collection = get_collection()
    collection.add(
        ids=ids,
        documents=abstracts,
        metadatas=metadatas,
        embeddings=embeddings.tolist(),
    )

    # FAISS batch add
    index = get_faiss_index()
    index.add(embeddings)

    # Update cache
    for i, p in enumerate(papers):
        p["id"] = ids[i]
        _papers_list.append(p)

    _save_faiss_index()
    _save_papers_cache()
    _rebuild_embeddings_matrix()

    return ids


def _rebuild_embeddings_matrix():
    """Rebuild the in-memory embeddings matrix from ChromaDB."""
    global _embeddings_matrix
    collection = get_collection()
    count = collection.count()
    if count == 0:
        _embeddings_matrix = None
        return

    # ChromaDB query with empty where to get all embeddings
    result = collection.get(include=["embeddings"])
    embeddings_list = result.get("embeddings", [])
    if embeddings_list is not None and len(embeddings_list) > 0:
        _embeddings_matrix = np.array(embeddings_list, dtype="float32")
        _save_embeddings(_embeddings_matrix)
    else:
        _embeddings_matrix = None


def delete_paper(paper_id: str) -> bool:
    """Delete a paper by ID."""
    try:
        collection = get_collection()
        collection.delete(ids=[paper_id])

        # Remove from cache and rebuild FAISS
        global _papers_list
        _papers_list = [p for p in _papers_list if p["id"] != paper_id]
        _save_papers_cache()

        # Rebuild FAISS index from scratch
        _rebuild_faiss_from_chroma()
        return True
    except Exception:
        return False


def _rebuild_faiss_from_chroma():
    """Rebuild the FAISS index from ChromaDB contents."""
    global _faiss_index
    collection = get_collection()
    count = collection.count()

    dim = get_model().get_embedding_dimension()
    _faiss_index = faiss.IndexFlatIP(dim)

    if count > 0:
        result = collection.get(include=["embeddings"])
        embeddings_list = result.get("embeddings", [])
        if embeddings_list is not None and len(embeddings_list) > 0:
            embeddings = np.array(embeddings_list, dtype="float32")
            _faiss_index.add(embeddings)
            _save_embeddings(embeddings)

    _save_faiss_index()


def search_papers(query: str, top_k: int = 10) -> List[Dict[str, Any]]:
    """
    Semantic search using FAISS + ChromaDB metadata.
    Returns list of paper dicts enriched with similarity_score.
    """
    if not query.strip():
        return []

    index = get_faiss_index()
    if index.ntotal == 0:
        return []

    # Encode query
    model = get_model()
    query_emb = model.encode([query], convert_to_numpy=True)
    faiss.normalize_L2(query_emb)
    query_emb = query_emb.astype("float32")

    # FAISS search
    k = min(top_k, index.ntotal)
    distances, indices = index.search(query_emb, k)

    # Gather results
    collection = get_collection()
    results = []
    for i, idx in enumerate(indices[0]):
        if idx < 0 or idx >= len(_papers_list):
            continue
        paper = _papers_list[idx].copy()
        paper["similarity_score"] = float(distances[0][i])
        paper["rank"] = i + 1
        results.append(paper)

    return results


def chroma_search(query: str, top_k: int = 10) -> List[Dict[str, Any]]:
    """
    Semantic search using ChromaDB native query (for comparison / fallback).
    """
    if not query.strip():
        return []

    model = get_model()
    query_emb = model.encode([query], convert_to_numpy=True)
    query_emb = query_emb.astype("float32")

    collection = get_collection()
    count = collection.count()
    if count == 0:
        return []

    results_chroma = collection.query(
        query_embeddings=[query_emb.tolist()[0]],
        n_results=min(top_k, count),
        include=["documents", "metadatas", "distances"]
    )

    papers = []
    ids = results_chroma.get("ids", [[]])[0]
    docs = results_chroma.get("documents", [[]])[0]
    metas = results_chroma.get("metadatas", [[]])[0]
    dists = results_chroma.get("distances", [[]])[0]

    for i in range(len(ids)):
        meta = metas[i] if metas else {}
        papers.append({
            "id": ids[i],
            "title": meta.get("title", "Untitled"),
            "abstract": docs[i] if docs else "",
            "authors": meta.get("authors", ""),
            "year": int(meta.get("year", 0)) if meta.get("year", "0").isdigit() else 0,
            "link": meta.get("link", ""),
            "categories": meta.get("categories", ""),
            "tags": meta.get("tags", ""),
            "similarity_score": float(dists[i]) if dists else 0.0,
            "rank": i + 1,
        })
    return papers


def get_all_papers() -> List[Dict[str, Any]]:
    """Return all papers."""
    _load_papers_cache()
    return _papers_list.copy()


def get_paper_count() -> int:
    """Return total number of papers."""
    collection = get_collection()
    return collection.count()


def get_papers_by_year() -> Dict[int, int]:
    """Return histogram of papers per year."""
    papers = get_all_papers()
    hist = {}
    for p in papers:
        y = p.get("year", 0)
        if isinstance(y, int) and y > 0:
            hist[y] = hist.get(y, 0) + 1
    return dict(sorted(hist.items()))


def get_papers_by_category() -> Dict[str, int]:
    """Return histogram of papers per category."""
    papers = get_all_papers()
    hist = {}
    for p in papers:
        cats = p.get("categories", "")
        if cats:
            for cat in [c.strip() for c in cats.split(",") if c.strip()]:
                hist[cat] = hist.get(cat, 0) + 1
    return dict(sorted(hist.items(), key=lambda x: x[1], reverse=True))


def clear_database():
    """Clear all papers and rebuild empty indexes."""
    global _papers_list, _faiss_index, _embeddings_matrix
    try:
        client = get_chroma_client()
        client.delete_collection("research_papers")
        _collection = client.get_or_create_collection(name="research_papers")
    except Exception:
        pass

    dim = get_model().get_embedding_dimension()
    _faiss_index = faiss.IndexFlatIP(dim)
    _papers_list = []
    _embeddings_matrix = None

    for path in [FAISS_INDEX_PATH, PAPERS_JSON_PATH, EMBEDDINGS_PATH]:
        if os.path.exists(path):
            os.remove(path)


def init_from_cache():
    """Initialize backend state from disk caches."""
    _load_papers_cache()
    _load_embeddings()
    get_faiss_index()
    get_collection()
