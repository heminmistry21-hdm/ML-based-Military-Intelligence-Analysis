import plotly.express as px
import streamlit as st

from military_intelligence.data import load_data, render_data_source_notice

st.title("🌍 Global Threat Map")

render_data_source_notice()

df = load_data()

st.sidebar.header("Filters")

year = st.sidebar.selectbox(
    "Year",
    ["All"] + sorted(df["iyear"].unique().tolist())
)

if year != "All":
    df = df[df["iyear"] == year]

df = df.dropna(subset=["latitude", "longitude"])

fig = px.scatter_geo(
    df,
    lat="latitude",
    lon="longitude",
    color="attacktype1_txt",
    hover_name="country_txt",
    hover_data=["city", "gname", "nkill"],
    projection="natural earth"
)

st.plotly_chart(fig, width="stretch")

st.info("👈 Change filters from the sidebar.")
