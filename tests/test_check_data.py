"""The checks are tested on a tiny made-up dataset, so the Kaggle files are not needed."""
import pandas as pd
import pytest

from src import check_data as K
from src import config as C


@pytest.fixture
def tables():
    t = {key: pd.DataFrame({c: ["x"] for c in cols}) for key, cols in K.EXPECTED_COLUMNS.items()}
    return t


def write(tables, folder):
    for key, name in C.RAW_FILES.items():
        tables[key].to_csv(folder / name, index=False)


ONE_ROW = {key: 1 for key in C.RAW_FILES}


def test_valid_data_has_no_problems(tables, tmp_path):
    write(tables, tmp_path)
    assert K.run_checks(tmp_path, ONE_ROW) == []


def test_missing_file_is_reported(tables, tmp_path):
    write(tables, tmp_path)
    (tmp_path / C.RAW_FILES["sellers"]).unlink()
    assert K.run_checks(tmp_path, ONE_ROW) == ["missing file: olist_sellers_dataset.csv"]


def test_missing_column_is_reported(tables, tmp_path):
    tables["items"] = tables["items"].drop(columns="price")
    write(tables, tmp_path)
    assert K.run_checks(tmp_path, ONE_ROW) == ["items: missing columns ['price']"]


def test_wrong_row_count_is_reported(tables):
    assert K.check_row_counts(tables, {"orders": 2}) == ["orders: 1 rows, expected 2"]


def test_duplicated_primary_key_is_reported(tables):
    tables["orders"] = pd.concat([tables["orders"]] * 2)
    assert K.check_keys(tables) == ["orders: 1 duplicated values of ['order_id']"]


def test_orphan_foreign_key_is_reported(tables):
    tables["items"]["seller_id"] = "unknown"
    assert K.check_keys(tables) == ["items.seller_id: 1 rows without a match in sellers"]
