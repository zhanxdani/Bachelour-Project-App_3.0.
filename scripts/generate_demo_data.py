# Generates the synthetic demo data (stations + monthly NO3).
# NO3 = f(watershed features) + seasonality + noise, so the models
# in the app have a relationship to find.
# run from project root: python scripts/generate_demo_data.py

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)  # fixed seed

# 1) stations - coordinates roughly along the real rivers, stations fictional
becva_stations = [
    ("BEC01", "Becva - Valasske Mezirici", 49.4717, 17.9711),
    ("BEC02", "Becva - Jablunka",          49.3852, 17.9500),
    ("BEC03", "Becva - Vsetin",            49.3387, 17.9962),
    ("BEC04", "Becva - Teplice n. Becvou", 49.5320, 17.7405),
    ("BEC05", "Becva - Hranice",           49.5481, 17.7346),
    ("BEC06", "Becva - Lipnik n. Becvou",  49.5273, 17.5867),
    ("BEC07", "Becva - Osek n. Becvou",    49.5142, 17.5330),
    ("BEC08", "Becva - Prerov",            49.4553, 17.4509),
    ("BEC09", "Becva - Troubky",           49.4308, 17.3487),
    ("BEC10", "Becva - Tovacov (mouth)",   49.4197, 17.2905),
]

chu_stations = [
    ("CHU01", "Chu - Kochkor area",   42.2200, 75.7600),
    ("CHU02", "Chu - Orto-Tokoy",     42.3100, 75.9500),
    ("CHU03", "Chu - Kemin",          42.7850, 75.6900),
    ("CHU04", "Chu - Tokmok",         42.8410, 75.3000),
    ("CHU05", "Chu - Ivanovka",       42.8890, 74.9700),
    ("CHU06", "Chu - Bishkek east",   42.9100, 74.7000),
    ("CHU07", "Chu - Bishkek west",   42.9300, 74.4500),
    ("CHU08", "Chu - Belovodskoe",    42.8300, 74.1000),
]

rows = []
for basin, stations in [("Becva", becva_stations), ("Chu", chu_stations)]:
    for sid, name, lat, lon in stations:
        # watershed characteristics = predictors
        if basin == "Becva":
            agri = rng.uniform(20, 70)
            forest = rng.uniform(10, 60)
            urban = rng.uniform(2, 15)
        else:
            # Chu: more steppe/pasture
            agri = rng.uniform(10, 55)
            forest = rng.uniform(2, 25)
            urban = rng.uniform(1, 20)

        # normalise to 100 %
        other = max(5.0, 100 - agri - forest - urban)
        total = agri + forest + urban + other
        agri, forest, urban = (100 * agri / total,
                               100 * forest / total,
                               100 * urban / total)

        rows.append({
            "station_id": sid,
            "station_name": name,
            "basin": basin,
            "lat": lat,
            "lon": lon,
            "catchment_area_km2": round(rng.uniform(50, 1600), 1),
            "mean_slope_deg": round(rng.uniform(1, 6) if basin == "Becva"
                                    else rng.uniform(2, 12), 2),
            "agri_pct": round(agri, 1),
            "forest_pct": round(forest, 1),
            "urban_pct": round(urban, 1),
            "dist_to_settlement_km": round(rng.uniform(0.2, 8.0), 2),
            "data_status": "demo",
        })

stations_df = pd.DataFrame(rows)

# 2) monthly NO3 measurements, 2024-01 .. 2025-12
dates = pd.date_range("2024-01-15", "2025-12-15", freq="MS") + pd.Timedelta(days=14)

meas_rows = []
for _, st in stations_df.iterrows():
    # base NO3 level from watershed pressure (agri/urban up, forest down)
    base = (
        0.28 * st["agri_pct"]
        + 0.35 * st["urban_pct"]
        - 0.10 * st["forest_pct"]
        - 0.15 * st["dist_to_settlement_km"]
        + 3.0
    )
    base = max(base, 0.5)

    for d in dates:
        # seasonality like in Dr. Pavlik 2014: N peak in June-July;
        # Chu peak shifted to May-June (snowmelt comes earlier)
        peak_month = 6.5 if st["basin"] == "Becva" else 5.5
        season = 1.0 + 0.35 * np.cos(2 * np.pi * (d.month - peak_month) / 12)
        noise = rng.normal(0, 1.2)
        value = max(0.1, base * season + noise)
        meas_rows.append({
            "station_id": st["station_id"],
            "date": d.date().isoformat(),
            "parameter": "NO3",
            "value_mg_l": round(value, 2),
            "data_status": "demo",
        })

meas_df = pd.DataFrame(meas_rows)

# 3) save
stations_df.to_csv("data/demo/stations.csv", index=False)
meas_df.to_csv("data/demo/measurements.csv", index=False)

print(f"Saved {len(stations_df)} stations and {len(meas_df)} measurements.")
print(meas_df["value_mg_l"].describe())
