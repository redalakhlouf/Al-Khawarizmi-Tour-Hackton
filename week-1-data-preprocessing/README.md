# Week 1: Air-Quality Data Challenge
Audit, repair and impute the merged Beijing air-quality data (12 stations), then measure the effect on a leak-free PM2.5 model.
- Final notebook: `my-work/L1_Air_Quality_Data_Preprocessing_Notebook_ABATERA.ipynb` (includes the HPC bonus: parallel per-station cleaning, checked against the serial result)
- Result: test RMSE 37.10 (naive) -> 36.92 (cleaned) -> 36.62 (cleaned + imputation)
- Cleaned export: 315,648 rows, 30 columns, 0 missing values, 0 duplicates (data files are git-ignored)
