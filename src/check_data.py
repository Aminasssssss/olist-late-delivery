"""Check that data/raw holds the same Olist files for everyone in the team.

Run from the project root before opening any notebook:

    python -m src.check_data

The script checks that all nine files exist, have the expected columns and row
counts, that primary keys are unique and that foreign keys point to existing rows.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

from . import config as C

# Row counts of the Kaggle version the project is based on.
EXPECTED_ROWS = {
    "orders": 99_441,
    "items": 112_650,
    "payments": 103_886,
    "reviews": 99_224,
    "customers": 99_441,
    "sellers": 3_095,
    "products": 32_951,
    "geolocation": 1_000_163,
    "categories": 71,
}

# Columns the project relies on. The spelling "lenght" comes from the source files.
EXPECTED_COLUMNS = {
    "orders": ["order_id", "customer_id", "order_status", "order_purchase_timestamp", "order_approved_at",
               "order_delivered_carrier_date", "order_delivered_customer_date", "order_estimated_delivery_date"],
    "items": ["order_id", "order_item_id", "product_id", "seller_id", "price", "freight_value"],
    "payments": ["order_id", "payment_sequential", "payment_type", "payment_installments", "payment_value"],
    "reviews": ["review_id", "order_id", "review_score"],
    "customers": ["customer_id", "customer_zip_code_prefix", "customer_state"],
    "sellers": ["seller_id", "seller_zip_code_prefix", "seller_state"],
    "products": ["product_id", "product_category_name", "product_name_lenght", "product_description_lenght",
                 "product_photos_qty", "product_weight_g", "product_length_cm", "product_height_cm",
                 "product_width_cm"],
    "geolocation": ["geolocation_zip_code_prefix", "geolocation_lat", "geolocation_lng"],
    "categories": ["product_category_name", "product_category_name_english"],
}

PRIMARY_KEYS = {
    "orders": ["order_id"],
    "items": ["order_id", "order_item_id"],
    "payments": ["order_id", "payment_sequential"],
    "customers": ["customer_id"],
    "sellers": ["seller_id"],
    "products": ["product_id"],
    "categories": ["product_category_name"],
}

# (child table, column, parent table)
FOREIGN_KEYS = [
    ("orders", "customer_id", "customers"),
    ("items", "order_id", "orders"),
    ("items", "product_id", "products"),
    ("items", "seller_id", "sellers"),
    ("payments", "order_id", "orders"),
    ("reviews", "order_id", "orders"),
]


def check_files(raw_dir: Path) -> list[str]:
    """Names of the expected files that are missing."""
    return [f"missing file: {name}" for name in C.RAW_FILES.values() if not (raw_dir / name).exists()]


def check_columns(tables: dict[str, pd.DataFrame]) -> list[str]:
    problems = []
    for key, columns in EXPECTED_COLUMNS.items():
        missing = [c for c in columns if c not in tables[key].columns]
        if missing:
            problems.append(f"{key}: missing columns {missing}")
    return problems


def check_row_counts(tables: dict[str, pd.DataFrame], expected: dict[str, int] = EXPECTED_ROWS) -> list[str]:
    return [
        f"{key}: {len(tables[key]):,} rows, expected {n:,}"
        for key, n in expected.items() if len(tables[key]) != n
    ]


def check_keys(tables: dict[str, pd.DataFrame]) -> list[str]:
    problems = []
    for key, columns in PRIMARY_KEYS.items():
        n = int(tables[key].duplicated(columns).sum())
        if n:
            problems.append(f"{key}: {n:,} duplicated values of {columns}")
    for child, column, parent in FOREIGN_KEYS:
        n = int((~tables[child][column].isin(tables[parent][column])).sum())
        if n:
            problems.append(f"{child}.{column}: {n:,} rows without a match in {parent}")
    return problems


def run_checks(raw_dir: Path = C.RAW_DIR, expected_rows: dict[str, int] = EXPECTED_ROWS) -> list[str]:
    """Run all checks and return a list of problems (empty list = data is fine)."""
    problems = check_files(raw_dir)
    if problems:
        return problems
    tables = {key: pd.read_csv(raw_dir / name) for key, name in C.RAW_FILES.items()}
    problems = check_columns(tables)
    if problems:
        return problems
    return check_row_counts(tables, expected_rows) + check_keys(tables)


def main() -> int:
    problems = run_checks()
    if problems:
        print(f"Found {len(problems)} problem(s) in {C.RAW_DIR}:")
        for p in problems:
            print(" -", p)
        return 1
    print(f"OK: {len(C.RAW_FILES)} files, columns, row counts and keys match the expected dataset.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
