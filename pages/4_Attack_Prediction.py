from __future__ import annotations

import pandas as pd
import streamlit as st

from military_intelligence.config import dataset_path, model_path
from military_intelligence.data import load_data, render_data_source_notice
from military_intelligence.modeling import FEATURES, load_model_bundle, train_attack_model

st.set_page_config(page_title="Attack Prediction", page_icon="🤖", layout="wide")
st.title("🤖 Experimental Attack-Type Prediction")
render_data_source_notice()
st.caption(
    "This exploratory classifier reflects patterns in its training data. It is not a "
    "validated forecasting or operational intelligence system."
)

df = load_data()
choices = df.dropna(
    subset=["country_txt", "region_txt", "weaptype1_txt", "targtype1_txt", "gname"]
)


@st.cache_resource(show_spinner="Preparing the prediction model...")
def get_model_bundle(data_file: str, data_mtime: float, saved_model: str, model_mtime: float):
    """Load a saved bundle or train a bounded preview model for this data version."""
    del data_mtime, model_mtime
    saved_path = model_path()
    if saved_path.is_file():
        return load_model_bundle(saved_model), "saved model"

    training = load_data(data_file)
    if len(training) > 25_000:
        training = training.sample(25_000, random_state=42)
    return train_attack_model(training, estimators=80, max_depth=16), "temporary preview model"


with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    with col1:
        country = st.selectbox("Country", sorted(choices["country_txt"].unique()))
        region = st.selectbox("Region", sorted(choices["region_txt"].unique()))
        weapon = st.selectbox("Weapon type", sorted(choices["weaptype1_txt"].unique()))
        target = st.selectbox("Target type", sorted(choices["targtype1_txt"].unique()))
    with col2:
        group = st.selectbox("Attributed group", sorted(choices["gname"].unique()))
        success = st.selectbox("Incident recorded as successful?", [0, 1])
        suicide = st.selectbox("Incident recorded as a suicide attack?", [0, 1])
        nkill = st.number_input("Reported fatalities", min_value=0, value=0, step=1)
        nwound = st.number_input("Reported injuries", min_value=0, value=0, step=1)
    submitted = st.form_submit_button("Predict attack type")

if submitted:
    data_file = dataset_path()
    saved_model = model_path()
    bundle, source = get_model_bundle(
        str(data_file),
        data_file.stat().st_mtime,
        str(saved_model),
        saved_model.stat().st_mtime if saved_model.exists() else 0,
    )
    input_df = pd.DataFrame(
        [[country, region, weapon, target, group, success, suicide, nkill, nwound]],
        columns=FEATURES,
    )
    model = bundle["model"]
    prediction = model.predict(input_df)[0]
    confidence = float(model.predict_proba(input_df).max()) * 100
    st.success(f"Predicted attack type: {prediction}")
    metric_col, source_col = st.columns(2)
    metric_col.metric("Model confidence", f"{confidence:.1f}%")
    source_col.metric("Holdout accuracy", f"{bundle['accuracy']:.1%}")
    st.caption(f"Result generated with the {source} trained on {bundle['training_rows']:,} rows.")

