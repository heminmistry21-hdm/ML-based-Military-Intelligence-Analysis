import streamlit as st

from military_intelligence.data import render_data_source_notice

st.set_page_config(
    page_title="Military Intelligence Analysis",
    page_icon="🛡️",
    layout="wide",
)

st.title("🛡️ Military Intelligence Analysis")
st.markdown(
    """
Explore historical incident patterns, geographic distributions, simple forecasts,
and an experimental attack-type classifier. Select a page from the sidebar to begin.
"""
)

render_data_source_notice()

st.warning(
    "This educational dashboard describes historical data. Its forecasts, labels, and "
    "model outputs are not validated for operational, safety-critical, or policy decisions."
)

st.subheader("Modules")
st.markdown(
    """
- 🏠 Overview
- 🌍 Global threat map
- 🌎 Country analysis
- 🤖 Attack-type prediction
- 🚨 Transparent impact classification
- 📈 Trend forecasting
- 🧠 Automated intelligence summary
- 📊 Data explorer
- ⚙️ Configuration status
"""
)
