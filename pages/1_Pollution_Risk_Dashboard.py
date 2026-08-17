# Dashboard: map + filters + risk classes + time series + CSV download

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# make src/ importable when streamlit runs the page
sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.data import merge_data
from src.risk import RISK_COLORS, add_risk_column

st.set_page_config(page_title="Pollution Risk Dashboard", layout="wide")
st.title("Pollution Risk Dashboard")
st.caption("All values are SYNTHETIC demo data (see home page).")


@st.cache_data
def get_data():
    return merge_data()


df = get_data()

# sidebar filters
st.sidebar.header("Filters")

basin = st.sidebar.radio("River basin", ["Both", "Becva", "Chu"])
if basin != "Both":
    df = df[df["basin"] == basin]

min_d, max_d = df["date"].min().date(), df["date"].max().date()
date_range = st.sidebar.slider(
    "Date range",
    min_value=min_d,
    max_value=max_d,
    value=(min_d, max_d),
    format="YYYY-MM",
)
mask = (df["date"].dt.date >= date_range[0]) & (df["date"].dt.date <= date_range[1])
df = df[mask]

stations = sorted(df["station_name"].unique())
selected = st.sidebar.multiselect("Stations (empty = all)", stations)
if selected:
    df = df[df["station_name"].isin(selected)]

if df.empty:
    st.error("No data for the selected filters.")
    st.stop()

# risk class per station
risk = add_risk_column(df)
station_info = (
    df.drop_duplicates("station_id")[
        ["station_id", "station_name", "basin", "lat", "lon",
         "agri_pct", "forest_pct", "urban_pct"]
    ]
    .merge(risk, on="station_id")
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Stations", len(station_info))
c2.metric("Mean NO3 (mg/L)", f"{df['value_mg_l'].mean():.1f}")
c3.metric("Max NO3 (mg/L)", f"{df['value_mg_l'].max():.1f}")
high_share = (station_info["risk"] == "High").mean() * 100
c4.metric("High-risk stations", f"{high_share:.0f} %")

st.subheader("Station map")
st.caption(
    "Risk classes (demo thresholds): Low < 10 mg/L, Moderate 10-20 mg/L, "
    "High > 20 mg/L mean NO3."
)

fig_map = px.scatter_mapbox(
    station_info,
    lat="lat",
    lon="lon",
    color="risk",
    color_discrete_map=RISK_COLORS,
    category_orders={"risk": ["Low", "Moderate", "High"]},
    size="mean_no3",
    size_max=18,
    hover_name="station_name",
    hover_data={"lat": False, "lon": False,
                "mean_no3": True, "agri_pct": True,
                "forest_pct": True, "urban_pct": True},
    zoom=3.2,
    height=450,
)
fig_map.update_layout(
    mapbox_style="open-street-map",
    margin={"l": 0, "r": 0, "t": 0, "b": 0},
)
st.plotly_chart(fig_map, use_container_width=True)

st.subheader("NO3 time series")
ts = df.sort_values("date")
fig_ts = px.line(
    ts,
    x="date",
    y="value_mg_l",
    color="station_name",
    labels={"value_mg_l": "NO3 (mg/L)", "date": "Date"},
    height=400,
)
fig_ts.add_hline(y=10, line_dash="dot", line_color="green",
                 annotation_text="Low/Moderate")
fig_ts.add_hline(y=20, line_dash="dot", line_color="red",
                 annotation_text="Moderate/High")
st.plotly_chart(fig_ts, use_container_width=True)

st.subheader("Station summary")
table = station_info[
    ["station_id", "station_name", "basin", "mean_no3", "risk",
     "agri_pct", "forest_pct", "urban_pct"]
].sort_values("mean_no3", ascending=False)
st.dataframe(table, use_container_width=True, hide_index=True)

st.download_button(
    "Download filtered measurements (CSV)",
    df.to_csv(index=False).encode("utf-8"),
    file_name="filtered_measurements_demo.csv",
    mime="text/csv",
)
