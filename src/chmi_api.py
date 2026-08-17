# CHMI open data (CC BY 4.0), one JSON per station with ~1 day of data:
# H = water level [cm], Q = discharge [m3/s], TH = water temp [C].
# Nitrates are in a separate dataset, this API is hydrology only.

import pandas as pd
import requests

CHMI_NOW_URL = "https://opendata.chmi.cz/hydrology/now/data/{station_id}.json"
SNAPSHOT_PATH = "data/real/becva_chmi_snapshot.csv"

# real CHMI stations on the Becva, spa = flood alert levels [cm]
BECVA_STATIONS = {
    "0-203-1-383000": {"name": "Horni Becva", "stream": "Roznovska Becva",
                       "lat": 49.422423, "lon": 18.3115304, "spa": (70, 90, 105)},
    "0-203-1-386000": {"name": "Roznov pod Radhostem", "stream": "Roznovska Becva",
                       "lat": 49.4584816, "lon": 18.1273157, "spa": (170, 210, 250)},
    "0-203-1-387000": {"name": "Valasske Mezirici", "stream": "Roznovska Becva",
                       "lat": 49.4729373, "lon": 17.9774385, "spa": (200, 250, 290)},
    "0-203-1-370000": {"name": "Velke Karlovice", "stream": "Vsetinska Becva",
                       "lat": 49.36086, "lon": 18.2827864, "spa": (170, 200, 230)},
    "0-203-1-379000": {"name": "Vsetin", "stream": "Vsetinska Becva",
                       "lat": 49.3424905, "lon": 17.9857521, "spa": (280, 350, 400)},
    "0-203-1-382000": {"name": "Jarcova", "stream": "Vsetinska Becva",
                       "lat": 49.4443545, "lon": 17.9701548, "spa": (260, 320, 370)},
    "0-203-1-389000": {"name": "Teplice nad Becvou", "stream": "Becva",
                       "lat": 49.5300319, "lon": 17.745986, "spa": (260, 330, 400)},
    "0-203-1-390000": {"name": "Dluhonice", "stream": "Becva",
                       "lat": 49.4495997, "lon": 17.4102012, "spa": (370, 450, 530)},
}


def _payload_to_df(payload):
    # objList[0].tsList = time series H, Q, TH -> one row per datetime
    series = {}
    for ts in payload["objList"][0]["tsList"]:
        for point in ts.get("tsData", []):
            series.setdefault(point["dt"], {})[ts["tsConID"]] = point["value"]

    rows = []
    for dt, vals in sorted(series.items()):
        rows.append({
            "datetime_utc": dt,
            "water_level_cm": vals.get("H"),
            "discharge_m3_s": vals.get("Q"),
            "water_temp_c": vals.get("TH"),
        })
    df = pd.DataFrame(rows)
    df["datetime_utc"] = pd.to_datetime(df["datetime_utc"])
    return df


def fetch_live_station(station_id, timeout=10):
    # raises on network error, the page then uses the snapshot
    url = CHMI_NOW_URL.format(station_id=station_id)
    resp = requests.get(url, timeout=timeout)
    resp.raise_for_status()
    return _payload_to_df(resp.json())


def load_snapshot(station_id):
    # fallback: real data downloaded earlier
    df = pd.read_csv(SNAPSHOT_PATH, parse_dates=["datetime_utc"])
    df = df[df["station_id"] == station_id]
    return df[["datetime_utc", "water_level_cm", "discharge_m3_s", "water_temp_c"]]
