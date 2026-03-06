import os

import pandas as pd
import streamlit as st

from openai_client import get_evaluation
from profiler import MAX_FILE_SIZE_BYTES, profile_csv

st.set_page_config(page_title="DataGuard AI", page_icon="🛡️", layout="centered")

st.title("DataGuard AI")
st.subheader("AI-Powered Data Quality Guard")
st.markdown(
    "Upload a CSV dataset to get an instant data quality profile, "
    "then let GPT-4o evaluate its fitness for AI/ML workflows."
)

# Warn if API key is missing on startup
if not os.environ.get("OPENAI_API_KEY"):
    st.warning(
        "**OPENAI_API_KEY not found.** Add it to a `.env` file locally, "
        "or set it in your Streamlit secrets for deployment. "
        "Profiling will work, but AI analysis will fail without it."
    )

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    # Enforce file size limit
    if uploaded_file.size > MAX_FILE_SIZE_BYTES:
        st.error(
            f"File is too large ({uploaded_file.size / 1024 / 1024:.1f} MB). "
            "Maximum allowed size is 50 MB."
        )
        st.stop()

    # Parse CSV
    try:
        df = pd.read_csv(uploaded_file)
    except pd.errors.ParserError as e:
        st.error(f"Could not parse CSV file: {e}")
        st.stop()
    except Exception as e:
        st.error(f"Unexpected error reading file: {e}")
        st.stop()

    # Guard against empty DataFrames
    if df.empty:
        st.error("The uploaded CSV has no rows. Please upload a file with data.")
        st.stop()

    st.success(f"Loaded **{len(df):,} rows** and **{len(df.columns)} columns**.")

    # Profile the data
    try:
        profile = profile_csv(df)
    except Exception as e:
        st.error(f"Error profiling data: {e}")
        st.stop()

    # Show raw profile
    with st.expander("Raw Data Profile (JSON)"):
        st.json(profile)

    # AI Analysis
    st.divider()
    st.markdown("### AI Quality Analysis")

    if st.button("Analyze with AI", type="primary"):
        with st.spinner("Sending profile to GPT-4o for analysis..."):
            try:
                report = get_evaluation(profile)
            except EnvironmentError as e:
                st.error(str(e))
                st.stop()
            except RuntimeError as e:
                st.error(str(e))
                st.stop()
            except Exception as e:
                st.error(f"Unexpected error during AI analysis: {e}")
                st.stop()

        st.markdown(report)

        st.download_button(
            label="Download Report (.txt)",
            data=report,
            file_name="dataguard_report.txt",
            mime="text/plain",
        )
