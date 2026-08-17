# Home page. Bachelor thesis app, CZU Prague (FZP).
# Student: Daniiarov Zhantai, supervisor: Dr. Pavlik
# run: streamlit run Bachelor_Project_App.py

import streamlit as st

st.set_page_config(
    page_title="Water Pollution Risk Explorer",
    page_icon=":ocean:",
    layout="wide",
)

st.title("Water Pollution Risk Explorer")
st.subheader("GIS, Sentinel-2 and Machine Learning for River Basin Analysis")

st.warning(
    "**DEMO DATA NOTICE** - all values in this prototype are synthetic "
    "(fictional). They only imitate realistic nitrate monitoring data so the "
    "app can be developed and tested before validated official data are used. "
    "Synthetic values are never presented as observed laboratory measurements."
)

st.markdown(
    """
### About the project

This app is the practical part of my bachelor thesis:

> *Application of GIS and Python for Water Course Pollution Analysis:
> A Comparative Study of the Becva River (Czech Republic) and the
> Chu River (Kyrgyzstan).*

It extends the watershed-based GIS methodology of **Dr. Pavlik (2014)** with an
automated, reproducible Python workflow.

**Methodological chain:**
data -> GIS watershed factors -> satellite indices -> predictive model ->
risk map -> monitoring recommendation

### Modules available in this MVP

| Page | Data | What it does |
|------|------|--------------|
| **Pollution Risk Dashboard** | demo | Interactive map of monitoring stations, NO3 time series, risk classification, CSV download |
| **Model Laboratory** | demo | Linear Regression vs Random Forest: R2, RMSE, MAE, observed vs predicted, feature importance |
| **Becva Live Data** | **real** | Live water level / discharge / temperature from the official CHMI open data API (CC BY 4.0), with offline snapshot fallback |
| **Dr. Pavlik 2014 Methodology** | demo | My supervisor's thesis summarised + his winsorization and seasonal decomposition re-implemented in Python |
| **Gallery** | photos | The Becva and the Chu in pictures (Wikimedia Commons, free licences) |
| **Data Sources** | info | Real Czech APIs and Kyrgyz institutions + roadmap from demo to real data |

Use the sidebar to open a module.

### Planned extensions
Watershed Profile Builder, Sentinel-2 Explorer and Monitoring Gap Planner
will be added in later stages (see README).
"""
)

st.info(
    "Demo scope: 18 fictional monitoring stations (10 Becva, 8 Chu), "
    "monthly NO3 values for 2024-2025."
)
