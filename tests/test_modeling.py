import pandas as pd

from military_intelligence.config import SAMPLE_DATASET_PATH
from military_intelligence.data import load_data
from military_intelligence.modeling import FEATURES, train_attack_model


def test_attack_model_trains_and_predicts():
    frame = load_data(SAMPLE_DATASET_PATH)
    bundle = train_attack_model(frame, estimators=5, max_depth=4)
    prediction = bundle["model"].predict(pd.DataFrame([frame.iloc[0][FEATURES]]))
    assert len(prediction) == 1
    assert 0 <= bundle["accuracy"] <= 1

