import re


ML_MODELS = [
    "Linear Regression", "Random Forest", "XGBoost",
    "CNN", "LSTM", "SVM", "Gradient Boosting",
    "Transformer"
]

METRICS = [
    "RMSE", "R2", "R-square", "MAE",
    "Accuracy", "F1", "Precision", "Recall"
]

NOVELTY_WORDS = [
    "novel", "first", "proposed",
    "introduces", "hybrid", "framework"
]


# ----------------------------
# BASIC COUNTERS
# ----------------------------

def count_keywords(text, keywords):
    count = 0
    for word in keywords:
        if re.search(rf"\b{word}\b", text, re.IGNORECASE):
            count += 1
    return count


def dataset_scale_estimate(dataset_text):
    numbers = re.findall(r"\d+", dataset_text)
    if not numbers:
        return "Unknown", 0

    max_number = max([int(n) for n in numbers])

    if max_number > 100000:
        return "Large", 3
    elif max_number > 1000:
        return "Medium", 2
    else:
        return "Small", 1


# ----------------------------
# SOPHISTICATION SCORE
# ----------------------------

def compute_sophistication_score(structured_data):

    methodology = structured_data.get("methodology", "")
    metrics = structured_data.get("evaluation_metrics", "")
    dataset = structured_data.get("dataset", "")
    contribution = structured_data.get("contribution", "")
    limitations = structured_data.get("limitations", "")

    model_count = count_keywords(methodology, ML_MODELS)
    metric_count = count_keywords(metrics, METRICS)
    novelty_count = count_keywords(contribution, NOVELTY_WORDS)
    scale_label, scale_score = dataset_scale_estimate(dataset)

    limitations_present = 1 if limitations.lower() != "not clearly mentioned" else 0

    score = (
        model_count * 8 +
        metric_count * 5 +
        scale_score * 10 +
        novelty_count * 6 +
        limitations_present * 5
    )

    return min(score, 100), {
        "model_count": model_count,
        "metric_count": metric_count,
        "dataset_scale": scale_label,
        "novelty_signals": novelty_count,
        "limitations_present": limitations_present
    }


# ----------------------------
# RESEARCH CLASSIFICATION
# ----------------------------

def classify_research(structured_data):

    methodology = structured_data.get("methodology", "").lower()
    problem = structured_data.get("problem_statement", "").lower()

    if "review" in methodology:
        research_type = "Systematic Review"
    elif "predict" in problem:
        research_type = "Prediction Study"
    elif "classification" in problem:
        research_type = "Classification Study"
    else:
        research_type = "Applied Research"

    if any(model.lower() in methodology for model in ML_MODELS):
        learning_type = "Machine Learning"
    else:
        learning_type = "Analytical / Review"

    return research_type, learning_type


# ----------------------------
# RISK DETECTION
# ----------------------------

def detect_risks(structured_data, breakdown):

    risks = []

    if breakdown["model_count"] == 1:
        risks.append("Only one model used — limited comparative validation.")

    if breakdown["metric_count"] == 1:
        risks.append("Only one evaluation metric — validation may be weak.")

    if structured_data["limitations"].lower() == "not clearly mentioned":
        risks.append("Limitations not clearly discussed.")

    if not any(char.isdigit() for char in structured_data["key_results"]):
        risks.append("No quantitative performance results provided.")

    return risks


# ----------------------------
# IMPACT ESTIMATION
# ----------------------------

def estimate_impact(score, readiness_score):

    combined = score + (readiness_score * 10)

    if combined > 120:
        return "High Impact Potential"
    elif combined > 70:
        return "Moderate Impact Potential"
    else:
        return "Limited Impact Potential"


# ----------------------------
# EXECUTIVE SUMMARY
# ----------------------------

def generate_executive_brief(structured_data):

    brief = f"""
This study addresses the problem: {structured_data['problem_statement']}

It proposes the approach: {structured_data['methodology']}

Key findings indicate: {structured_data['key_results']}

The primary contribution lies in: {structured_data['contribution']}
"""
    return brief.strip()