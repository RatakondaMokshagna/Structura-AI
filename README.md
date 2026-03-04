# StructuraAI — Research Evaluation Engine

**StructuraAI** is an AI-powered research paper analysis tool built with Streamlit. It takes any academic PDF, extracts structured information using a large language model, and returns a comprehensive evaluation covering methodology, results, risk factors, and impact potential — all within seconds.

---

## Team

| Name | Role |
|------|------|
| Kundan Ratakonda | Developer |
| Mokshagna Ratakonda | Developer |

---

## Live Demo

Access the live application here: [https://structura-ai.streamlit.app](https://structura-ai.streamlit.app)

No installation or login is required. Simply open the link in any browser and upload a research paper PDF to get started.

---

## How to Use the Tool

Follow these steps to analyze a research paper using StructuraAI:

**Step 1 — Open the application**

Navigate to [https://structura-ai.streamlit.app](https://structura-ai.streamlit.app) in your browser.

**Step 2 — Upload your paper**

Click the "Browse files" button or drag and drop a PDF file into the upload area. The file must be in PDF format and under 200 MB. For best results, use a well-formatted academic paper with clearly defined sections such as Abstract, Methodology, Results, and Conclusion.

**Step 3 — Wait for processing**

Once uploaded, the tool automatically extracts the full text, sends it to the AI model, and computes all scores and analysis. This typically takes 1 to 3 seconds depending on paper length.

**Step 4 — Review the top-level scores**

The four metric cards at the top of the dashboard give you an immediate summary of the paper's quality: Confidence, Sophistication, Readiness, and Impact Potential. These are explained in detail in the Feature Explanations section below.

**Step 5 — Explore the extracted fields**

Scroll down to review the nine structured fields the AI extracted from your paper: Title, Dataset, Evaluation Metrics, Problem Statement, Research Gap, Methodology, Key Results, Limitations, and Contribution. Any field the model could not find will display "Not Clearly Mentioned."

**Step 6 — Analyze the Methodological Composition chart**

The bar chart shows how many distinct ML models, evaluation metrics, and novelty signals were detected in the paper. Higher bars indicate a more technically rigorous study.

**Step 7 — Check the Risk and Weakness Analysis**

This section lists specific structural weaknesses detected in the paper, such as using only one model, missing quantitative results, or not discussing limitations. Each flag is a concrete gap that may affect the paper's credibility.

**Step 8 — Read the Executive Research Brief**

The brief is a plain-language summary of what the paper is about, what it does, what it found, and what it contributes. It is useful for quickly communicating the paper's value to a non-technical audience.

**Step 9 — Review Diagnostics and Raw JSON**

The Diagnostics section shows the model used, total tokens processed, and processing time. Expand the "Raw JSON Output" section to see the raw structured data returned by the LLM, which can be used for downstream processing or logging.

---

## Feature Explanations

### Confidence Score

The Confidence score is a percentage that reflects how completely the AI was able to extract information from the paper. It is calculated by dividing the number of successfully filled fields by the total number of fields (nine). A score of 100% means every field — title, dataset, methodology, results, and so on — was clearly present and extracted. A lower score means the paper was either poorly structured, missing key sections, or the text was not machine-readable (e.g., scanned images inside the PDF).

A Confidence score below 60% suggests the paper may lack standard academic structure, or the PDF quality is poor.

### Sophistication Score

The Sophistication score measures the technical depth and rigor of the research methodology. It is a composite score computed from four signals:

- **Model count** — how many distinct ML models (e.g., Random Forest, LSTM, XGBoost) are referenced in the methodology. Each additional model adds points, indicating a more thorough comparative study.
- **Metric count** — how many evaluation metrics (e.g., RMSE, F1, Accuracy, R2) are used. Using multiple metrics suggests the authors evaluated their results from different angles.
- **Dataset scale** — the size of the dataset used. Datasets with over 100,000 records score higher than small or unknown-size datasets.
- **Novelty signals** — the presence of words like "novel," "proposed," "hybrid," or "introduces" in the contribution section, indicating the paper presents something new rather than replicating existing work.

A Sophistication score above 70% indicates a technically strong paper. Below 30% suggests either a basic study or one that lacks methodological transparency.

### Readiness Score

The Readiness score is rated out of 5 and measures how publication-ready or practically usable the research is. One point is awarded for each of the following:

- A clearly identified dataset
- Defined evaluation metrics
- Quantitative results (i.e., actual numbers reported)
- A discussion of limitations
- A stated research contribution

A score of 5/5 means the paper is complete and well-structured. A score of 2/5 or lower indicates significant gaps that would raise questions during peer review.

### Impact Potential

Impact Potential combines the Sophistication and Readiness scores into a single qualitative label:

- **High Impact Potential** — the paper scores above 120 on the combined scale, meaning it is both technically sophisticated and structurally complete. It is likely to make a meaningful contribution to its field.
- **Moderate Impact Potential** — the paper scores between 70 and 120. It has solid foundations but may have one or two gaps in rigor or completeness.
- **Limited Impact Potential** — the paper scores below 70. It may be a preliminary study, a coursework submission, or lacks the depth expected of publishable research.

### Research Type Classification

The tool automatically classifies the paper into one of four categories based on keywords found in the problem statement and methodology:

- **Systematic Review** — the paper surveys and synthesizes existing literature.
- **Prediction Study** — the paper builds or evaluates a model that forecasts an outcome.
- **Classification Study** — the paper focuses on categorizing data into classes or labels.
- **Applied Research** — the paper applies existing techniques to a new domain or problem.

### Learning Type Classification

This field identifies the computational paradigm used in the study:

- **Machine Learning** — one or more standard ML algorithms (CNN, SVM, Random Forest, etc.) are detected in the methodology.
- **Analytical / Review** — no standard ML models are detected; the paper is likely theoretical, statistical, or a literature survey.

### Risk and Weakness Analysis

This section flags concrete structural issues in the paper that may undermine its credibility or reproducibility. Each flag corresponds to a specific gap:

- **Only one model used** — comparing a single model against baselines is considered weak validation. Stronger studies test multiple models.
- **Only one evaluation metric** — relying on a single metric can be misleading. For example, accuracy alone is insufficient for imbalanced datasets.
- **Limitations not discussed** — a paper that does not acknowledge its own shortcomings is considered less credible by reviewers.
- **No quantitative results** — if the key results section contains no numbers, the claims are unverifiable.

### Methodological Composition Chart

This bar chart provides a visual breakdown of the three core signals used to compute the Sophistication score — Models, Metrics, and Novelty. It makes it easy to see at a glance where the paper is strong and where it falls short technically.

### Executive Research Brief

The brief is an auto-generated plain-language summary of the paper constructed from the four most important extracted fields: problem statement, methodology, key results, and contribution. It is designed to give a reader who has not read the paper a quick, accurate picture of what it is about and why it matters.

### Raw JSON Output

The expandable Raw JSON Output panel shows the exact structured data returned by the LLM. This is useful for developers who want to log results, run batch analyses, or integrate the extraction output into another tool or pipeline.

### Diagnostics

The Diagnostics section displays three operational details: the name of the LLM used for extraction, the approximate number of tokens processed (paper length divided by 4), and the total processing time in seconds. This provides transparency into how the analysis was performed.

---

## Project Structure

```
structuraai/
├── app.py              # Main Streamlit application
├── app/
│   ├── config.py       # Settings and environment variables
│   ├── parser.py       # PDF text extraction (PyMuPDF)
│   ├── extractor.py    # LLM-based structured extraction (Groq)
│   ├── evaluator.py    # Confidence score computation
│   ├── intelligence.py # Sophistication, classification, risk, impact, brief
│   ├── comparator.py   # Multi-paper comparison utility
│   ├── rate_limiter.py # Session-based request limiting
│   └── schemas.py      # Pydantic schema for paper structure
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit |
| LLM Backend | Groq API (llama-3.1-8b-instant) |
| PDF Parsing | PyMuPDF (fitz) |
| Data Validation | Pydantic |
| Visualization | Matplotlib |
| Config Management | python-dotenv |

---

## Installation

### Prerequisites

- Python 3.9 or higher
- A valid Groq API key

### Setup

```bash
# Clone the repository
git clone https://github.com/your-username/structuraai.git
cd structuraai

# Install dependencies
pip install -r requirements.txt

# Set environment variables
echo "GROQ_API_KEY=your_groq_api_key_here" > .env

# Run the application
streamlit run app.py
```

---

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GROQ_API_KEY` | Your Groq API key for LLM inference | Yes |

---

## How It Works

1. The user uploads a research paper in PDF format.
2. PyMuPDF extracts the full text from all pages.
3. The first 15,000 characters are sent to the Groq LLM with a structured extraction prompt.
4. The model returns a JSON object containing nine standardized fields.
5. The application computes scores, classifications, risks, and an executive brief from the extracted data.
6. All results are displayed in a clean dark-themed Streamlit dashboard.

---

## Limitations

- The application processes only the first 15,000 characters of a paper to stay within token limits.
- Extraction quality depends on the quality and formatting of the source PDF.
- Session-based rate limiting is set to 5 requests per session by default.
- The sophistication scoring is heuristic-based and not a substitute for expert peer review.

---

## License

This project is intended for academic and research purposes. All rights reserved by the respective authors.
