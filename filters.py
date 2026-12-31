import numpy as np
import pandas as pd

def _add_ph_group(data):
    """Create pH bands used by the multi-select filter."""
    result = data.copy()
    result["_pH_Group"] = pd.cut(
        result["ph"],
        bins=[-np.inf, 5, 6.5, 7.5, 8.5, np.inf],
        labels=[
            "Very acidic (<5)",
            "Acidic (5–6.5)",
            "Near-neutral (6.5–7.5)",
            "Alkaline (7.5–8.5)",
            "Highly alkaline (>8.5)",
        ],
        include_lowest=True,
    ).astype("object")
    return result

def apply_dashboard_filters(
    df,
    category_choice="All categories",
    selected_ph_groups=None,
    numeric_column="ph",
    value_range=None,
    search_text="",
):
    """Apply all active filters once; every dashboard output uses this result."""
    filtered = _add_ph_group(df)

    if category_choice == "Not Potable (0)":
        filtered = filtered[filtered["Potability"] == 0]
    elif category_choice == "Potable (1)":
        filtered = filtered[filtered["Potability"] == 1]

    if selected_ph_groups is not None:
        filtered = filtered[filtered["_pH_Group"].isin(selected_ph_groups)]

    if value_range is not None and numeric_column in filtered.columns:
        low, high = value_range
        filtered = filtered[filtered[numeric_column].between(low, high)]

    query = str(search_text).strip().lower()
    if query:
        row_match = filtered.astype(str).apply(
            lambda col: col.str.lower().str.contains(query, regex=False, na=False)
        ).any(axis=1)
        filtered = filtered[row_match]

    return filtered.drop(columns=["_pH_Group"], errors="ignore").copy()
