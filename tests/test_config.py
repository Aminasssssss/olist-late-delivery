import pandas as pd

from src import config as C


def test_split_is_chronological():
    dates = [pd.Timestamp(d) for d in (C.STUDY_START, C.TRAIN_END, C.VAL_END, C.STUDY_END)]
    assert dates == sorted(dates)
    assert len(set(dates)) == 4


def test_every_brazilian_state_has_a_region():
    assert len(C.STATE_TO_REGION) == 27
    assert set(C.STATE_TO_REGION.values()) == {"North", "Northeast", "Center-West", "Southeast", "South"}


def test_nine_raw_files():
    assert len(C.RAW_FILES) == 9
    assert len(set(C.RAW_FILES.values())) == 9
