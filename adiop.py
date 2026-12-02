
import sys
import streamlit as st
import pandas as pd
import plotly.express as px


def main():
    st.set_page_config(page_title="Drought Early-Warning System", layout="wide")
    st.title("🛰️ Satellite Drought Early-Warning & Disaster Dashboard")
    st.subheader("Case Study: Marathwada Region (Normal vs. Drought Year)")

    # Sample monthly NDVI & Rainfall data (Replace with downloaded NASA/Open-Meteo CSV)
    data = pd.DataFrame({
        "Month": ["Jun", "Jul", "Aug", "Sep", "Oct", "Nov"],
        "Normal_NDVI": [0.32, 0.48, 0.62, 0.65, 0.54, 0.42],
        "Drought_NDVI": [0.28, 0.31, 0.34, 0.29, 0.22, 0.18],
        "Normal_Rain_mm": [140, 210, 195, 160, 75, 20],
        "Drought_Rain_mm": [65, 80, 70, 45, 15, 5],
    })

    # Interactive month selector placed above the KPI row
    selected_month = st.select_slider(
        "Select Monsoon Month to Simulate:",
        options=data["Month"].tolist(),
        value="Aug",
    )
    row = data[data["Month"] == selected_month].iloc[0]

    # Calculate percentage drops/deficits
    ndvi_drop = ((row["Normal_NDVI"] - row["Drought_NDVI"]) / row["Normal_NDVI"]) * 100
    rain_deficit = ((row["Normal_Rain_mm"] - row["Drought_Rain_mm"]) / row["Normal_Rain_mm"]) * 100

    # KPI Metrics & Alert Banner
    col1, col2, col3 = st.columns(3)
    col1.metric(
        label="Drought Year NDVI",
        value=f"{row['Drought_NDVI']:.2f}",
        delta=f"-{ndvi_drop:.1f}% vs Normal",
        delta_color="inverse",
    )
    col2.metric(
        label="Rainfall Deficit",
        value=f"{rain_deficit:.1f}%",
        delta=f"{row['Drought_Rain_mm']} mm recorded (Normal: {row['Normal_Rain_mm']} mm)",
        delta_color="inverse",
    )

    with col3:
        if ndvi_drop > 40 or rain_deficit > 50:
            st.error("🚨 **STATUS: SEVERE DROUGHT ALERT**\n\n**Action:** Deploy water tankers & crop insurance survey.")
        elif ndvi_drop > 20 or rain_deficit > 25:
            st.warning("⚠️ **STATUS: DROUGHT WATCH**\n\n**Action:** Issue micro-irrigation advisory.")
        else:
            st.success("✅ **STATUS: NORMAL**\n\n**Action:** Routine monitoring.")

    st.divider()

    # Side-by-side visualizations
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        fig_ndvi = px.line(
            data,
            x="Month",
            y=["Normal_NDVI", "Drought_NDVI"],
            markers=True,
            title="Crop Health (NDVI) Trajectory: Normal vs. Drought Year",
            labels={"value": "NDVI Index", "variable": "Scenario"},
        )
        fig_ndvi.add_vline(x=selected_month, line_dash="dash", line_color="red")
        st.plotly_chart(fig_ndvi, width="stretch")

    with chart_col2:
        fig_rain = px.bar(
            data,
            x="Month",
            y=["Normal_Rain_mm", "Drought_Rain_mm"],
            barmode="group",
            title="Monsoon Rainfall Comparison (mm)",
            labels={"value": "Rainfall (mm)", "variable": "Scenario"},
        )
        st.plotly_chart(fig_rain, width="stretch")


if __name__ == "__main__":
    # Automatically launch via Streamlit CLI if executed with `python app.py`
    if st.runtime.exists():
        main()
    else:
        from streamlit.web import cli as stcli
        sys.argv = ["streamlit", "run", sys.argv[0]]
        sys.exit(stcli.main())

