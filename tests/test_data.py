from military_intelligence.config import SAMPLE_DATASET_PATH
from military_intelligence.data import REQUIRED_COLUMNS, load_data


def test_sample_dataset_has_required_columns():
    frame = load_data(SAMPLE_DATASET_PATH)
    assert not frame.empty
    assert set(REQUIRED_COLUMNS).issubset(frame.columns)
    assert frame["nkill"].isna().sum() == 0
    assert frame["nwound"].isna().sum() == 0

