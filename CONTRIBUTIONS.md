# Contributions

Project: Late Delivery Risk Prediction at Order Time (Olist Brazilian E-Commerce)

| Member | Part | Work |
|---|---|---|
| Adilet Temirkhan (`StupidNinja`) | Part 1: data preparation and EDA | `notebooks/01_data_preparation_and_eda.ipynb`: problem definition, dataset description, duplicates, missing values, outliers, aggregation to one row per order, transformations, summary statistics, visualizations, ANOVA, Welch ANOVA, Kruskal-Wallis, Tukey HSD, pairwise Kruskal-Wallis, chi-square, EDA conclusions |
| Azat Bertayev (`azzarett`) | Part 2: feature engineering | `notebooks/02_feature_engineering.ipynb`: time-based split, order and calendar features, history features with the leakage check, rare categories, feature selection (Spearman, mutual information, ANOVA F-test, chi-square for categorical features), log transform rule, PCA |
| Amina Zhumatayeva (`Aminasssssss`), team lead | Part 3: modeling and evaluation, merging the parts into the final project | `notebooks/03_modeling_and_evaluation.ipynb`: baselines, five models and their tuning on the validation period, class imbalance (class weights, random undersampling), model comparison, overfitting check, PCA check, final model, decision threshold, test evaluation, permutation importance, error analysis, answers to the research questions |

All members: research questions, presentation, report, final check of the numbers.
