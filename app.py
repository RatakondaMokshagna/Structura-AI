import streamlit as st
import time
import matplotlib.pyplot as plt

from app.parser import extract_text_from_pdf
from app.extractor import extract_structure
from app.evaluator import compute_confidence
from app.intelligence import (
    compute_sophistication_score,
    classify_research,
    detect_risks,
    estimate_impact,
    generate_executive_brief
)

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------

st.set_page_config(page_title="StructuraAI", layout="wide")

# -------------------------------------------------
# CLEAN DARK STYLING
# -------------------------------------------------

st.markdown("""
<style>
body {
    background-color: #0b0f19;
    color: #e5e7eb;
}

.section {
    background-color: #111827;
    padding: 24px;
    border-radius: 14px;
    margin-bottom: 24px;
}

.label {
    font-size: 12px;
    color: #9ca3af;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 8px;
}

.content {
    font-size: 15px;
    line-height: 1.6;
}

hr {
    border: none;
    height: 1px;
    background: #1f2937;
    margin: 30px 0;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# HEADER
# -------------------------------------------------

st.title("StructuraAI")
st.caption("Research Evaluation Engine")

st.markdown("<hr>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload Research Paper (PDF)", type=["pdf"])

if uploaded_file:

    with st.spinner("Processing document..."):

        start_time = time.time()
        text = extract_text_from_pdf(uploaded_file)
        structured_data = extract_structure(text)
        elapsed = round(time.time() - start_time, 2)

    confidence = compute_confidence(structured_data)
    sophistication_score, breakdown = compute_sophistication_score(structured_data)
    research_type, learning_type = classify_research(structured_data)

    # -------------------------------------------------
    # READINESS SCORE
    # -------------------------------------------------

    readiness_scores = {
        "Dataset": structured_data["dataset"].lower() != "not clearly mentioned",
        "Metrics": structured_data["evaluation_metrics"].lower() != "not clearly mentioned",
        "Quantitative Results": any(char.isdigit() for char in structured_data["key_results"]),
        "Limitations": structured_data["limitations"].lower() != "not clearly mentioned",
        "Contribution": structured_data["contribution"].lower() != "not clearly mentioned",
    }

    readiness_score = sum(readiness_scores.values())
    risks = detect_risks(structured_data, breakdown)
    impact = estimate_impact(sophistication_score, readiness_score)
    executive_brief = generate_executive_brief(structured_data)

    # -------------------------------------------------
    # TOP METRICS ROW
    # -------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Confidence", f"{confidence}%")
    col2.metric("Sophistication", f"{sophistication_score}%")
    col3.metric("Readiness", f"{readiness_score}/5")
    col4.metric("Impact Potential", impact)

    st.markdown("<hr>", unsafe_allow_html=True)

    # -------------------------------------------------
    # CLASSIFICATION
    # -------------------------------------------------

    colA, colB = st.columns(2)

    colA.markdown(f"""
    <div class="section">
        <div class="label">Research Type</div>
        <div class="content">{research_type}</div>
    </div>
    """, unsafe_allow_html=True)

    colB.markdown(f"""
    <div class="section">
        <div class="label">Learning Type</div>
        <div class="content">{learning_type}</div>
    </div>
    """, unsafe_allow_html=True)

    # -------------------------------------------------
    # GRID ROW 1
    # -------------------------------------------------

    def card(title, content):
        return f"""
        <div class="section">
            <div class="label">{title}</div>
            <div class="content">{content}</div>
        </div>
        """

    col1, col2, col3 = st.columns(3)
    col1.markdown(card("Title", structured_data["title"]), unsafe_allow_html=True)
    col2.markdown(card("Dataset", structured_data["dataset"]), unsafe_allow_html=True)
    col3.markdown(card("Evaluation Metrics", structured_data["evaluation_metrics"]), unsafe_allow_html=True)

    # -------------------------------------------------
    # GRID ROW 2
    # -------------------------------------------------

    col4, col5 = st.columns(2)
    col4.markdown(card("Problem Statement", structured_data["problem_statement"]), unsafe_allow_html=True)
    col5.markdown(card("Research Gap", structured_data["research_gap"]), unsafe_allow_html=True)

    # -------------------------------------------------
    # GRID ROW 3
    # -------------------------------------------------

    col6, col7 = st.columns(2)
    col6.markdown(card("Methodology", structured_data["methodology"]), unsafe_allow_html=True)
    col7.markdown(card("Key Results", structured_data["key_results"]), unsafe_allow_html=True)

    # -------------------------------------------------
    # GRID ROW 4
    # -------------------------------------------------

    col8, col9 = st.columns(2)
    col8.markdown(card("Limitations", structured_data["limitations"]), unsafe_allow_html=True)
    col9.markdown(card("Contribution", structured_data["contribution"]), unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # -------------------------------------------------
    # METHODOLOGY VISUALIZATION (SMALLER PLOT)
    # -------------------------------------------------

    st.subheader("Methodological Composition")

    labels = ["Models", "Metrics", "Novelty"]
    values = [
        breakdown["model_count"],
        breakdown["metric_count"],
        breakdown["novelty_signals"]
    ]

    fig, ax = plt.subplots(figsize=(4, 3))
    ax.bar(labels, values)

    ax.set_title("Methodological Composition", fontsize=10)
    ax.tick_params(axis='x', labelsize=9)
    ax.tick_params(axis='y', labelsize=9)

    plt.tight_layout()

    st.pyplot(fig, use_container_width=False)

    st.markdown("<hr>", unsafe_allow_html=True)

    # -------------------------------------------------
    # RISK ANALYSIS
    # -------------------------------------------------

    st.subheader("Risk & Weakness Analysis")

    if risks:
        for r in risks:
            st.write(f"- {r}")
    else:
        st.write("No major structural risks detected.")

    st.markdown("<hr>", unsafe_allow_html=True)

    # -------------------------------------------------
    # EXECUTIVE BRIEF
    # -------------------------------------------------

    st.subheader("Executive Research Brief")
    st.markdown(f"""
    <div class="section">
        <div class="content">{executive_brief}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # -------------------------------------------------
    # DIAGNOSTICS
    # -------------------------------------------------

    st.subheader("Diagnostics")
    st.write("Model Used: llama-3.1-8b-instant")
    st.write(f"Tokens Processed: {len(text) // 4}")
    st.write(f"Processing Time: {elapsed} seconds")

    with st.expander("Raw JSON Output"):
        st.json(structured_data)