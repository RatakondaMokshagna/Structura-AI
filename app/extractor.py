from groq import Groq
from app.config import settings
import json


def build_prompt(text: str) -> str:
    return f"""
You are an academic research structuring AI.

Extract structured information strictly in valid JSON format.

Return ONLY JSON in this structure:

{{
  "title": "",
  "problem_statement": "",
  "research_gap": "",
  "dataset": "",
  "methodology": "",
  "evaluation_metrics": "",
  "key_results": "",
  "limitations": "",
  "contribution": ""
}}

Rules:
- No explanations.
- No markdown.
- Only valid JSON.
- If missing, write "Not Clearly Mentioned".

Paper Content:
{text[:15000]}
"""


def extract_structure(text: str) -> dict:
    if not settings.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not set.")

    client = Groq(api_key=settings.GROQ_API_KEY)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": build_prompt(text)}],
        temperature=0.1,
        max_tokens=1500,
    )

    raw_output = response.choices[0].message.content

    try:
        return json.loads(raw_output)
    except Exception:
        raise ValueError("Model did not return valid JSON.")