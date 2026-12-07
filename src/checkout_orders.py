"""Build the order-level input for notebook 02 directly from the Olist download."""

import numpy as np
import pandas as pd

from src import config


def read_table(name):
    return pd.read_csv(config.RAW_DIR / config.RAW_FILES[name])


def checkout_orders():
    orders = read_table("orders")
    dates = ["order_purchase_timestamp", "order_delivered_customer_date",
             "order_estimated_delivery_date", "order_delivered_carrier_date"]
    for column in dates:
        orders[column] = pd.to_datetime(orders[column])
    purchase = orders["order_purchase_timestamp"]
    in_window = purchase.between(config.STUDY_START, config.STUDY_END, inclusive="left")
    has_arrival = orders["order_delivered_customer_date"].notna()
    delivered = orders["order_status"].eq("delivered") & has_arrival
    orders = orders.loc[in_window & delivered, ["order_id", "customer_id", *dates]].copy()
    arrival = orders["order_delivered_customer_date"].dt.normalize()
    promise = orders["order_estimated_delivery_date"].dt.normalize()
    delay = arrival - promise
    orders["delay_days"] = delay.dt.days
    orders["is_late"] = orders["delay_days"].gt(0).astype(int)

    items = read_table("items").sort_values(["order_id", "order_item_id"])
    products = read_table("products").merge(read_table("categories"), how="left")
    products["product_weight_g"] = products["product_weight_g"].replace(0, np.nan)
    dimensions = ["product_length_cm", "product_height_cm", "product_width_cm"]
    products["volume"] = products[dimensions].prod(axis=1, min_count=3)
    items = items.merge(products, on="product_id", how="left", validate="many_to_one")
    grouped = items.groupby("order_id")
    totals = grouped.agg(
        n_items=("order_item_id", "size"), n_products=("product_id", "nunique"),
        n_sellers=("seller_id", "nunique"), total_price=("price", "sum"),
        total_freight=("freight_value", "sum"), max_weight_g=("product_weight_g", "max"),
        description_len=("product_description_lenght", "mean"),
        photo_count=("product_photos_qty", "mean"),
    )
    totals["total_volume_cm3"] = grouped["volume"].sum(min_count=1)
    first_item = items.drop_duplicates("order_id").set_index("order_id")
    totals["seller_id"] = first_item["seller_id"]
    totals["main_category"] = first_item["product_category_name_english"]
    orders = orders.join(totals, on="order_id", how="inner", validate="one_to_one")

    payments = read_table("payments").sort_values(
        ["order_id", "payment_value", "payment_sequential"], ascending=[True, False, True]
    )
    primary = payments.drop_duplicates("order_id").set_index("order_id")
    orders = orders.join(primary["payment_type"], on="order_id")
    installments = payments.groupby("order_id")["payment_installments"].max()
    orders = orders.join(installments.rename("max_installments"), on="order_id")

    locations = read_table("geolocation")
    in_brazil = (locations["geolocation_lat"].between(*config.BRAZIL_LAT)
                 & locations["geolocation_lng"].between(*config.BRAZIL_LNG))
    coordinates = locations.loc[in_brazil].groupby("geolocation_zip_code_prefix")[
        ["geolocation_lat", "geolocation_lng"]
    ].median()
    for role in ["customer", "seller"]:
        places = read_table(role + "s").set_index(role + "_id")
        places = places.join(coordinates, on=role + "_zip_code_prefix")
        places = places.rename(columns={
            "geolocation_lat": role + "_lat", "geolocation_lng": role + "_lng"
        })
        fields = [role + suffix for suffix in ["_state", "_lat", "_lng"]]
        orders = orders.join(places[fields], on=role + "_id", validate="many_to_one")
        orders[role + "_region"] = orders[role + "_state"].map(config.STATE_TO_REGION)

    seller_lat = np.radians(orders["seller_lat"])
    customer_lat = np.radians(orders["customer_lat"])
    longitude_gap = np.radians(orders["customer_lng"] - orders["seller_lng"])
    angle = (np.sin((customer_lat - seller_lat) / 2) ** 2
             + np.cos(seller_lat) * np.cos(customer_lat) * np.sin(longitude_gap / 2) ** 2)
    orders["distance_km"] = 6371 * 2 * np.arcsin(np.sqrt(angle.clip(0, 1)))
    return orders
