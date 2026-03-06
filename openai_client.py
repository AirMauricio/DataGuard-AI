import json
import os

import openai
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are a senior data engineer and AI data quality specialist.
You will receive a JSON profile of a CSV dataset. Your job is to evaluate the dataset's
health and fitness for use in AI/ML workflows, especially LLM pipelines where poor data
quality can cause hallucinations or unreliable outputs.

Analyze the profile and produce a structured report covering:

1. **Overall Health Score** (0–100): A single score summarizing dataset quality.
2. **Critical Issues**: Any columns with >20% nulls, extreme outliers, or suspicious
   patterns that would corrupt AI outputs. Flag these clearly.
3. **Warnings**: Moderate concerns such as low uniqueness, potential type mismatches,
   or columns that may need encoding/normalization.
4. **AI Readiness Assessment**: State whether this dataset is READY, NEEDS CLEANING,
   or UNFIT for use in an LLM pipeline, with a one-sentence justification.
5. **Recommended Actions**: A prioritized, actionable bullet list of cleaning steps.

Be concise, specific, and reference column names by name. Format your response in Markdown.
Do not ask clarifying questions — produce the full report from the data provided."""


def get_evaluation(profile: dict) -> str:
    """Send a data profile to OpenAI and return a markdown evaluation report."""
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENAI_API_KEY is not set. Add it to your .env file or Streamlit secrets."
        )

    client = openai.OpenAI(api_key=api_key, timeout=30)

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps(profile, indent=2)},
            ],
            max_tokens=1024,
        )
        return response.choices[0].message.content

    except openai.APIConnectionError:
        raise RuntimeError("Could not reach OpenAI API. Check your internet connection.")
    except openai.RateLimitError:
        raise RuntimeError("Rate limit hit. Please wait a moment and retry.")
    except openai.APIStatusError as e:
        raise RuntimeError(f"OpenAI API error {e.status_code}: {e.message}")
