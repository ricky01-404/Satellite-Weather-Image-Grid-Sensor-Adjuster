import streamlit as st
import numpy as np
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Satellite Weather Image Grid Sensor Adjuster",
    page_icon="📡",
    layout="wide"
)

st.title("📡 Satellite Weather Image Grid Sensor Adjuster")
st.markdown("Analyze and calibrate satellite weather image grid sensor data.")

# Temperature Grid
temperature_grid = np.array([
    [28, 30, 31, 29],
    [27, 32, 33, 30],
    [26, 31, 35, 32],
    [25, 29, 34, 31]
])

st.header("🌍 Original Temperature Grid")

df = pd.DataFrame(
    temperature_grid,
    columns=["Lon-1", "Lon-2", "Lon-3", "Lon-4"],
    index=["Lat-1", "Lat-2", "Lat-3", "Lat-4"]
)

st.dataframe(df, use_container_width=True)

# Grid Information
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Shape", str(temperature_grid.shape))

with col2:
    st.metric("Dimensions", temperature_grid.ndim)

with col3:
    st.metric("Total Values", temperature_grid.size)

# Grid Slicing
st.header("✂️ Grid Slicing")

if st.button("Show Second Row"):
    st.write(temperature_grid[1])

if st.button("Show Third Column"):
    st.write(temperature_grid[:, 2])

if st.button("Show Top-Left 2×2 Grid"):
    st.write(temperature_grid[:2, :2])

# Sensor Calibration
st.header("🔧 Sensor Calibration")

adjust = st.slider(
    "Sensor Correction (°C)",
    min_value=-10,
    max_value=10,
    value=2
)

adjusted_grid = temperature_grid + adjust

st.subheader("Adjusted Temperature Grid")

adjusted_df = pd.DataFrame(
    adjusted_grid,
    columns=["Lon-1", "Lon-2", "Lon-3", "Lon-4"],
    index=["Lat-1", "Lat-2", "Lat-3", "Lat-4"]
)

st.dataframe(adjusted_df, use_container_width=True)

# Regional Analysis
st.header("📊 Regional Analysis")

column_avg = temperature_grid.mean(axis=0)
row_avg = temperature_grid.mean(axis=1)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Column Averages")
    st.write(column_avg)

with col2:
    st.subheader("Row Averages")
    st.write(row_avg)

# Temperature Extremes
st.header("🌡️ Temperature Extremes")

c1, c2 = st.columns(2)

with c1:
    st.subheader("Highest Temperature")
    st.write(np.max(temperature_grid))

with c2:
    st.subheader("Lowest Temperature")
    st.write(np.min(temperature_grid))

# Heatwave Detection
st.header("🔥 Heatwave Detection")

threshold = st.number_input(
    "Heatwave Threshold (°C)",
    min_value=0,
    max_value=100,
    value=32
)

heatwave = temperature_grid > threshold

st.subheader("Heatwave Boolean Grid")
st.write(heatwave)

heatwave_count = np.sum(heatwave)

st.metric(
    "Total Heatwave Locations",
    int(heatwave_count)
)

# Temperature Statistics
st.header("📈 Temperature Statistics")

stats_df = pd.DataFrame({
    "Longitude": ["Lon-1", "Lon-2", "Lon-3", "Lon-4"],
    "Average Temperature": column_avg
})

st.dataframe(stats_df, use_container_width=True)

# Bonus Challenge
st.header("🎯 Bonus Challenge")

if st.button("Count Heatwave Locations"):
    st.success(
        f"Total number of heatwave locations: {int(heatwave_count)}"
    )

st.markdown("---")
st.caption(
    "Built with Streamlit and NumPy for weather data analysis and visualization."
)
