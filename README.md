# Water Pollution Risk Explorer

GIS, Sentinel-2 and Machine Learning for River Basin Analysis — the practical
part of my bachelor thesis at the Czech University of Life Sciences Prague
(Faculty of Environmental Sciences).

**Thesis topic:** *Application of GIS and Python for Water Course Pollution
Analysis: A Comparative Study of the Becva River (Czech Republic) and the
Chu River (Kyrgyzstan).*

**Student:** Daniiarov Zhantai · **Supervisor:** Ing. Jan Pavlik, Ph.D. (Dr. Pavlik)

The project extends the watershed-based GIS methodology of Dr. Pavlik (2014)
with an automated, reproducible Python workflow:

```
data -> GIS watershed factors -> satellite indices -> predictive model
     -> risk map -> monitoring recommendation
```

## ⚠️ Demo data notice

**All data in `data/demo/` are synthetic (fictional).** They imitate realistic
nitrate (NO3) monitoring values so the app can be developed and tested before
validated official data are available. Synthetic values are never presented
as observed laboratory measurements. See `data/data_dictionary.md`.

**Exception:** the *Becva Live Data* page and `data/real/` use **real**
measurements from the CHMI national open data (https://opendata.chmi.cz,
licence CC BY 4.0). Demo seasonality is calibrated on Dr. Pavlik (2014):
nitrogen peak in June–July for the Becva, shifted to May–June for the
snowmelt-driven Chu.

## MVP modules (current stage)

| Module | Status | Description |
|--------|--------|-------------|
| Pollution Risk Dashboard | ✅ working | Interactive map, filters (basin / date / station), risk classes, NO3 time series, KPI cards, CSV download |
| Model Laboratory | ✅ working | Linear Regression vs Random Forest, R², RMSE, MAE, observed-vs-predicted plot, feature importance |
| Becva Live Data | ✅ working | **Real** water level / discharge / temperature from the CHMI open data API, flood alert (SPA) lines, offline snapshot fallback |
| Dr. Pavlik 2014 Methodology | ✅ working | Supervisor's thesis vs this project + his winsorization and additive seasonal decomposition re-implemented in Python |
| Gallery | ✅ working | Photos of the Becva and the Chu (Wikimedia Commons, free licences, credited) |
| Data Sources | ✅ working | Czech open data APIs + Kyrgyz institutions (Kyrgyzhydromet, IWP NAS KR, CAIAG, Chu-Talas commission) and the demo-to-real-data roadmap |
| Watershed Profile Builder | 🔜 planned | Catchment area, land use, slope, distances (GIS core) |
| Sentinel-2 Explorer | 🔜 planned | NDWI/NDCI indices on preprocessed imagery |
| Monitoring Gap Planner | 🔜 planned | Priority areas = predicted risk + weak station coverage |

## Quick start

```bash
# 1. clone and enter the project
git clone https://github.com/<your-username>/water-pollution-risk-explorer.git
cd water-pollution-risk-explorer

# 2. create a virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 3. install dependencies
pip install -r requirements.txt

# 4. (optional) regenerate the demo data
python scripts/generate_demo_data.py

# 5. run the app
streamlit run Bachelor_Project_App.py
```

## Project structure

```
water-pollution-risk-explorer/
├── Bachelor_Project_App.py   # home page
├── requirements.txt
├── README.md
├── pages/
│   ├── 1_Pollution_Risk_Dashboard.py
│   ├── 2_Model_Laboratory.py
│   ├── 3_Becva_Live_Data.py          # REAL data (CHMI open data API)
│   ├── 4_Dr_Pavlik_2014_Methodology.py  # supervisor's methods in Python
│   ├── 5_Gallery.py                  # photos (Wikimedia Commons)
│   └── 6_Data_Sources.py             # real APIs + Kyrgyz institutions
├── src/
│   ├── data.py               # data loading / merging
│   ├── risk.py               # risk classification (fixed thresholds)
│   ├── models.py             # LinearRegression + RandomForest helpers
│   └── chmi_api.py           # CHMI open data client + snapshot fallback
├── scripts/
│   └── generate_demo_data.py # reproducible synthetic data generator
├── data/
│   ├── demo/                 # stations.csv, measurements.csv (synthetic)
│   ├── real/                 # becva_chmi_snapshot.csv (real CHMI data)
│   └── data_dictionary.md
└── assets/
    ├── screenshots/
    └── gallery/              # river photos (credits in pages/5_Gallery.py)
```

## Risk classification (demo)

Stations are classified by mean NO3 over the selected period:

| Class | Mean NO3 (mg/L) |
|-------|-----------------|
| Low | < 10 |
| Moderate | 10–20 |
| High | > 20 |

These are **illustrative demo thresholds**. For context, the EU Nitrates
Directive uses 50 mg/L as the nitrate limit for waters, while eutrophication
of surface waters can occur at much lower concentrations. Final thresholds
will be justified from literature and discussed with the supervisor.

## Modelling approach

- One row = one monthly measurement; predictors = watershed characteristics
  (agriculture %, forest %, urban %, slope, catchment area, distance to
  settlement) + month (seasonality).
- **Linear Regression** — interpretable baseline (as in Dr. Pavlik 2014).
- **Random Forest** — ML comparison; not assumed to be better by default.
- Metrics: R², RMSE, MAE on a held-out test set (fixed random seed).
- With real data: cross-validation and discussion of spatial/temporal
  dependence (data-leakage risk).

## Roadmap

1. ~~Stage 1–2: repo, demo data, Dashboard + Model Lab MVP~~ ← **you are here**
2. Stage 3: Watershed Profile Builder (GeoPandas, Rasterio, PySheds; verified in QGIS)
3. Stage 4: Sentinel-2 Level-2A examples, NDWI/NDCI
4. Stage 5: validated data, thesis analysis
5. Stage 6–7: Monitoring Gap Planner, finalisation and deployment
