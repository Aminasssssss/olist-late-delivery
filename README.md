# Late Delivery Risk Prediction at Order Time

Data Mining final project, Kazakh-British Technical University, December 2026.

**Team:** Amina Zhumatayeva (lead), Adilet Temirkhan, Azat Bertayev

## Problem
When a customer places an order on the Olist marketplace, they see a promised delivery date. 6.8% of delivered orders arrive after that date, and these orders get an average review of 2.3 stars instead of 4.3. The goal is a classification model that, **at the moment the order is placed**, ranks orders by their risk of being late, so that the operations team can act before the delay happens.

- **Project type:** binary classification, target `is_late` (6.8% positive)
- **Dataset:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), nine relational tables, about 100,000 orders from 2016 to 2018

## Setup
Python 3.10 or newer.

```bash
git clone https://github.com/Aminasssssss/olist-late-delivery.git
cd olist-late-delivery
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

On macOS XGBoost also needs the OpenMP library: `brew install libomp`.

Download the dataset from Kaggle, put the nine CSV files into `data/raw/` and check them:

```bash
python -m src.check_data
python -m pytest
```

## Project rules
Everyone imports these from `src/config.py` instead of writing their own values. The reasons are in `notebooks/00_project_scoping.ipynb`.

| Decision | Value |
|---|---|
| Prediction moment | order placement; anything that happens later is not a feature |
| Target | delivered on a calendar day after the promised date |
| Study window | January 2017 to August 2018, delivered orders only |
| Train / validation / test | 2017 / January-April 2018 / May-August 2018 |
| Main metric | PR-AUC, compared with the no-skill level of the same period |
| Random seed | 42 |

All choices (features, models, thresholds) are made on train and validation. The test period is used once, at the end.

## How we work
1. Take a branch from the latest `main`, for example `part-a-eda`.
2. Commit small steps from your own GitHub account.
3. Run the notebooks you changed from top to bottom, then `python -m pytest`.
4. Open a pull request. Another team member reviews it before the merge.

## Structure
```
olist-late-delivery/
├── data/raw/            Kaggle CSV files (not in git)
├── data/processed/      tables created by the notebooks (not in git)
├── notebooks/
│   └── 00_project_scoping.ipynb   target, study window, split, risks
├── reports/figures/     figures saved by the notebooks
├── src/
│   ├── config.py        paths, study window, split, seed
│   └── check_data.py    checks that the raw files are complete and consistent
└── tests/
```
