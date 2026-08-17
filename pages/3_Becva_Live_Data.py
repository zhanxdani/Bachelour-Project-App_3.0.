# Real data from CHMI open data (opendata.chmi.cz, CC BY 4.0).
# If the live request fails -> fallback to snapshot CSV in data/real/

import plotly.express as px
import streamlit as st

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.chmi_api import BECVA_STATIONS, fetch_live_station, load_snapshot

st.set_page_config(page_title="Becva Live Data", page_icon=":satellite:", layout="wide")

st.title("Becva Live Data (real CHMI open data)")
st.success(
    "**REAL DATA** - this page uses the official open data API of the "
    "Czech Hydrometeorological Institute (CHMI), licence CC BY 4.0. "
    "It demonstrates how the app will consume real monitoring data."
)

st.sidebar.header("Station")
station_id = st.sidebar.selectbox(
    "CHMI gauging station",
    options=list(BECVA_STATIONS.keys()),
    format_func=lambda sid: f"{BECVA_STATIONS[sid]['name']} ({BECVA_STATIONS[sid]['stream']})",
)
info = BECVA_STATIONS[station_id]

# live API first, snapshot if it fails
try:
    df = fetch_live_station(station_id)
    st.info(f"Live download OK - {len(df)} records for today, station ID `{station_id}`.")
    source = "live"
except Exception as err:
    df = load_snapshot(station_id)
    st.warning(
        f"Live request failed ({type(err).__name__}), showing the saved "
        f"real-data snapshot from the repository instead."
    )
    source = "snapshot"

if df.empty:
    st.error("No data available for this station.")
    st.stop()

latest = df.dropna(subset=["water_level_cm"]).iloc[-1]
col1, col2, col3, col4 = st.columns(4)
col1.metric("Water level", f"{latest['water_level_cm']:.0f} cm")
q = df["discharge_m3_s"].dropna()
col2.metric("Discharge", f"{q.iloc[-1]:.2f} m3/s" if len(q) else "n/a")
t = df["water_temp_c"].dropna()
col3.metric("Water temperature", f"{t.iloc[-1]:.1f} C" if len(t) else "n/a")
col4.metric("Data source", "LIVE API" if source == "live" else "Snapshot")

st.subheader("Water level with official flood alert levels (SPA)")
fig = px.line(df, x="datetime_utc", y="water_level_cm")
spa_colors = ["green", "orange", "red"]
spa_names = ["SPA 1 (watch)", "SPA 2 (alert)", "SPA 3 (danger)"]
for level, color, name in zip(info["spa"], spa_colors, spa_names):
    fig.add_hline(y=level, line_dash="dash", line_color=color,
                  annotation_text=name, annotation_position="right")
fig.update_layout(height=380, yaxis_title="water level [cm]", xaxis_title="")
st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Discharge")
    fig_q = px.line(df.dropna(subset=["discharge_m3_s"]),
                    x="datetime_utc", y="discharge_m3_s")
    fig_q.update_layout(height=300, yaxis_title="Q [m3/s]", xaxis_title="")
    st.plotly_chart(fig_q, use_container_width=True)
with right:
    st.subheader("Water temperature")
    fig_t = px.line(df.dropna(subset=["water_temp_c"]),
                    x="datetime_utc", y="water_temp_c")
    fig_t.update_layout(height=300, yaxis_title="T [C]", xaxis_title="")
    st.plotly_chart(fig_t, use_container_width=True)

st.subheader("All CHMI stations used by this page")
import pandas as pd
map_df = pd.DataFrame([
    {"station": v["name"], "stream": v["stream"], "lat": v["lat"], "lon": v["lon"],
     "selected": "selected" if k == station_id else "other"}
    for k, v in BECVA_STATIONS.items()
])
fig_map = px.scatter_mapbox(
    map_df, lat="lat", lon="lon", hover_name="station", hover_data=["stream"],
    color="selected", color_discrete_map={"selected": "red", "other": "blue"},
    zoom=8.3, height=420,
)
fig_map.update_layout(mapbox_style="open-street-map", margin=dict(l=0, r=0, t=0, b=0))
st.plotly_chart(fig_map, use_container_width=True)

st.caption(
    "Data: Czech Hydrometeorological Institute (CHMI) national open data, "
    "https://opendata.chmi.cz, licence CC BY 4.0. Flood alert levels (SPA) "
    "come from the official station metadata. Note: this hydrological API "
    "does not provide nitrate concentrations - water quality data will be "
    "requested separately (see Data Sources page)."
)
