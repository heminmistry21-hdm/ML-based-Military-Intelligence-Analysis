import plotly.express as px
import streamlit as st

from military_intelligence.data import load_data, render_data_source_notice

st.title("🏠 Home")

render_data_source_notice()

df = load_data()

st.subheader("Dashboard Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Incidents", len(df))
c2.metric("Fatalities", int(df["nkill"].sum()))
c3.metric("Injured", int(df["nwound"].sum()))
c4.metric("Countries", df["country_txt"].nunique())

st.divider()

st.subheader("Attacks Over Years")

yearly = (
    df.groupby("iyear")
      .size()
      .reset_index(name="Attacks")
)

fig = px.line(
    yearly,
    x="iyear",
    y="Attacks",
    markers=True
)

st.plotly_chart(fig, width="stretch")

st.divider()

st.success(
    "👉 Click **Global Threat Map** from the left sidebar to explore incidents geographically."
)
