# Photos of both rivers, all from Wikimedia Commons (free licences)

import os
import streamlit as st

st.set_page_config(page_title="Gallery", page_icon=":camera:", layout="wide")

st.title("Gallery: Becva (CZ) and Chu (KG)")
st.caption(
    "Photos: Wikimedia Commons, free licences. Click the source link "
    "under a photo to open the original file page."
)

GALLERY_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "assets", "gallery")

# (file, caption, author, licence, source url)
BECVA_PHOTOS = [
    ("becva_river.jpg",
     "The Becva river in its natural gravel-bed course",
     "Pkotrla", "Public domain",
     "https://commons.wikimedia.org/wiki/File:Be%C4%8Dva_River_(CZE).jpg"),
    ("becva_osecky_jez.jpg",
     "Osek weir near Lipnik nad Becvou - close to the 2020 cyanide spill reach",
     "Fry72, Karel Frydrysek", "CC BY-SA 4.0",
     "https://commons.wikimedia.org/wiki/File:Oseck%C3%BD_jez,_Lipn%C3%ADk_nad_Be%C4%8Dvou_I-M%C4%9Bsto.jpg"),
    ("becva_roznov_radhost.jpg",
     "Roznovska Becva in Roznov pod Radhostem, Radhost mountain behind",
     "Txllxt TxllxT", "CC BY-SA 4.0",
     "https://commons.wikimedia.org/wiki/File:Ro%C5%BEnov_pod_Radho%C5%A1t%C4%9Bm_-_Bridge_over_the_River_Ro%C5%BEnovsk%C3%A1_Be%C4%8Dva_-_View_ENE_towards_Radho%C5%A1%C5%A5_Mountain_1129_m_high.jpg"),
    ("becva_vsetin_castle.jpg",
     "Vsetinska Becva flowing through Vsetin, castle on the hill",
     "Txllxt TxllxT", "CC BY-SA 4.0",
     "https://commons.wikimedia.org/wiki/File:Vset%C3%ADn_-_Jir%C3%A1skova_-_View_East_along_Vset%C3%ADnsk%C3%A1_Be%C4%8Dva_river_towards_Vset%C3%ADn_Castle.jpg"),
    ("becva_valasske_mezirici.jpg",
     "Becva in Valasske Mezirici with the baroque castle",
     "Txllxt TxllxT", "CC BY-SA 4.0",
     "https://commons.wikimedia.org/wiki/File:Vala%C5%A1sk%C3%A9_Mezi%C5%99%C3%AD%C4%8D%C3%AD_-_Vodn%C3%AD_-_View_SSE_on_River_Be%C4%8Dva_%26_Z%C3%A1mek_-_Baroque_Castle.jpg"),
]

CHU_PHOTOS = [
    ("chu_river.jpg",
     "The Chu river in Kyrgyzstan",
     "Makhmud", "CC BY 3.0",
     "https://commons.wikimedia.org/wiki/File:Kyrgyzstan_River_Chu_001.jpg"),
    ("chu_river_valley.jpg",
     "Chu valley landscape on the Kyrgyz-Kazakh border reach",
     "Vmenkov", "CC BY-SA 3.0",
     "https://commons.wikimedia.org/wiki/File:E8109-Chu-Valley.jpg"),
    ("chu_river_bend.jpg",
     "A bend of the Chu river",
     "Vmenkov", "CC BY-SA 3.0",
     "https://commons.wikimedia.org/wiki/File:E8119-Chu-River.jpg"),
    ("chu_orto_tokoy.jpg",
     "Orto-Tokoy reservoir on the upper Chu",
     "Thermokarst", "Public domain",
     "https://commons.wikimedia.org/wiki/File:Orto-Tokoy_Reservoir.JPG"),
    ("chu_orto_tokoy_2.jpg",
     "Orto-Tokoy reservoir, Naryn region",
     "Wikimedia contributor (see source)", "CC BY-SA 4.0",
     "https://commons.wikimedia.org/wiki/File:%D0%9E%D1%80%D1%82%D0%BE-%D0%A2%D0%BE%D0%BA%D0%BE%D0%B9%D1%81%D0%BA%D0%BE%D0%B5_%D0%B2%D0%BE%D0%B4%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D0%B8%D0%BB%D0%B8%D1%89%D0%B5_(1).jpg"),
]


def show_photos(photos):
    cols = st.columns(2)
    shown = 0
    for i, (fname, caption, author, licence, url) in enumerate(photos):
        path = os.path.join(GALLERY_DIR, fname)
        if not os.path.exists(path):
            continue
        with cols[i % 2]:
            st.image(path, use_container_width=True)
            st.markdown(f"**{caption}**  \nPhoto: {author}, {licence} - [source]({url})")
            st.write("")
        shown += 1
    if shown == 0:
        st.info("Photos not found in assets/gallery - run the repo with assets included.")


tab_becva, tab_chu = st.tabs(["Becva (Czech Republic)", "Chu (Kyrgyzstan)"])
with tab_becva:
    show_photos(BECVA_PHOTOS)
with tab_chu:
    show_photos(CHU_PHOTOS)
