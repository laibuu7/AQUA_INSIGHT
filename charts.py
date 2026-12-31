import pandas as pd
import plotly.express as px

def build_dashboard_charts(data):
    """Return the ten required interactive charts for the same filtered data."""
    charts = []
    if data.empty:
        return charts

    # 1. Pie chart
    pie_data = data["Potability"].map({0: "Not Potable", 1: "Potable"}).value_counts().rename_axis("Water Type").reset_index(name="Samples")
    charts.append(px.pie(pie_data, names="Water Type", values="Samples",
                         title="1. Water Potability Distribution", hole=0.4))

    # 2. Histogram
    charts.append(px.histogram(data, x="ph", color="Potability", nbins=30,
                               title="2. pH Distribution",
                               labels={"ph": "pH value", "Potability": "Potability (0/1)"}))

    # 3. Line chart: ordered pH groups, not time
    line_data = data.assign(pH_Group=pd.cut(data["ph"], bins=10, duplicates="drop"))
    line_data = line_data.groupby("pH_Group", observed=True)["Potability"].mean().reset_index()
    line_data["pH_Group"] = line_data["pH_Group"].astype(str)
    charts.append(px.line(line_data, x="pH_Group", y="Potability", markers=True,
                          title="3. Potability Rate Across pH Groups (Sequence)",
                          labels={"pH_Group": "Ordered pH group", "Potability": "Potable proportion"}))

    # 4. Bar chart
    bar_data = data.groupby("Potability", as_index=False)["Hardness"].mean()
    bar_data["Water Type"] = bar_data["Potability"].map({0: "Not Potable", 1: "Potable"})
    charts.append(px.bar(bar_data, x="Water Type", y="Hardness", color="Water Type",
                          title="4. Average Hardness by Potability",
                          labels={"Hardness": "Average hardness"}))

    # 5. Scatter plot
    charts.append(px.scatter(data, x="Hardness", y="Solids", color="Potability",
                             title="5. Hardness vs Solids",
                             labels={"Hardness": "Hardness", "Solids": "Total dissolved solids"}))

    # 6. Box plot
    charts.append(px.box(data, x="Potability", y="Sulfate", color="Potability",
                         title="6. Sulfate Distribution by Potability",
                         labels={"Sulfate": "Sulfate", "Potability": "Potability (0/1)"}))

    # 7. Heatmap
    corr = data.select_dtypes(include="number").corr()
    charts.append(px.imshow(corr, text_auto=".2f", aspect="auto",
                            color_continuous_scale="RdBu_r",
                            title="7. Correlation Heatmap"))

    # 8. Area chart: frequency across pH groups, not time
    area_data = data.assign(pH_Group=pd.cut(data["ph"], bins=10, duplicates="drop"))
    area_data = area_data.groupby("pH_Group", observed=True).size().reset_index(name="Samples")
    area_data["pH_Group"] = area_data["pH_Group"].astype(str)
    charts.append(px.area(area_data, x="pH_Group", y="Samples",
                          title="8. Sample Frequency Across pH Groups (Sequence)",
                          labels={"pH_Group": "Ordered pH group"}))

    # 9. Count plot equivalent
    count_data = data["Potability"].map({0: "Not Potable", 1: "Potable"}).value_counts().rename_axis("Water Type").reset_index(name="Count")
    charts.append(px.bar(count_data, x="Water Type", y="Count",
                         title="9. Count Plot — Potability Categories"))

    # 10. Violin plot
    charts.append(px.violin(data, x="Potability", y="ph", color="Potability",
                            box=True, points=False,
                            title="10. pH Variation by Potability",
                            labels={"ph": "pH value", "Potability": "Potability (0/1)"}))
    return charts
