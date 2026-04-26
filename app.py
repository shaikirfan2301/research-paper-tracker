"""
Research Paper Tracker with Semantic Search — Streamlit UI
"""

import os
import sys

import streamlit as st
import pandas as pd

from backend import (
    init_from_cache,
    add_paper,
    add_papers_batch,
    search_papers,
    chroma_search,
    get_all_papers,
    get_paper_count,
    get_papers_by_year,
    get_papers_by_category,
    clear_database,
    delete_paper,
)
from sample_papers import SAMPLE_PAPERS

# ── Page config ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="PaperTracker — Semantic Search",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ──────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .paper-card {
        background-color: white;
        border-radius: 12px;
        padding: 1.25rem;
        margin-bottom: 1rem;
        border: 1px solid #e9ecef;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        transition: box-shadow 0.2s ease;
    }
    .paper-card:hover {
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    }
    .paper-title {
        font-size: 1.15rem;
        font-weight: 600;
        color: #1a1a2e;
        margin-bottom: 0.25rem;
        line-height: 1.35;
    }
    .paper-meta {
        font-size: 0.85rem;
        color: #6c757d;
        margin-bottom: 0.5rem;
    }
    .paper-abstract {
        font-size: 0.92rem;
        color: #343a40;
        line-height: 1.55;
    }
    .score-badge {
        display: inline-flex;
        align-items: center;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-right: 0.5rem;
    }
    .score-high {
        background-color: #d1fae5;
        color: #065f46;
    }
    .score-mid {
        background-color: #fef3c7;
        color: #92400e;
    }
    .score-low {
        background-color: #fee2e2;
        color: #991b1b;
    }
    .tag-pill {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 500;
        background-color: #e0e7ff;
        color: #3730a3;
        margin-right: 0.35rem;
        margin-bottom: 0.35rem;
    }
    .stat-card {
        background: white;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        border: 1px solid #e9ecef;
    }
    .stat-number {
        font-size: 2rem;
        font-weight: 700;
        color: #2563eb;
    }
    .stat-label {
        font-size: 0.85rem;
        color: #6c757d;
    }
    .header-container {
        padding: 0.5rem 0 1rem 0;
    }
    .search-bar input {
        font-size: 1.1rem !important;
    }
    /* Tab styling override */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        height: 40px;
        padding-left: 1rem;
        padding-right: 1rem;
        font-size: 1rem;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

# ── Initialize backend ──────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def _init_backend():
    init_from_cache()
    return True

_init_backend()

# ── Sidebar ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("🔬 PaperTracker")
    st.markdown("**Semantic search over research papers.**")
    st.markdown("---")

    st.subheader("📊 Database Stats")
    count = get_paper_count()
    st.metric("Total Papers", count)

    if count > 0:
        year_hist = get_papers_by_year()
        if year_hist:
            st.markdown("**Papers by Year**")
            df_year = pd.DataFrame(list(year_hist.items()), columns=["Year", "Count"])
            st.bar_chart(df_year.set_index("Year"), height=150, use_container_width=True)

        cat_hist = get_papers_by_category()
        if cat_hist:
            st.markdown("**Top Categories**")
            top_cats = dict(list(cat_hist.items())[:6])
            for cat, c in top_cats.items():
                st.markdown(f"<small>{cat}: <b>{c}</b></small>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Engine**")
    st.markdown("- 🤖 `all-MiniLM-L6-v2` embeddings")
    st.markdown("- 🧠 FAISS vector search")
    st.markdown("- 💾 ChromaDB persistence")

    if count == 0:
        if st.button("🚀 Load Sample Papers", type="primary", use_container_width=True):
            with st.spinner("Embedding 33 sample papers…"):
                add_papers_batch(SAMPLE_PAPERS)
            st.success(f"Loaded {len(SAMPLE_PAPERS)} papers!")
            st.rerun()

    if count > 0:
        with st.expander("⚙️ Danger Zone"):
            if st.button("🗑️ Clear All Papers", use_container_width=True):
                clear_database()
                st.success("Database cleared.")
                st.rerun()

# ── Main header ─────────────────────────────────────────────────────────
st.markdown('<div class="header-container">', unsafe_allow_html=True)
st.markdown("<h1 style='margin-bottom:0.25rem;'>Research Paper Tracker</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#6c757d; margin-top:0;'>Find papers by <b>meaning</b>, not just keywords.</p>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# ── Tabs ────────────────────────────────────────────────────────────────
tab_search, tab_add, tab_browse, tab_about = st.tabs([
    "🔍 Semantic Search",
    "➕ Add Paper",
    "📚 All Papers",
    "ℹ️ About",
])


# ════════════════════════════════════════════════════════════════════════
# TAB 1: SEARCH
# ════════════════════════════════════════════════════════════════════════
with tab_search:
    col1, col2 = st.columns([4, 1])
    with col1:
        query = st.text_input(
            "Search papers by meaning",
            placeholder="e.g., 'neural networks for image generation' or 'attention mechanism in transformers'",
            label_visibility="collapsed",
        )
    with col2:
        top_k = st.number_input("Top-K", min_value=1, max_value=50, value=10, step=1)

    search_btn = st.button("🔎 Search", type="primary", use_container_width=False)

    if search_btn and query.strip():
        with st.spinner("Searching semantically…"):
            results = search_papers(query.strip(), top_k=int(top_k))

        if not results:
            st.info("No papers found. Try rephrasing your query, or add more papers to the database.")
        else:
            st.markdown(f"**Found {len(results)} relevant paper(s)**")
            st.markdown("---")

            for paper in results:
                score = paper.get("similarity_score", 0)
                if score >= 0.8:
                    score_class = "score-high"
                    score_label = "Excellent Match"
                elif score >= 0.6:
                    score_class = "score-mid"
                    score_label = "Good Match"
                else:
                    score_class = "score-low"
                    score_label = "Related"

                # Tags
                tags_html = ""
                tags = paper.get("tags", "")
                if tags:
                    for tag in [t.strip() for t in tags.split(",") if t.strip()]:
                        tags_html += f'<span class="tag-pill">{tag}</span>'

                # Link
                link_html = ""
                link = paper.get("link", "")
                if link:
                    link_html = f' <a href="{link}" target="_blank" style="font-size:0.85rem; text-decoration:none;">🔗 Link</a>'

                st.markdown(f"""
                <div class="paper-card">
                    <div class="paper-title">{paper.get('title', 'Untitled')}{link_html}</div>
                    <div class="paper-meta">
                        <b>Authors:</b> {paper.get('authors', 'Unknown')} &nbsp;|&nbsp;
                        <b>Year:</b> {paper.get('year', 'N/A')} &nbsp;|&nbsp;
                        <b>Categories:</b> {paper.get('categories', 'Uncategorized')}
                    </div>
                    <div style="margin-bottom: 0.5rem;">
                        <span class="score-badge {score_class}">{score_label} — {score:.3f}</span>
                    </div>
                    <div class="paper-abstract">{paper.get('abstract', '')}</div>
                    <div style="margin-top: 0.5rem;">{tags_html}</div>
                </div>
                """, unsafe_allow_html=True)
    elif search_btn and not query.strip():
        st.warning("Please enter a search query.")
    else:
        if get_paper_count() == 0:
            st.info("👈 Use the sidebar to load sample papers into the database.")
        else:
            st.info("Type a query above and click **Search** to find relevant papers by meaning.")


# ════════════════════════════════════════════════════════════════════════
# TAB 2: ADD PAPER
# ════════════════════════════════════════════════════════════════════════
with tab_add:
    st.subheader("Add a New Research Paper")
    st.markdown("Fill in the details below. The abstract will be embedded for semantic search.")

    with st.form("add_paper_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            title = st.text_input("Title *", placeholder="Paper title")
            authors = st.text_input("Authors", placeholder="Comma-separated author names")
        with col2:
            year = st.number_input("Year", min_value=1900, max_value=2100, value=2024, step=1)
            link = st.text_input("Link / DOI", placeholder="https://arxiv.org/abs/...")

        abstract = st.text_area(
            "Abstract *",
            placeholder="Paste the paper abstract here. This is what powers semantic search.",
            height=180,
        )

        col3, col4 = st.columns(2)
        with col3:
            categories = st.text_input(
                "Categories",
                placeholder="e.g., Computer Vision, NLP",
                help="Comma-separated research categories"
            )
        with col4:
            tags = st.text_input(
                "Tags",
                placeholder="e.g., transformer, attention, GPT",
                help="Comma-separated tags for filtering"
            )

        submitted = st.form_submit_button("➕ Add Paper", type="primary", use_container_width=True)

        if submitted:
            if not title.strip() or not abstract.strip():
                st.error("Title and Abstract are required.")
            else:
                with st.spinner("Generating embedding and saving…"):
                    paper_id = add_paper(
                        title=title.strip(),
                        abstract=abstract.strip(),
                        authors=authors.strip(),
                        year=int(year),
                        link=link.strip(),
                        categories=categories.strip(),
                        tags=tags.strip(),
                    )
                st.success(f"Paper added! ID: `{paper_id}`")
                st.balloons()


# ════════════════════════════════════════════════════════════════════════
# TAB 3: BROWSE ALL
# ════════════════════════════════════════════════════════════════════════
with tab_browse:
    st.subheader("All Papers in Database")

    papers = get_all_papers()
    if not papers:
        st.info("No papers in the database yet. Use the sidebar to load samples or the Add Paper tab to add your own.")
    else:
        # Filters
        filter_col1, filter_col2, filter_col3 = st.columns([2, 2, 1])
        with filter_col1:
            search_filter = st.text_input("🔎 Filter by title/author", placeholder="Quick filter…", key="browse_filter")
        with filter_col2:
            cat_filter = st.selectbox(
                "Filter by category",
                ["All"] + sorted(list(set(
                    c.strip()
                    for p in papers
                    for c in p.get("categories", "").split(",")
                    if c.strip()
                ))),
                key="cat_filter",
            )
        with filter_col3:
            sort_by = st.selectbox("Sort by", ["Year (newest)", "Year (oldest)", "Title A-Z", "Title Z-A"], key="sort_by")

        # Apply filters
        filtered = papers[:]
        if search_filter.strip():
            q = search_filter.lower()
            filtered = [p for p in filtered if q in p.get("title", "").lower() or q in p.get("authors", "").lower()]
        if cat_filter != "All":
            filtered = [p for p in filtered if cat_filter in p.get("categories", "")]

        # Sort
        if sort_by == "Year (newest)":
            filtered.sort(key=lambda p: p.get("year", 0), reverse=True)
        elif sort_by == "Year (oldest)":
            filtered.sort(key=lambda p: p.get("year", 0))
        elif sort_by == "Title A-Z":
            filtered.sort(key=lambda p: p.get("title", "").lower())
        else:
            filtered.sort(key=lambda p: p.get("title", "").lower(), reverse=True)

        st.markdown(f"**Showing {len(filtered)} of {len(papers)} papers**")

        for paper in filtered:
            tags_html = ""
            tags = paper.get("tags", "")
            if tags:
                for tag in [t.strip() for t in tags.split(",") if t.strip()][:5]:
                    tags_html += f'<span class="tag-pill">{tag}</span>'

            link_html = ""
            link = paper.get("link", "")
            if link:
                link_html = f' <a href="{link}" target="_blank" style="font-size:0.85rem; text-decoration:none;">🔗 Link</a>'

            col_actions = st.columns([6, 1])
            with col_actions[0]:
                st.markdown(f"""
                <div class="paper-card">
                    <div class="paper-title">{paper.get('title', 'Untitled')}{link_html}</div>
                    <div class="paper-meta">
                        <b>Authors:</b> {paper.get('authors', 'Unknown')} &nbsp;|&nbsp;
                        <b>Year:</b> {paper.get('year', 'N/A')} &nbsp;|&nbsp;
                        <b>Categories:</b> {paper.get('categories', 'Uncategorized')}
                    </div>
                    <div class="paper-abstract">{paper.get('abstract', '')[:500]}{"…" if len(paper.get('abstract', '')) > 500 else ""}</div>
                    <div style="margin-top: 0.5rem;">{tags_html}</div>
                </div>
                """, unsafe_allow_html=True)
            with col_actions[1]:
                if st.button("🗑️", key=f"del_{paper.get('id', 'x')}", help="Delete this paper"):
                    delete_paper(paper.get("id", ""))
                    st.rerun()


# ════════════════════════════════════════════════════════════════════════
# TAB 4: ABOUT
# ════════════════════════════════════════════════════════════════════════
with tab_about:
    st.subheader("About PaperTracker")
    st.markdown("""
    **PaperTracker** is a semantic search system for research papers that goes beyond keyword matching.
    
    ### How it works
    1. **Embeddings** — Every paper abstract is converted into a dense vector using `sentence-transformers/all-MiniLM-L6-v2`.
    2. **FAISS** — Vectors are indexed with FAISS for fast approximate nearest-neighbor search.
    3. **ChromaDB** — Paper metadata, abstracts, and embeddings are persisted in ChromaDB for durability.
    4. **Semantic Search** — When you type a query, it's embedded the same way and matched against all paper vectors by cosine similarity.

    ### Architecture
    - **Backend:** Python + Sentence Transformers + FAISS + ChromaDB
    - **Frontend:** Streamlit with custom CSS
    - **Pre-loaded Data:** 33 landmark ML/AI papers from 2012–2023

    ### Why this is useful
    - Keyword search misses semantically related papers that use different terminology.
    - Embedding-based search captures conceptual similarity — e.g., searching for *"self-play in games"* returns both AlphaGo and AlphaZero papers, even if neither title contains those exact words.
    """
    )

    st.markdown("---")
    st.markdown("Built with 💙 using Streamlit, ChromaDB, FAISS, and Sentence Transformers.")
