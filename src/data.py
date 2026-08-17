# loading the demo CSVs

from pathlib import Path

import pandas as pd

# project root = one level above src/
ROOT = Path(__file__).resolve().parent.parent
DEMO_DIR = ROOT / "data" / "demo"


def load_stations():
    return pd.read_csv(DEMO_DIR / "stations.csv")


def load_measurements():
    return pd.read_csv(DEMO_DIR / "measurements.csv", parse_dates=["date"])


def merge_data():
    # main table: measurement + station attributes
    stations = load_stations()
    meas = load_measurements()
    return meas.merge(stations, on="station_id", how="left")
