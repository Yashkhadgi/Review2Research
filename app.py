import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from dotenv import load_dotenv
load_dotenv()

# ─────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Review2Research",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CSS Styling
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Dark background */
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%);
    color: #e2e8f0;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(15, 23, 42, 0.95) !important;
    border-right: 1px solid rgba(99,102,241,0.3);
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 4px;
    background: rgba(30,27,75,0.5);
    border-radius: 12px;
    padding: 4px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 8px;
    color: #94a3b8;
    font-weight: 500;
    padding: 8px 16px;
    border: none;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: white !important;
}

/* Cards */
.metric-card {
    background: rgba(99,102,241,0.1);
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 16px;
    padding: 20px;
    margin: 8px 0;
    transition: transform 0.2s;
}

.metric-card:hover { transform: translateY(-2px); }

.score-header {
    font-size: 2.5rem;
    font-weight: 700;
    background: linear-gradient(135deg, #6366f1, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Badges */
.badge-green  { background:#065f46; color:#6ee7b7; border-radius:8px; padding:4px 12px; font-size:0.85rem; font-weight:600; }
.badge-yellow { background:#78350f; color:#fcd34d; border-radius:8px; padding:4px 12px; font-size:0.85rem; font-weight:600; }
.badge-red    { background:#7f1d1d; color:#fca5a5; border-radius:8px; padding:4px 12px; font-size:0.85rem; font-weight:600; }

/* Chat */
.chat-user {
    background: linear-gradient(135deg,#6366f1,#8b5cf6);
    border-radius:16px 16px 4px 16px;
    padding:12px 16px;
    margin:8px 0;
    margin-left:20%;
    color:white;
}
.chat-assistant {
    background:rgba(30,27,75,0.8);
    border:1px solid rgba(99,102,241,0.3);
    border-radius:16px 16px 16px 4px;
    padding:12px 16px;
    margin:8px 0;
    margin-right:20%;
    color:#e2e8f0;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 24px;
    font-weight: 600;
    transition: opacity 0.2s;
}
.stButton > button:hover { opacity: 0.85; }

/* Progress bar override */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #6366f1, #a78bfa);
}

/* Expander */
.streamlit-expanderHeader {
    background: rgba(99,102,241,0.1) !important;
    border-radius: 10px !important;
    color: #a78bfa !important;
    font-weight: 600 !important;
}

/* Text area */
.stTextArea textarea {
    background: rgba(15,23,42,0.8) !important;
    color: #e2e8f0 !important;
    border: 1px solid rgba(99,102,241,0.4) !important;
    border-radius: 10px !important;
}

h1,h2,h3 { color: #e2e8f0; }
p, li     { color: #cbd5e1; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Session State Init
# ─────────────────────────────────────────────
if "base_text" not in st.session_state:
    st.session_state.base_text = ""
if "paper_title" not in st.session_state:
    st.session_state.paper_title = ""
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ─────────────────────────────────────────────
# Sidebar — Upload
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 12px 0 8px;">
        <span style="font-size:2.5rem;">🔬</span>
        <h2 style="margin:4px 0; background:linear-gradient(135deg,#6366f1,#a78bfa);
                   -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
            Review2Research
        </h2>
        <p style="color:#64748b; font-size:0.8rem; margin:0;">AI-Powered Paper Analyst</p>
    </div>
    <hr style="border-color:rgba(99,102,241,0.3); margin:12px 0;">
    """, unsafe_allow_html=True)

    st.markdown("### 📄 Base Paper")
    uploaded_base = st.file_uploader("Upload your main PDF", type=["pdf"], key="base_pdf")

    if uploaded_base:
        with st.spinner("Extracting text…"):
            from modules.extractor import extract_text_from_pdf
            uploaded_base.seek(0)
            _text = extract_text_from_pdf(uploaded_base)
            if _text and not _text.startswith("[Error"):
                st.session_state.base_text = _text
                from utils.helpers import extract_paper_title
                st.session_state.paper_title = extract_paper_title(_text)
                st.success(f"✅ Extracted {len(_text.split())} words")
            else:
                st.error(_text)

    if st.session_state.base_text:
        st.markdown(f"""
        <div style="background:rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.4);
                    border-radius:10px; padding:10px; margin-top:8px;">
            <p style="margin:0; color:#6ee7b7; font-size:0.8rem; font-weight:600;">📌 Loaded Paper</p>
            <p style="margin:4px 0 0; color:#a7f3d0; font-size:0.75rem;">
                {st.session_state.paper_title[:55]}
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🗑️ Clear Paper"):
            st.session_state.base_text = ""
            st.session_state.paper_title = ""
            st.session_state.chat_history = []
            st.rerun()

    st.markdown("<hr style='border-color:rgba(99,102,241,0.3);'>", unsafe_allow_html=True)
    st.markdown("""
    <div style="color:#64748b; font-size:0.75rem; text-align:center;">
        Powered by Claude API · HuggingFace · spaCy
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Hero Header
# ─────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding:24px 0 8px;">
    <h1 style="font-size:2.8rem; margin:0; background:linear-gradient(135deg,#6366f1,#a78bfa,#f472b6);
               -webkit-background-clip:text; -webkit-text-fill-color:transparent; font-weight:800;">
        Review2Research 🔬
    </h1>
    <p style="color:#94a3b8; font-size:1.05rem; margin:8px 0 0;">
        Transform any research paper into deep insights instantly
    </p>
</div>
""", unsafe_allow_html=True)

if not st.session_state.base_text:
    st.markdown("""
    <div style="background:rgba(99,102,241,0.1); border:1px solid rgba(99,102,241,0.3);
                border-radius:16px; padding:32px; text-align:center; margin:24px 0;">
        <span style="font-size:3rem;">📂</span>
        <h3 style="color:#a78bfa; margin:12px 0 8px;">Upload a Paper to Begin</h3>
        <p style="color:#64748b; margin:0;">Use the sidebar to upload your research PDF and unlock all 7 analysis tabs.</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# Convenience alias
text = st.session_state.base_text

# ─────────────────────────────────────────────
# 7 Tabs
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "📊 Paper Analysis",
    "🔗 Reference Checker",
    "🔬 Deep Extraction",
    "🌍 Summaries",
    "🕳️ Research Gaps",
    "📝 IEEE Assistant",
    "💬 Ask the Paper",
])

# ══════════════════════════════════════════════
# TAB 1 — Paper Analysis
# ══════════════════════════════════════════════
with tab1:
    st.markdown("## 📊 Paper Analysis")
    st.markdown("---")
    from modules.quality_checker import (
        calculate_quality_score, calculate_complexity_score, calculate_citation_score,
    )
    from utils.helpers import score_to_color
    import plotly.graph_objects as go

    with st.spinner("Analysing paper…"):
        q_score, q_bd = calculate_quality_score(text)
        c_score, c_bd = calculate_complexity_score(text)
        ci_score, ci_bd = calculate_citation_score(text)

    col1, col2, col3 = st.columns(3)
    score_data = [
        (col1, "⭐", "Quality Score",       q_score,  q_bd,  "#6366f1"),
        (col2, "🧠", "Complexity Score",    c_score,  c_bd,  "#8b5cf6"),
        (col3, "📌", "Citation Worthiness", ci_score, ci_bd, "#a78bfa"),
    ]
    for col, emoji, label, score, bd, color in score_data:
        with col:
            st.markdown(f"""
            <div class="metric-card" style="text-align:center;">
                <div style="font-size:2rem;">{emoji}</div>
                <div class="score-header" style="color:{color}; font-size:2.5rem; font-weight:800;">{score:.1f}</div>
                <div style="font-size:0.7rem; color:#94a3b8; margin-top:-4px;">/ 10</div>
                <div style="font-weight:600; color:#e2e8f0; margin:6px 0;">{label}</div>
                <div style="background:rgba(0,0,0,0.3); border-radius:8px; height:6px; margin:8px 0;">
                    <div style="width:{score*10:.0f}%; height:100%; border-radius:8px; background:{color};"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            with st.expander("View breakdown"):
                max_vals = {"Quality Score": 2.0, "Complexity Score": 3.0, "Citation Worthiness": 3.0}
                for k, v in bd.items():
                    st.markdown(f"**{k}**: {v:.2f}")
                    st.progress(min(v / max(list(bd.values()) or [1]), 1.0))

    st.markdown("<br>", unsafe_allow_html=True)
    fig = go.Figure(go.Bar(
        x=["Quality", "Complexity", "Citation"],
        y=[q_score, c_score, ci_score],
        marker_color=["#6366f1", "#8b5cf6", "#a78bfa"],
        text=[f"{s:.1f}/10" for s in [q_score, c_score, ci_score]],
        textposition="outside",
    ))
    fig.update_layout(
        paper_bgcolor="#0f172a", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        yaxis=dict(range=[0, 11], gridcolor="rgba(99,102,241,0.2)"),
        xaxis=dict(gridcolor="rgba(0,0,0,0)"),
        height=300, margin=dict(t=20, b=20),
    )
    st.plotly_chart(fig, use_container_width=True)

# ══════════════════════════════════════════════
# TAB 2 — Reference Checker
# ══════════════════════════════════════════════
with tab2:
    st.markdown("## 🔗 Reference Checker")
    st.markdown("Upload up to 5 reference PDFs to compare cosine similarity against your base paper.")
    st.markdown("---")
    ref_files = st.file_uploader(
        "Upload Reference PDFs (max 5)", type=["pdf"],
        accept_multiple_files=True, key="ref_pdfs"
    )
    if ref_files:
        import pandas as pd
        import plotly.graph_objects as go
        from modules.extractor import extract_text_from_pdf
        from modules.relevance import calculate_relevance, get_relevance_badge
        from modules.methodology import extract_methodology

        ref_files = ref_files[:5]
        rows = []
        for rf in ref_files:
            with st.spinner(f"Analysing {rf.name}…"):
                rf.seek(0)
                ref_text = extract_text_from_pdf(rf)
                sim = calculate_relevance(text, ref_text)
                badge = get_relevance_badge(sim)
                meth = extract_methodology(ref_text)
                rows.append({
                    "📄 Reference": rf.name,
                    "Similarity %": sim,
                    "Relevance": badge,
                    "Datasets": ", ".join(meth["datasets"][:2]),
                    "Models": ", ".join(meth["models"][:2]),
                    "Metrics": ", ".join(meth["metrics"][:2]),
                })

        st.dataframe(pd.DataFrame(rows), use_container_width=True)

        fig2 = go.Figure(go.Bar(
            x=[r["📄 Reference"] for r in rows],
            y=[r["Similarity %"] for r in rows],
            marker_color=["#10b981" if r["Similarity %"] >= 70
                          else "#f59e0b" if r["Similarity %"] >= 40
                          else "#ef4444" for r in rows],
            text=[f"{r['Similarity %']:.1f}%" for r in rows],
            textposition="outside",
        ))
        fig2.update_layout(
            paper_bgcolor="#0f172a", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white"),
            yaxis=dict(range=[0, 105], gridcolor="rgba(99,102,241,0.2)"),
            height=300, margin=dict(t=20, b=20),
        )
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("⬆️ Upload 1–5 reference PDFs above to begin comparison.")

# ══════════════════════════════════════════════
# TAB 3 — Deep Extraction
# ══════════════════════════════════════════════
with tab3:
    st.markdown("## 🔬 Deep Extraction")
    st.markdown("---")
    sub1, sub2, sub3 = st.tabs(["🧬 Methodology", "🗺️ Mind Map", "☁️ Word Cloud"])

    with sub1:
        from modules.methodology import extract_methodology
        with st.spinner("Extracting methodology…"):
            meth = extract_methodology(text)
        c1, c2, c3 = st.columns(3)
        for col, emoji, label, items in [
            (c1, "💾", "Datasets",  meth["datasets"]),
            (c2, "🤖", "Models",    meth["models"]),
            (c3, "📏", "Metrics",   meth["metrics"]),
        ]:
            with col:
                items_html = "".join(
                    f'<div style="background:rgba(99,102,241,0.15);border-radius:8px;'
                    f'padding:6px 10px;margin:4px 0;color:#e2e8f0;font-size:0.85rem;">• {i}</div>'
                    for i in items
                )
                st.markdown(f"""
                <div class="metric-card">
                    <div style="font-size:1.5rem; margin-bottom:8px;">{emoji}</div>
                    <h4 style="color:#a78bfa; margin:0 0 12px;">{label}</h4>
                    {items_html}
                </div>
                """, unsafe_allow_html=True)
        if meth.get("metric_values"):
            st.markdown("### 🎯 Detected Metric Values")
            cols = st.columns(len(meth["metric_values"]))
            for i, mv in enumerate(meth["metric_values"]):
                cols[i].metric("Result", mv)

    with sub2:
        from modules.mindmap import build_mind_map
        with st.spinner("Building mind map…"):
            fig_mm = build_mind_map(text, st.session_state.paper_title)
        st.plotly_chart(fig_mm, use_container_width=True)

    with sub3:
        from modules.complexity import generate_wordcloud
        with st.spinner("Generating word cloud…"):
            wc_bytes = generate_wordcloud(text)
        st.image(wc_bytes, use_column_width=True, caption="Keyword Word Cloud")

# ══════════════════════════════════════════════
# TAB 4 — Summaries
# ══════════════════════════════════════════════
with tab4:
    st.markdown("## 🌍 Summaries")
    st.markdown("---")
    lang_tab1, lang_tab2 = st.tabs(["🇬🇧 English Summary", "🌐 Multilingual"])

    with lang_tab1:
        if st.button("✨ Generate English Summary", key="eng_sum"):
            from modules.summarizer import generate_summary
            with st.spinner("Generating summary with Claude…"):
                st.session_state["eng_summary"] = generate_summary(text)
        if "eng_summary" in st.session_state:
            st.markdown(f"""
            <div class="metric-card">
                <h4 style="color:#a78bfa; margin-bottom:12px;">📝 English Summary</h4>
                <p style="line-height:1.9; color:#e2e8f0;">{st.session_state['eng_summary']}</p>
            </div>
            """, unsafe_allow_html=True)

    with lang_tab2:
        from modules.multilingual import get_supported_languages, translate_to_language
        lang_emoji = {"Hinglish": "🇮🇳", "Hindi": "🇮🇳", "Marathi": "🇮🇳", "Spanish": "🇪🇸"}
        lang = st.selectbox("Select Language", get_supported_languages(), key="lang_sel")
        if st.button(f"{lang_emoji.get(lang,'🌐')} Generate {lang} Summary", key="multi_sum"):
            with st.spinner(f"Translating to {lang}…"):
                st.session_state[f"sum_{lang}"] = translate_to_language(text, lang)
        if f"sum_{lang}" in st.session_state:
            st.markdown(f"""
            <div class="metric-card">
                <h4 style="color:#a78bfa; margin-bottom:12px;">
                    {lang_emoji.get(lang,'🌐')} {lang} Summary
                </h4>
                <p style="line-height:1.9; color:#e2e8f0; font-size:1rem;">
                    {st.session_state[f"sum_{lang}"]}
                </p>
            </div>
            """, unsafe_allow_html=True)

# ══════════════════════════════════════════════
# TAB 5 — Research Gaps
# ══════════════════════════════════════════════
with tab5:
    st.markdown("## 🕳️ Research Gap & Novelty")
    st.markdown("---")
    if st.button("🔍 Analyse Research Gaps", key="gap_btn"):
        from modules.gap_finder import find_research_gaps
        with st.spinner("Identifying gaps with Claude…"):
            st.session_state["gaps"] = find_research_gaps(text)

    if "gaps" in st.session_state:
        g = st.session_state["gaps"]
        g1, g2, g3 = st.columns(3)
        for col, emoji, title, color, key_ in [
            (g1, "🕳️", "Research Gaps",  "#ef4444", "gaps"),
            (g2, "💡", "Novelty Angles", "#f59e0b", "novelty_suggestions"),
            (g3, "🚀", "Future Work",    "#10b981", "future_work"),
        ]:
            with col:
                items = g.get(key_, [])
                items_html = "".join(
                    f'<div style="background:rgba(0,0,0,0.3);border-left:3px solid {color};'
                    f'border-radius:0 8px 8px 0;padding:8px 12px;margin:6px 0;'
                    f'color:#e2e8f0;font-size:0.85rem;">{i}</div>' for i in items
                ) if items else '<p style="color:#64748b;">No items found.</p>'
                st.markdown(f"""
                <div class="metric-card" style="border-color:{color}40;">
                    <div style="font-size:1.5rem;">{emoji}</div>
                    <h4 style="color:{color}; margin:8px 0 12px;">{title}</h4>
                    {items_html}
                </div>
                """, unsafe_allow_html=True)
    else:
        st.info("Click the button above to analyse research gaps using Claude AI.")

# ══════════════════════════════════════════════
# TAB 6 — IEEE Writing Assistant
# ══════════════════════════════════════════════
with tab6:
    st.markdown("## 📝 IEEE Writing Assistant")
    st.markdown("---")
    ieee1, ieee2, ieee3 = st.tabs(["📄 Abstract Generator", "🗂️ Section Outline", "📊 Word Count"])

    with ieee1:
        if st.button("⚡ Generate IEEE Abstract", key="ieee_abs"):
            from modules.ieee_generator import generate_ieee_abstract
            with st.spinner("Generating IEEE abstract…"):
                st.session_state["ieee_abstract"] = generate_ieee_abstract(text)
        if "ieee_abstract" in st.session_state:
            st.markdown(f"""
            <div class="metric-card">
                <h4 style="color:#a78bfa; margin-bottom:12px;">📄 IEEE Abstract</h4>
                <p style="line-height:1.9; color:#e2e8f0; font-size:0.95rem; text-align:justify;">
                    {st.session_state['ieee_abstract']}
                </p>
            </div>
            """, unsafe_allow_html=True)
            st.download_button("📥 Download", data=st.session_state["ieee_abstract"],
                               file_name="ieee_abstract.txt", mime="text/plain")

    with ieee2:
        if st.button("🗂️ Generate Section Outline", key="ieee_out"):
            from modules.ieee_generator import generate_section_outline
            with st.spinner("Generating outline…"):
                st.session_state["ieee_outline"] = generate_section_outline(text)
        if "ieee_outline" in st.session_state:
            st.markdown(st.session_state["ieee_outline"])

    with ieee3:
        from modules.ieee_generator import check_word_count
        stats = check_word_count(text)
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("📝 Words", f"{stats['word_count']:,}")
        c2.metric("💬 Sentences", f"{stats['sentence_count']:,}")
        c3.metric("📄 Est. Pages", f"{stats['estimated_pages']}")
        c4.metric("📏 Avg Sentence", f"{stats['avg_sentence_length']} words")
        color = "#10b981" if stats["ieee_compliant"] else "#ef4444"
        label = "✅ IEEE Compliant" if stats["ieee_compliant"] else "⚠️ Outside IEEE Range"
        st.markdown(f"""
        <div class="metric-card" style="border-color:{color}40; text-align:center; margin-top:16px;">
            <h3 style="color:{color}; margin:0;">{label}</h3>
            <p style="color:#94a3b8; margin:4px 0 0;">{stats['ieee_recommendation']}</p>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════
# TAB 7 — Ask the Paper
# ══════════════════════════════════════════════
with tab7:
    st.markdown("## 💬 Ask the Paper")
    st.markdown("Chat with your research paper using Claude AI.")
    st.markdown("---")
    from modules.qa_chatbot import answer_question, get_starter_questions

    st.markdown("#### 💡 Suggested Questions")
    starter_qs = get_starter_questions()
    sq_cols = st.columns(2)
    for i, q in enumerate(starter_qs[:4]):
        with sq_cols[i % 2]:
            if st.button(f"🔹 {q}", key=f"starter_{i}"):
                st.session_state.chat_history.append({"role": "user", "content": q})
                with st.spinner("Thinking…"):
                    ans = answer_question(text, q, st.session_state.chat_history[:-1])
                st.session_state.chat_history.append({"role": "assistant", "content": ans})

    st.markdown("---")

    if st.session_state.chat_history:
        st.markdown("#### 🗨️ Conversation")
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.markdown(f'<div class="chat-user">🧑 {msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-assistant">🤖 {msg["content"]}</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    with st.form("chat_form", clear_on_submit=True):
        user_input = st.text_input(
            "Ask anything about this paper…",
            placeholder="e.g. What model was used?",
            label_visibility="collapsed"
        )
        c_send, c_clear = st.columns([4, 1])
        submitted = c_send.form_submit_button("Send 🚀")
        cleared   = c_clear.form_submit_button("Clear 🗑️")

    if cleared:
        st.session_state.chat_history = []
        st.rerun()

    if submitted and user_input.strip():
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.spinner("Thinking…"):
            ans = answer_question(text, user_input, st.session_state.chat_history[:-1])
        st.session_state.chat_history.append({"role": "assistant", "content": ans})
        st.rerun()
