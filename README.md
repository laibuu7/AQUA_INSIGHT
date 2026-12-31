# AQUA INSIGHT
## Drinking Water Quality & Potability Analysis

AQUA INSIGHT is an educational Exploratory Data Analysis (EDA) project. It uses Python, Pandas, NumPy, Matplotlib, Seaborn and Streamlit to explore water-quality measurements and their association with a binary potability label.

> **Important:** This project is not a water-safety certification tool. A record labelled potable in this dataset must not be treated as proof that a real water sample is safe to drink. Use qualified laboratory testing and relevant public-health guidance for real-world decisions.

## 1. Project structure

```text
AQUA_INSIGHT/
├── data/
│   ├── water_potability.csv
│   └── water_potability_final.csv
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── charts.py
├── filters.py
├── requirements.txt
├── README.md
└── .gitignore
```

- `water_potability.csv`: original downloaded dataset, retained under its original filename.
- `water_potability_final.csv`: cleaned dataset used by the dashboard.
- `analysis.ipynb`: reproducible data-quality checks, cleaning, statistics, outlier review and the ten required EDA chart types.
- `app.py`: Streamlit dashboard and KPI/data-preview layout.
- `charts.py`: functions that create the ten interactive Plotly charts.
- `filters.py`: shared filtering logic so the same filtered records feed the KPIs, charts, table and CSV download.

## 2. Dataset source and license

**Dataset:** Water Quality — Drinking water potability  
**Creator/uploader:** Aditya Kadiwal  
**Source:** https://www.kaggle.com/datasets/adityakadiwal/water-potability  
**License shown in Kaggle dataset metadata:** CC0: Public Domain (verify the current dataset page when redistributing).

The dataset contains 3,276 rows and 10 columns: nine numeric water-quality measurements and the `Potability` label. The uploaded CSV is included in the `data/` folder for reproducibility.

## 3. Columns

| Column | Description |
|---|---|
| `ph` | pH measurement |
| `Hardness` | Water hardness |
| `Solids` | Total dissolved solids measurement |
| `Chloramines` | Chloramines measurement |
| `Sulfate` | Sulfate measurement |
| `Conductivity` | Electrical conductivity |
| `Organic_carbon` | Organic carbon measurement |
| `Trihalomethanes` | Trihalomethanes measurement |
| `Turbidity` | Turbidity measurement |
| `Potability` | Binary label: 0 = not potable, 1 = potable |

## 4. Data cleaning

The uploaded original dataset has 3,276 rows and 10 columns. It contains 1,434 missing cells:
- `ph`: 491
- `Sulfate`: 781
- `Trihalomethanes`: 162

The cleaning workflow:
1. Load the original CSV with Pandas.
2. Inspect shape, column types, missing values and duplicate rows.
3. Impute missing values in `ph`, `Sulfate` and `Trihalomethanes` using each column's median.
4. Check and remove exact duplicate rows if present (the supplied original file has zero).
5. Recheck missing values and duplicates.
6. Preserve all ten original columns in the cleaned export.

The supplied cleaned dataset has 3,276 rows, 10 columns, zero missing values and zero exact duplicate rows. Outliers are identified with the IQR rule in the notebook; they are not automatically removed because unusual measurements are not necessarily data-entry errors.

## 5. Dashboard features and filters

The Streamlit dashboard includes:
- KPI cards: filtered record count, potable samples, non-potable samples and average pH.
- Category filter: all, potable or not potable.
- Multi-select filter: one or more pH groups.
- Numerical range slider: select a range for a chosen numeric measurement.
- Search/text filter: search the text representation of row values (useful for locating a displayed numeric value).
- Reset Filters button.
- Ten interactive Plotly charts.
- Filtered data table and CSV download.

**All active filters are applied to one shared filtered DataFrame.** The KPIs, all charts, data preview and download use that same result.

### Date/time filter limitation

The selected dataset has no date or time column. Therefore a date/time range filter cannot be meaningfully applied. The project explicitly documents this limitation instead of inventing dates. The line and area charts use ordered pH groups and are labelled as sequence/group comparisons, not time trends.

## 6. Required chart types

The notebook and dashboard include:
1. Pie chart — potability distribution.
2. Histogram — pH distribution.
3. Line chart — potable proportion across ordered pH groups.
4. Bar chart — average hardness by potability.
5. Scatter plot — hardness versus solids.
6. Box plot — sulfate distribution by potability.
7. Heatmap — numeric correlation matrix.
8. Area chart — sample frequency across ordered pH groups.
9. Count plot — counts of potability categories.
10. Violin plot — pH distribution by potability.

Matplotlib and Seaborn are used in the EDA notebook. Plotly is used for interactive dashboard charts.

## 7. Installation

Use Python 3.10 or newer.

From the `AQUA_INSIGHT` project folder:

```bash
python -m venv .venv
```

Activate the environment:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 8. Run the dashboard

Run from the project root (the folder containing `app.py`):

```bash
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`.

## 9. Run the EDA notebook

Open Jupyter:

```bash
jupyter notebook
```

Open `notebooks/analysis.ipynb` and run all cells from top to bottom. The notebook expects the raw CSV at `data/water_potability.csv` when opened from the project root or its notebook-relative path as coded.

## 10. Main observations

The supplied data has 1,998 records labelled not potable and 1,278 labelled potable. Missingness is concentrated in pH, Sulfate and Trihalomethanes. Median imputation makes the analysis workflow reproducible, but it does not add new measured information.

Use the notebook's computed statistics and charts for detailed interpretation. Correlation indicates association, not causation. Do not interpret this dataset as representative of a specific country, water supply or current water source.

## 11. Limitations

- No date/time field: no real time-series analysis is possible.
- No geographic field: no regional comparison is possible.
- The dashboard visualizes the supplied dataset labels; it does not independently validate potability.
- The data may not represent local water conditions or all relevant contaminants.
- Median imputation can affect distributions and relationships.
- Outlier flags are exploratory and do not establish that a measurement is erroneous.
- Correlation does not establish causation.

## 12. Submission checklist

- [x] Original dataset retained in `data/` with original filename.
- [x] Cleaned dataset included.
- [x] Pandas cleaning and data-quality workflow documented in notebook.
- [x] Matplotlib and Seaborn used in EDA notebook.
- [x] Ten required chart types included.
- [x] Streamlit interactive dashboard included.
- [x] Category, numerical range, multi-select, text search and reset filters included.
- [x] All active filters feed all charts, KPIs, table and download.
- [x] Date/time limitation documented because the dataset has no date/time column.
- [x] Dependencies and run instructions documented.
- [ ] Run the project on the submission computer and capture required screenshots.
- [ ] Confirm the live deployment URL is accessible from another device/network if submitting a hosted link.

## 13. Suggested 5–10 minute demonstration

1. Introduce the problem and dataset (about 1 minute).
2. Show original data quality and missing values (about 1 minute).
3. Explain median imputation and duplicate/outlier checks (about 1–2 minutes).
4. Demonstrate category, pH-group, numerical-range and search filters (about 2 minutes).
5. Explain selected charts and their axes (about 2 minutes).
6. Show data preview/download and explain the no-date and educational-use limitations (about 1 minute).
