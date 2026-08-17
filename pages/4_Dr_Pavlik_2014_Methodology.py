# Supervisor's thesis: Pavlik, J. (2014), CZU Prague (Trnava basin).
# Here: his approach vs mine + winsorization and seasonal decomposition
# redone in Python on the demo data

import pandas as pd
import plotly.express as px
import streamlit as st

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data import load_measurements, load_stations

st.set_page_config(page_title="Dr. Pavlik 2014 Methodology", page_icon=":books:", layout="wide")

st.title("Dr. Pavlik (2014) methodology and its Python re-implementation")

st.subheader("His thesis vs my thesis")
comparison = pd.DataFrame({
    "Aspect": [
        "Study area", "Sampling points", "Pollutants", "Data origin",
        "GIS work", "Statistics software", "Outlier treatment",
        "Seasonality", "Best model result",
    ],
    "Dr. Pavlik (2014)": [
        "Trnava basin (Zelivka / Svihov reservoir), CZ",
        "13 stream profiles (flow > 100 l/s, watershed > 2 km2)",
        "N-NO3 and P-PO4 (about 60 monthly campaigns)",
        "Proprietary lab data (ARC s.r.o.), cannot be published",
        "ArcGIS 10.1: watershed delineation, land-use shares from LPIS",
        "STATISTICA 12, SAS 9.3 (stepwise regression)",
        "Winsorization by boxplot rule",
        "Additive decomposition, N peak in June-July",
        "Mean N ~ arable + built-up + population density (adj. R2 = 0.78)",
    ],
    "This project (2026/27)": [
        "Becva basin (CZ) + Chu basin (KG)",
        "18 demo stations (10 Becva, 8 Chu), later real profiles",
        "NO3 first, more parameters later",
        "Demo data now; CHMI open data + Kyrgyzhydromet requests later",
        "Python: automated watershed factors (planned), CORINE/OSM",
        "Python: scikit-learn (Linear Regression, Random Forest)",
        "Winsorization re-implemented below",
        "Same decomposition idea, peak calibrated per basin",
        "Random Forest on demo data (see Model Laboratory)",
    ],
})
st.table(comparison)

st.markdown(
    """
**His key findings I reuse:**
- Nitrogen pollution is strongly seasonal (max June-July, minima Oct-Nov and Jan-Feb)
  -> my demo data generator now uses exactly this seasonality.
- Arable land share and population density push nitrogen up, grassland and
  forest pull it down -> same signs as the coefficients in my Model Laboratory.
- Phosphorus showed no stable seasonality -> good argument to start my
  comparative study with nitrates only.
"""
)

st.divider()

st.subheader("Try his statistical pipeline on the demo data")
st.caption("DEMO DATA - synthetic values, see home page notice.")

stations = load_stations()
meas = load_measurements()

station_id = st.selectbox(
    "Station",
    options=stations["station_id"],
    format_func=lambda sid: stations.set_index("station_id").loc[sid, "station_name"],
)
ts = meas[meas["station_id"] == station_id].copy()
ts["date"] = pd.to_datetime(ts["date"])
ts = ts.sort_values("date").set_index("date")

# winsorization by the boxplot rule
do_winsor = st.checkbox("Apply winsorization (boxplot rule, like Dr. Pavlik)", value=True)
values = ts["value_mg_l"].copy()
if do_winsor:
    q1, q3 = values.quantile(0.25), values.quantile(0.75)
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    n_out = ((values < lo) | (values > hi)).sum()
    values = values.clip(lo, hi)
    st.write(f"Outliers winsorized: **{n_out}** (clipped into [{lo:.1f}, {hi:.1f}] mg/L)")

# decomposition: value = trend + season + residual
# trend = 12-month rolling mean, season = monthly mean of (value - trend)
trend = values.rolling(window=12, center=True, min_periods=6).mean()
detrended = values - trend
season = detrended.groupby(detrended.index.month).transform("mean")
residual = values - trend - season

decomp = pd.DataFrame({
    "observed": values, "trend": trend, "seasonal": season, "residual": residual,
})

decomp_long = decomp.reset_index().melt(
    id_vars="date", var_name="variable", value_name="value"
)
fig = px.line(decomp_long, x="date", y="value", facet_row="variable", height=650,
              labels={"value": "NO3 [mg/L]", "date": ""},
              title="Additive decomposition (observed = trend + seasonal + residual)")
fig.update_yaxes(matches=None)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Seasonal profile by month")
monthly = detrended.groupby(detrended.index.month).mean()
prof = pd.DataFrame({"month": monthly.index, "seasonal_component": monthly.values})
fig2 = px.bar(prof, x="month", y="seasonal_component",
              labels={"seasonal_component": "seasonal effect [mg/L]"})
fig2.update_layout(height=320)
st.plotly_chart(fig2, use_container_width=True)
st.caption(
    "Dr. Pavlik (2014) found the nitrogen maximum in June-July and minima in "
    "late autumn / start of the year. The demo data are generated with the "
    "same pattern (May-June peak for the snowmelt-driven Chu), so the bar "
    "chart should reproduce it."
)
