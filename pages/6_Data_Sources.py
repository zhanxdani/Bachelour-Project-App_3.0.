# Where the real data will come from: CZ sources + KG institutions

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Data Sources", page_icon=":card_index_dividers:", layout="wide")

st.title("Data Sources & Partner Institutions")

st.header("Czech Republic (Becva basin)")
cz = pd.DataFrame({
    "Source": [
        "CHMI national open data",
        "Povodi Moravy - water levels portal",
        "IS ARROW (CHMI water quality DB)",
        "National Open Data Catalogue (NKOD)",
        "CORINE Land Cover / Copernicus",
    ],
    "What it provides": [
        "Hydrology (levels, discharge, temperature), surface water quality, licence CC BY 4.0",
        "Near-real-time levels/discharge incl. Becva stations Dluhonice, Teplice nad Becvou",
        "Long-term surface water quality monitoring (incl. nitrates) - basis for my NO3 series",
        "Metadata: where each CHMI dataset can be downloaded and in which format",
        "Land cover shares for watershed factors (like Dr. Pavlik's LPIS-based shares)",
    ],
    "Status in this project": [
        "ALREADY USED - the Becva Live Data page reads this API",
        "Candidate second live source",
        "To request/download for the real NO3 modelling",
        "Used to locate datasets",
        "Planned for the Watershed Profile Builder module",
    ],
    "Link": [
        "https://opendata.chmi.cz",
        "https://sap.pmo.cz/portal/Sap/en/pc/",
        "https://heis.vuv.cz/data/spusteni/identchk.asp?typ=96&oblast=cr_chmu_arrow",
        "https://data.gov.cz",
        "https://land.copernicus.eu/en/products/corine-land-cover",
    ],
})
st.dataframe(cz, use_container_width=True, hide_index=True,
             column_config={"Link": st.column_config.LinkColumn()})

st.header("Kyrgyzstan (Chu basin)")
kg = pd.DataFrame({
    "Institution": [
        "Kyrgyzhydromet (Ministry of Emergency Situations)",
        "Water Resources Service (water.gov.kg)",
        "Institute of Water Problems and Hydropower, NAS KR",
        "CAIAG - Central Asian Institute for Applied Geosciences",
        "Chu-Talas Water Commission (KG-KZ, UNECE/OSCE supported)",
        "CAWATER-INFO (SIC ICWC portal)",
    ],
    "Why it matters for the thesis": [
        "Monthly surface water quality monitoring of the Chu river and tributaries (23 cross-sections)",
        "Publishes hydrochemical checks of the Chu, Kara-Balta and Talas rivers",
        "Academic partner for water research in KG, publications on Chu basin",
        "Bishkek-based institute (with German GFZ), climate & water department, remote sensing expertise",
        "Transboundary monitoring framework - 9 observation points on the Chu in KG",
        "Regional database of Central Asian river basins, Chu basin datasets",
    ],
    "How I plan to use it": [
        "Formal data request via CZU (supervisor letter) for NO3 series",
        "Track published hydrochemistry reports as validation data",
        "Consultation / possible co-supervision of the KG part",
        "Internship or data cooperation, Sentinel-2 validation",
        "Framework reports as context for the comparative chapter",
        "Free registration, download basin statistics",
    ],
    "Link": [
        "https://meteo.kg",
        "https://www.water.gov.kg",
        "https://iwp.kg",
        "https://www.caiag.kg/en/about-institute",
        "https://unece.org/environment-policy/water",
        "http://www.cawater-info.net",
    ],
})
st.dataframe(kg, use_container_width=True, hide_index=True,
             column_config={"Link": st.column_config.LinkColumn()})

st.header("Roadmap from demo data to real data")
st.markdown(
    """
1. **Now (prototype)** - synthetic demo data, app fully functional, plus one
   real API already integrated (CHMI hydrology, Becva Live Data page).
2. **Autumn 2026** - download real NO3 series for the Becva from CHMI /
   IS ARROW open data; replace `data/demo/measurements.csv` with real data
   (same column format, so the app keeps working).
3. **Winter 2026/27** - formal data request to Kyrgyzhydromet through CZU;
   fallback: digitise values from published Chu-Talas / UNECE reports.
4. **Spring 2027** - watershed factors from CORINE + OSM + SRTM in Python
   (automated version of Dr. Pavlik's manual GIS workflow), final models, thesis text.
"""
)
