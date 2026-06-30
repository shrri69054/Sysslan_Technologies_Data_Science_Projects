# Notebooks

Run these in order — each level depends on outputs from the previous one (specifically, Level 2 produces `../data/clean_train_data.csv`, used by Levels 3–6).

1. **level1_data_overview.ipynb** — Loads `raw_train_data.csv`, summarizes shape/dtypes, builds a train-wise route table, computes basic stats for distance/stops, and flags missing/negative/inconsistent values.
2. **level2_data_cleaning.ipynb** — Drops duplicates, standardizes station name text, imputes missing distance/stop values, parses inconsistent time formats (24h, 12h AM/PM, dotted) into clean `HH:MM`, and computes `Journey_Duration_min` (with overnight-journey handling). Writes `../data/clean_train_data.csv`.
3. **level3_data_exploration.ipynb** — Compares journey duration by route, ranks station traffic, computes the distance/duration correlation, and summarizes key insights.
4. **level4_visualization.ipynb** — Bar chart of longest routes, bar chart of busiest stations, and a distance-vs-duration scatter plot with regression line, plus a written explanation of the patterns.
5. **level5_prediction_model.ipynb** — Builds a Linear Regression model (`Distance_km`, `Number_of_Stops` → `Journey_Duration_min`), splits train/test (80/20), and reports MAE/RMSE/R².
6. **level6_final_project.ipynb** — End-to-end pipeline integrating cleaning + modeling + visualization into one script, including a reusable `predict_journey_duration()` function and an actual-vs-predicted scatter plot.

All notebooks read from `../data/` and write generated CSVs/TXT/PNG files to `../outputs/`.
