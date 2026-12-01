# Healthcare Data Analytics Dashboard — Stroke Dataset

An interactive Streamlit dashboard for exploring the Stroke Prediction dataset after applying the cleaning and one-hot encoding steps documented in `stroke_preprocessing.ipynb`.

## Features
- Dataset overview and key metrics
- Interactive numeric and categorical feature visualizations
- Health-indicator comparisons and correlation heatmap
- Processed, encoded data explorer with CSV download
- Transparent preprocessing workflow

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   streamlit run app.py
   ```

The app loads `data/healthcare-dataset-stroke-data.csv` by default. You can also upload another compatible CSV from the sidebar.

## Preprocessing notes
The app mirrors the notebook's full-dataset cleaning and encoding steps: remove `gender == 'Other'`, fill missing `bmi` values with the median, remove duplicates, drop `id`, keep glucose outliers, and one-hot encode categorical columns with `drop_first=True`.

The dashboard does not apply scaling or SMOTE to the full dataset. In the notebook, scaling is fit on the training split only and SMOTE is applied to the training split only. Synthetic SMOTE rows are therefore not shown as real patient records.

## Disclaimer
For educational and portfolio demonstration only. This dataset and dashboard are not a medical diagnostic tool.
