# DataGuard AI

An automated data quality evaluator that profiles CSV datasets using Pandas, then sends a structured summary to the OpenAI API for expert LLM-powered analysis. Designed to demonstrate prevention of LLM hallucinations by catching bad data before it enters AI workflows.

## Features

- Upload any CSV file (up to 50 MB)
- Instant data profiling: null counts, dtypes, duplicates, numeric stats
- GPT-4o powered quality report with health score, critical issues, and recommended cleaning steps
- Download the AI report as a `.txt` file

## Local Setup

**1. Clone the repo and install dependencies**

```bash
git clone <your-repo-url>
cd "CleanData Agent"
pip install -r requirements.txt
```

**2. Set your OpenAI API key**

```bash
cp .env.example .env
# Edit .env and add your key:
# OPENAI_API_KEY=sk-...
```

**3. Run the app**

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser. Upload `sample_data/sample_dirty.csv` to see a demo.

## Deployment (Streamlit Community Cloud)

1. Push this repo to GitHub (public)
2. Connect it at [share.streamlit.io](https://share.streamlit.io)
3. In **App settings → Secrets**, add:

```toml
OPENAI_API_KEY = "sk-..."
```

4. Deploy — no other configuration needed.

## Project Structure

```
CleanData Agent/
├── app.py              # Streamlit UI
├── profiler.py         # Pandas data profiling
├── openai_client.py    # OpenAI SDK integration
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── sample_data/
    └── sample_dirty.csv
```

## Architecture

```
CSV Upload → Pandas Profiler → OpenAI GPT-4o → Markdown Report → Download
```
