import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st
import pandas as pd
from src.data_generation.generate import generate_all
from agents.orchestrator import run_full_analysis

st.set_page_config(page_title="Pharma MMx Intelligence", layout="wide")
st.title("Agentic Pharma Marketing Mix Intelligence")
st.caption("Synthetic Brand A demonstration | US and fictional EU market")

if st.button("Generate synthetic data"):
    generate_all()
    st.success("Synthetic data generated.")

if st.button("Run end-to-end analysis", type="primary"):
    try:
        with st.spinner("Running data checks, MMM, ROI and allocation..."):
            result = run_full_analysis()
        st.session_state["result"] = result
        st.success("Analysis completed.")
    except Exception as exc:
        st.error(f"Analysis failed: {exc}")

if "result" in st.session_state:
    r = st.session_state["result"]
    st.subheader("Data quality")
    st.dataframe(r["quality"], use_container_width=True)
    st.subheader("Model performance")
    c1, c2, c3 = st.columns(3)
    c1.metric("MAE", f'{r["model_metrics"]["MAE"]:.2f}')
    c2.metric("RMSE", f'{r["model_metrics"]["RMSE"]:.2f}')
    c3.metric("R²", f'{r["model_metrics"]["R2"]:.3f}')
    st.subheader("Channel ROI (illustrative cost assumptions)")
    st.dataframe(r["roi"], use_container_width=True)
    st.subheader("Optimised allocation")
    st.dataframe(r["allocation"], use_container_width=True)
    st.info("The current allocation service uses a concave illustrative response proxy. "
            "It must be connected to validated MMM response curves before treating "
            "recommendations as model-derived.")
else:
    st.markdown("""
    ### Demo workflow
    1. Generate the synthetic dataset.
    2. Run the end-to-end analysis.
    3. Inspect data-quality issues, model diagnostics, channel economics and allocation.

    This starter runs without an LLM API key. The next development step is to add
    LangGraph tool orchestration over the tested analytical services.
    """)
