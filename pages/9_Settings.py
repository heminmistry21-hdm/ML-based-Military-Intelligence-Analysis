import streamlit as st

from military_intelligence.config import dataset_path, model_path
from military_intelligence.data import is_sample_data, load_data

st.set_page_config(page_title="Configuration", page_icon="⚙️", layout="wide")
st.title("⚙️ Configuration Status")

data_file = dataset_path()
model_file = model_path()

st.subheader("Active data source")
st.code(str(data_file), language=None)
if is_sample_data():
    st.info("The bundled synthetic demo dataset is active.")
else:
    frame = load_data()
    c1, c2, c3 = st.columns(3)
    c1.metric("Rows", f"{len(frame):,}")
    c2.metric("Columns loaded", len(frame.columns))
    c3.metric("Countries", frame["country_txt"].nunique())

st.subheader("Attack model")
st.code(str(model_file), language=None)
if model_file.is_file():
    st.success("A saved model bundle is available.")
else:
    st.info(
        "No saved model bundle is present. The prediction page will build a bounded "
        "preview model, or you can run `python scripts/train_attack_model.py`."
    )

st.subheader("Environment overrides")
st.markdown(
    "Set `GTD_DATA_PATH` and/or `ATTACK_MODEL_PATH` before starting Streamlit to use "
    "files outside the repository. See `.env.example` for the expected names."
)

