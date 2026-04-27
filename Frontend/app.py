import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st
from components.input_box import render_input_box
from components.result_card import render_result_card
from components.charts import render_severity_chart, render_severity_radar
from utils.api_client import moderate_content

st.set_page_config(
    page_title="AI Content Moderation",
    page_icon="??",
    layout="wide",
)

st.title("AI Content Moderation")
st.markdown(
    "Analyze text for harmful content using **Azure Content Safety** and **GPT**."
)
st.divider()

text, use_gpt, submitted = render_input_box()
if submitted:
    if not text.strip():
        st.warning("Please enter some text to analyze.")
    else:
        with st.spinner("Analyzing content..."):
            try:
                result = moderate_content(text, analyze_with_gpt=use_gpt)
            except Exception as e:
                st.error(f"Error calling moderation API: {e}")
                st.stop()

        st.divider()
        render_result_card(result)
        st.divider()
        safety = result.get("content_safety", {})
        if safety:
            col1, col2 = st.columns(2)
            with col1:
                render_severity_chart(safety)
            with col2:
                render_severity_radar(safety)

        # Raw JSON expander
        with st.expander("View raw API response"):
            st.json(result)