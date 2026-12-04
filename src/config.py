"""Project-wide constants: paths, study window, chronological split and random seed."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
FIG_DIR = ROOT / "reports" / "figures"
RESULTS_DIR = ROOT / "results"

RANDOM_STATE = 42

# Study window. 2016 has almost no orders; orders placed after August 2018 are
# right-censored (many were not yet delivered when the data was exported).
STUDY_START = "2017-01-01"
STUDY_END = "2018-09-01"  # exclusive

# Chronological split by purchase date (train -> validation -> test).
TRAIN_END = "2018-01-01"  # train: 2017-01 .. 2017-12
VAL_END = "2018-05-01"    # validation: 2018-01 .. 2018-04, test: 2018-05 .. 2018-08

# Smoothing strength for historical late rates (pseudo-orders added at the prior rate).
SMOOTHING_M = 20

TARGET = "is_late"

RAW_FILES = {
    "orders": "olist_orders_dataset.csv",
    "items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "categories": "product_category_name_translation.csv",
}

STATE_TO_REGION = {
    **dict.fromkeys(["AC", "AP", "AM", "PA", "RO", "RR", "TO"], "North"),
    **dict.fromkeys(["AL", "BA", "CE", "MA", "PB", "PE", "PI", "RN", "SE"], "Northeast"),
    **dict.fromkeys(["DF", "GO", "MT", "MS"], "Center-West"),
    **dict.fromkeys(["ES", "MG", "RJ", "SP"], "Southeast"),
    **dict.fromkeys(["PR", "RS", "SC"], "South"),
}

# Rough bounding box of Brazil, used to drop impossible geolocation points.
BRAZIL_LAT = (-34.0, 5.5)
BRAZIL_LNG = (-74.5, -34.5)
