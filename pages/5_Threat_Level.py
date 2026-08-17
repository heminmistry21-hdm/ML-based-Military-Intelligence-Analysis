import streamlit as st

from military_intelligence.threat import classify_threat

st.set_page_config(page_title="Impact Classification", page_icon="🚨", layout="wide")
st.title("🚨 Reported Impact Classification")
st.markdown(
    "This transparent rule classifies reported human impact as **LOW** (0–2), "
    "**MEDIUM** (3–10), or **HIGH** (11+) fatalities plus injuries."
)

fatalities = st.number_input("Reported fatalities", min_value=0, max_value=100_000, value=0)
injuries = st.number_input("Reported injuries", min_value=0, max_value=100_000, value=0)

if st.button("Classify impact"):
    result = classify_threat(fatalities, injuries)
    if result == "LOW":
        st.success(f"🟢 Impact classification: {result}")
    elif result == "MEDIUM":
        st.warning(f"🟡 Impact classification: {result}")
    else:
        st.error(f"🔴 Impact classification: {result}")
    st.caption("This is a descriptive project rule, not a real-world threat assessment.")

