# Outputs

Generated artifacts from running the notebooks (in order). Safe to delete and regenerate by re-running `notebooks/`.

- `level1_*` — dataset summary, route table, basic stats, data quality report
- `level2_clean_train_data.csv` — cleaned dataset (also saved to `../data/clean_train_data.csv` for downstream levels)
- `level3_*` — route duration comparison, station traffic, exploration insights
- `level4_chart1_route_duration.png`, `level4_chart2_station_traffic.png`, `level4_chart3_distance_vs_duration.png`, `level4_pattern_explanation.txt`
- `level5_model_evaluation_report.txt`, `level5_predictions.csv` — model coefficients, MAE/RMSE/R², test-set predictions
- `level6_actual_vs_predicted.png`, `level6_final_project_report.txt` — final pipeline deliverables
