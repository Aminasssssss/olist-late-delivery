# Late Delivery Risk Prediction at Order Time (Olist Brazilian E-Commerce)

Data Mining, Final Project. Project type: classification.

Team: Adilet Temirkhan, Azat Bertayev, Amina Zhumatayeva (team lead). Who did what: `CONTRIBUTIONS.md`.

## Problem
On Olist, a Brazilian marketplace, the customer sees an estimated delivery date at checkout. In the orders purchased and delivered before May 2018, 0.0727 arrive after this date, and these orders get much lower review scores. The project builds a classification model that estimates, at the moment the order is placed, the risk that the order will be late, using only information available at that moment.

## Dataset
Brazilian E-Commerce Public Dataset by Olist: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

9 tables, about 100000 orders from 2016 to 2018. After preprocessing: 89852 delivered orders (purchases from 2017-01 to 2018-07; August 2018 is left out because its slow deliveries are not yet in the export), 26 raw features known at purchase, target `is_late`. Split by purchase date: train 2017, validation 2018-01 to 2018-03, a gap in 2018-04 (not used for validation), test 2018-05 to 2018-07.

## Setup
Python 3.12 or newer (the notebooks were run with Python 3.13; numpy and scipy in `requirements.txt` need at least 3.12). The versions in `requirements.txt` are the ones the notebooks were run with, so the numbers in the outputs can be reproduced exactly.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows the second line is `.venv\Scripts\activate`.

Download the dataset from Kaggle and put the 9 CSV files into `data/raw/`:

```
olist_customers_dataset.csv
olist_geolocation_dataset.csv
olist_order_items_dataset.csv
olist_order_payments_dataset.csv
olist_order_reviews_dataset.csv
olist_orders_dataset.csv
olist_products_dataset.csv
olist_sellers_dataset.csv
product_category_name_translation.csv
```

## Run order
Open the notebooks from the `notebooks/` folder and run them in this order. Each notebook saves the input for the next one.

1. `01_data_preparation_and_eda.ipynb`: problem definition, dataset description, preprocessing, EDA, ANOVA with pairwise comparisons and chi-square. Saves `data/processed/orders.csv`.
2. `02_feature_engineering.ipynb`: time-based split, new features, feature selection, log transform, PCA. Saves `data/processed/features.csv` and `data/processed/selected_features.json`.
3. `03_modeling_and_evaluation.ipynb`: baselines, five tuned models, class imbalance, overfitting check, final model, threshold, test evaluation, feature importance, error analysis, answers to the research questions. Takes about one and a half hours on a laptop with two cores.

## File structure
```
olist-late-delivery/
    README.md
    CONTRIBUTIONS.md
    requirements.txt
    data/
        raw/                 Kaggle CSV files (not in the repository)
        processed/           files created by notebooks 01 and 02
    notebooks/
        01_data_preparation_and_eda.ipynb
        02_feature_engineering.ipynb
        03_modeling_and_evaluation.ipynb
    reports/
        figures/             figures copied by hand from the notebook outputs for the report and slides
```
