import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchAI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:ital,wght@0,300;0,400;1,300&display=swap');

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'DM Mono', monospace;
    background-color: #0a0a0f;
    color: #e8e4d9;
}

.stApp {
    background: #0a0a0f;
}

/* ── Hide default streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2.5rem 3rem 4rem; max-width: 1100px; }

/* ── Hero header ── */
.hero {
    border-left: 3px solid #c8f060;
    padding: 0.4rem 0 0.4rem 1.4rem;
    margin-bottom: 2.8rem;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 3rem;
    letter-spacing: -0.03em;
    color: #f0ebe0;
    margin: 0 0 0.15rem;
    line-height: 1.05;
}
.hero p {
    font-family: 'DM Mono', monospace;
    font-size: 0.78rem;
    color: #7a7a6e;
    margin: 0;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

/* ── Input box ── */
.stTextInput > div > div > input {
    background: #13131a !important;
    border: 1px solid #2a2a38 !important;
    border-radius: 4px !important;
    color: #e8e4d9 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.92rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s;
}
.stTextInput > div > div > input:focus {
    border-color: #c8f060 !important;
    box-shadow: 0 0 0 2px rgba(200, 240, 96, 0.08) !important;
}
.stTextInput label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    color: #7a7a6e !important;
}

/* ── Run button ── */
.stButton > button {
    background: #c8f060 !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 4px !important;
    padding: 0.65rem 2rem !important;
    cursor: pointer !important;
    transition: opacity 0.15s, transform 0.1s !important;
}
.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* ── Step cards ── */
.step-card {
    background: #13131a;
    border: 1px solid #1e1e2a;
    border-radius: 6px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1.2rem;
    position: relative;
    overflow: hidden;
}
.step-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
    background: #2a2a38;
}
.step-card.active::before  { background: #c8f060; }
.step-card.done::before    { background: #4a9060; }
.step-card.error::before   { background: #c05050; }

.step-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #7a7a6e;
    margin-bottom: 0.3rem;
}
.step-label.active { color: #c8f060; }
.step-label.done   { color: #6ab87a; }

.step-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.05rem;
    color: #f0ebe0;
    margin-bottom: 0;
}

/* ── Expandable result content ── */
.result-block {
    background: #0d0d14;
    border: 1px solid #1e1e2a;
    border-radius: 4px;
    padding: 1rem 1.2rem;
    margin-top: 0.9rem;
    font-size: 0.82rem;
    line-height: 1.75;
    color: #b8b4a8;
    max-height: 320px;
    overflow-y: auto;
    white-space: pre-wrap;
    word-break: break-word;
}

/* ── Final report section ── */
.report-header {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 1.5rem;
    color: #f0ebe0;
    margin: 2.4rem 0 0.6rem;
    letter-spacing: -0.02em;
}
.report-box {
    background: #13131a;
    border: 1px solid #2a2a38;
    border-radius: 6px;
    padding: 1.8rem 2rem;
    font-size: 0.88rem;
    line-height: 1.85;
    color: #d0ccc0;
}

/* ── Feedback / critic section ── */
.critic-header {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.1rem;
    color: #c8f060;
    margin: 1.8rem 0 0.5rem;
    letter-spacing: -0.01em;
}
.critic-box {
    background: #0f1a0a;
    border: 1px solid #2a3a1e;
    border-radius: 6px;
    padding: 1.2rem 1.6rem;
    font-size: 0.83rem;
    line-height: 1.75;
    color: #a8c8a0;
}

/* ── Spinner override ── */
.stSpinner > div { border-top-color: #c8f060 !important; }

/* ── Divider ── */
hr { border-color: #1e1e2a !important; margin: 1.8rem 0 !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: #0a0a0f; }
::-webkit-scrollbar-thumb { background: #2a2a38; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #3a3a4e; }
</style>
""", unsafe_allow_html=True)


# ── Hero ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>ResearchAI</h1>
    <p>Multi-agent · Search → Scrape → Write → Critique</p>
</div>
""", unsafe_allow_html=True)


# ── Input row ─────────────────────────────────────────────────────────────────
col_input, col_btn = st.columns([5, 1], gap="medium")

with col_input:
    topic = st.text_input(
        "Research topic",
        placeholder="e.g.  Quantum computing breakthroughs 2025",
        label_visibility="visible",
    )

with col_btn:
    st.markdown("<div style='height:1.82rem'></div>", unsafe_allow_html=True)
    run = st.button("Run →", use_container_width=True)


# ── Pipeline execution ─────────────────────────────────────────────────────────
STEPS = [
    ("01", "Search Agent",   "Fetching recent, reliable information from the web"),
    ("02", "Reader Agent",   "Scraping the most relevant URL for deeper content"),
    ("03", "Writer Chain",   "Drafting a structured research report"),
    ("04", "Critic Chain",   "Reviewing and scoring the draft report"),
]

def render_step(num, title, desc, status="idle", content=None):
    css_cls = {"idle": "", "active": "active", "done": "done", "error": "error"}.get(status, "")
    label_cls = {"active": "active", "done": "done"}.get(status, "")
    icon = {"idle": "○", "active": "◉", "done": "●", "error": "✕"}.get(status, "○")

    inner = f"""
    <div class="step-card {css_cls}">
        <div class="step-label {label_cls}">{icon} &nbsp; step {num}</div>
        <div class="step-title">{title} <span style="font-family:'DM Mono',monospace;font-weight:400;font-size:0.78rem;color:#7a7a6e;margin-left:0.6rem">{desc}</span></div>
    </div>
    """
    return inner


if run:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
        st.stop()

    # ── Placeholders for live step rendering ──
    step_placeholders = [st.empty() for _ in STEPS]
    result_placeholders = [st.empty() for _ in STEPS]
    report_ph = st.empty()
    critic_ph = st.empty()

    # Render all steps as idle first
    for i, (num, title, desc) in enumerate(STEPS):
        step_placeholders[i].markdown(render_step(num, title, desc, "idle"), unsafe_allow_html=True)

    results = {}

    try:
        # ── Step 1: Search ──────────────────────────────────────────────────
        step_placeholders[0].markdown(render_step(*STEPS[0], "active"), unsafe_allow_html=True)
        with st.spinner(""):
            from agents import build_search_agent
            search_agent = build_search_agent()
            search_result = search_agent.invoke({
                "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
            })
        results["search_results"] = search_result["messages"][-1].content
        step_placeholders[0].markdown(render_step(*STEPS[0], "done"), unsafe_allow_html=True)
        result_placeholders[0].markdown(
            f'<div class="result-block">{results["search_results"]}</div>', unsafe_allow_html=True
        )

        # ── Step 2: Reader ──────────────────────────────────────────────────
        step_placeholders[1].markdown(render_step(*STEPS[1], "active"), unsafe_allow_html=True)
        with st.spinner(""):
            from agents import build_reader_agent
            reader_agent = build_reader_agent()
            reader_result = reader_agent.invoke({
                "messages": [("user",
                    f"Based on the following search results about '{topic}', "
                    f"pick the most relevant URL and scrape it for deeper content.\n\n"
                    f"Search Results:\n{results['search_results'][:800]}"
                )]
            })
        results["scraped_content"] = reader_result["messages"][-1].content
        step_placeholders[1].markdown(render_step(*STEPS[1], "done"), unsafe_allow_html=True)
        result_placeholders[1].markdown(
            f'<div class="result-block">{results["scraped_content"]}</div>', unsafe_allow_html=True
        )

        # ── Step 3: Writer ──────────────────────────────────────────────────
        step_placeholders[2].markdown(render_step(*STEPS[2], "active"), unsafe_allow_html=True)
        with st.spinner(""):
            from agents import writer_chain
            research_combined = (
                f"SEARCH RESULTS:\n{results['search_results']}\n\n"
                f"DETAILED SCRAPED CONTENT:\n{results['scraped_content']}"
            )
            results["report"] = writer_chain.invoke({
                "topic": topic,
                "research": research_combined,
            })
        step_placeholders[2].markdown(render_step(*STEPS[2], "done"), unsafe_allow_html=True)

        # ── Step 4: Critic ──────────────────────────────────────────────────
        step_placeholders[3].markdown(render_step(*STEPS[3], "active"), unsafe_allow_html=True)
        with st.spinner(""):
            from agents import critic_chain
            results["feedback"] = critic_chain.invoke({"report": results["report"]})
        step_placeholders[3].markdown(render_step(*STEPS[3], "done"), unsafe_allow_html=True)

        # ── Final report ────────────────────────────────────────────────────
        report_ph.markdown(f"""
<div class="report-header">📄 Final Report</div>
<div class="report-box">{results['report']}</div>
<div class="critic-header">🔍 Critic Feedback</div>
<div class="critic-box">{results['feedback']}</div>
""", unsafe_allow_html=True)

        # ── Download buttons ────────────────────────────────────────────────
        st.markdown("<hr>", unsafe_allow_html=True)
        dl_col1, dl_col2, _ = st.columns([2, 2, 6])
        with dl_col1:
            st.download_button(
                label="⬇ Download Report",
                data=results["report"],
                file_name=f"report_{topic[:30].replace(' ', '_')}.txt",
                mime="text/plain",
            )
        with dl_col2:
            full_output = (
                f"TOPIC: {topic}\n\n"
                f"{'='*60}\nSEARCH RESULTS\n{'='*60}\n{results['search_results']}\n\n"
                f"{'='*60}\nSCRAPED CONTENT\n{'='*60}\n{results['scraped_content']}\n\n"
                f"{'='*60}\nFINAL REPORT\n{'='*60}\n{results['report']}\n\n"
                f"{'='*60}\nCRITIC FEEDBACK\n{'='*60}\n{results['feedback']}"
            )
            st.download_button(
                label="⬇ Full Output",
                data=full_output,
                file_name=f"full_research_{topic[:30].replace(' ', '_')}.txt",
                mime="text/plain",
            )

    except Exception as e:
        # Mark the currently-active step as errored
        for i, (num, title, desc) in enumerate(STEPS):
            ph = step_placeholders[i]
            # Find which step was active (render_step was last called with "active")
            # Simple heuristic: error the first step that has no result yet
            if f"step_{i}" not in results:
                ph.markdown(render_step(num, title, desc, "error"), unsafe_allow_html=True)
                break

        st.error(f"**Pipeline error:** {e}")


# ── Idle state hint ────────────────────────────────────────────────────────────
else:
    st.markdown("""
<div style="margin-top:1.2rem;display:flex;gap:2.5rem;flex-wrap:wrap">
""", unsafe_allow_html=True)

    for num, title, desc in STEPS:
        st.markdown(render_step(num, title, desc, "idle"), unsafe_allow_html=True)