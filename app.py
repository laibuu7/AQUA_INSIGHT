import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from filters import apply_dashboard_filters
from charts import build_dashboard_charts

st.set_page_config(page_title="AQUA INSIGHT", page_icon="💧", layout="wide")
st.sidebar.markdown("## Laiba Kamran")
st.sidebar.caption("AQUA INSIGHT | Project Developer")
st.sidebar.divider()

DATA_PATH = "data/water_potability_final.csv"

@st.cache_data
def load_data(path):
    data = pd.read_csv(path)
    required = {
        "ph", "Hardness", "Solids", "Chloramines", "Sulfate",
        "Conductivity", "Organic_carbon", "Trihalomethanes",
        "Turbidity", "Potability"
    }
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    return data

try:
    df = load_data(DATA_PATH)
except Exception as exc:
    st.error(f"Could not load the dataset. Check that {DATA_PATH} exists. Details: {exc}")
    st.stop()

st.title("💧 AQUA INSIGHT")
st.subheader("Drinking Water Quality & Potability Analysis")
st.write(
    "Explore physicochemical water-quality measurements and their association "
    "with the dataset's potable/non-potable labels."
)
st.info(
    "Educational dataset only: a 'potable' label in this dataset is not a real-time "
    "water-safety test or a recommendation to drink a water sample."
)

# Sidebar filters — every active filter is applied before all charts and KPIs.
st.sidebar.header("Dashboard Filters")

potability_options = {
    "Not Potable (0)": 0,
    "Potable (1)": 1
}

def reset_filters():
    st.session_state["category_filter"] = "All categories"
    st.session_state["ph_filter"] = [
        "Very acidic (<5)",
        "Acidic (5–6.5)",
        "Near-neutral (6.5–7.5)",
        "Alkaline (7.5–8.5)",
        "Highly alkaline (>8.5)"
    ]
    st.session_state["numeric_filter"] = numeric_columns[0]
    st.session_state["range_filter"] = (
        float(df[numeric_columns[0]].min()),
        float(df[numeric_columns[0]].max())
    )
    st.session_state["search_filter"] = ""

numeric_columns = df.select_dtypes(include=np.number).columns.drop("Potability").tolist()

category_choice = st.sidebar.selectbox(
    "Category Filter — Potability",
    ["All categories", "Not Potable (0)", "Potable (1)"],
    key="category_filter"
)

selected_ph_groups = st.sidebar.multiselect(
    "Multi-Select Filter — pH groups",
    options=[
        "Very acidic (<5)",
        "Acidic (5–6.5)",
        "Near-neutral (6.5–7.5)",
        "Alkaline (7.5–8.5)",
        "Highly alkaline (>8.5)"
    ],
    key="ph_filter",
    default=[
        "Very acidic (<5)",
        "Acidic (5–6.5)",
        "Near-neutral (6.5–7.5)",
        "Alkaline (7.5–8.5)",
        "Highly alkaline (>8.5)"
    ]
)

numeric_column = st.sidebar.selectbox(
    "Numerical Range Filter",
    numeric_columns,
    key="numeric_filter"
)

minimum = float(df[numeric_column].min())
maximum = float(df[numeric_column].max())

value_range = st.sidebar.slider(
    f"Select {numeric_column} range",
    min_value=minimum,
    max_value=maximum,
    value=(minimum, maximum),
    key="range_filter"
)

search_text = st.sidebar.text_input(
    "Search / Text Filter",
    placeholder="Search a value or measurement name",
    key="search_filter"
)

st.sidebar.button(
    "Reset Filters",
    use_container_width=True,
    on_click=reset_filters
)

filtered = apply_dashboard_filters(
    df=df,
    category_choice=category_choice,
    selected_ph_groups=selected_ph_groups,
    numeric_column=numeric_column,
    value_range=value_range,
    search_text=search_text,
)

st.sidebar.caption(
    "Date/time filtering is not available because the supplied dataset contains "
    "no date or time column."
)

if filtered.empty:
    st.warning("No records match the selected filters. Adjust a filter or reset them.")
    st.stop()

st.markdown("## Dashboard Overview")
a, b, c, d = st.columns(4)
a.metric("Filtered Records", f"{len(filtered):,}")
b.metric("Potable Samples", f"{int((filtered['Potability'] == 1).sum()):,}")
c.metric("Non-Potable Samples", f"{int((filtered['Potability'] == 0).sum()):,}")
d.metric("Average pH", f"{filtered['ph'].mean():.2f}" if filtered["ph"].notna().any() else "N/A")

st.caption(f"Showing {len(filtered):,} of {len(df):,} records after applying all active filters.")

st.markdown("## Water Quality Visualizations")
for fig in build_dashboard_charts(filtered):
    st.plotly_chart(fig, use_container_width=True)

st.markdown("## Filtered Dataset Preview")
st.dataframe(filtered, use_container_width=True, hide_index=True)

csv_bytes = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download filtered data (CSV)",
    data=csv_bytes,
    file_name="aqua_insight_filtered_data.csv",
    mime="text/csv",
)

with st.expander("About the dataset and its limitations"):
    st.write(
        "The dataset contains 3,276 records and nine numeric water-quality features "
        "plus a binary Potability label. It has no date/time or geographic field, "
        "so the line and area charts show ordered pH-group patterns, not changes "
        "over time. The dataset should be treated as an educational sample, not "
        "as certified measurements or a substitute for laboratory testing."
    )

st.caption("AQUA INSIGHT | Educational Water Quality Analysis")
