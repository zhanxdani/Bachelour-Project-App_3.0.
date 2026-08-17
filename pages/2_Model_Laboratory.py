# Model Lab: train LR or RF on demo data, compare R2 / RMSE / MAE

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.data import merge_data
from src.models import FEATURES, prepare_model_table, train_model

st.set_page_config(page_title="Model Laboratory", layout="wide")
st.title("Model Laboratory")
st.caption(
    "Watershed characteristics -> NO3 concentration. "
    "All values are SYNTHETIC demo data."
)


@st.cache_data
def get_table():
    return prepare_model_table(merge_data())


df = get_table()

st.sidebar.header("Model settings")

basin = st.sidebar.radio("Training data", ["Both basins", "Becva only", "Chu only"])
if basin == "Becva only":
    df = df[df["basin"] == "Becva"]
elif basin == "Chu only":
    df = df[df["basin"] == "Chu"]

model_name = st.sidebar.selectbox(
    "Model", ["Linear Regression", "Random Forest"]
)
test_size = st.sidebar.slider("Test set share", 0.1, 0.4, 0.25, 0.05)

st.sidebar.markdown(
    f"**Rows:** {len(df)}  \n**Predictors:** {len(FEATURES)}"
)
with st.sidebar.expander("Predictor list"):
    st.write(FEATURES)

model, res = train_model(df, model_name, test_size=test_size)

st.subheader(f"Results: {model_name}")
st.caption(
    f"Train rows: {res['n_train']} | Test rows: {res['n_test']} "
    f"(random split, fixed seed for reproducibility)"
)

m1, m2, m3 = st.columns(3)
m1.metric("R2 (test)", f"{res['r2']:.3f}")
m2.metric("RMSE (mg/L)", f"{res['rmse']:.2f}")
m3.metric("MAE (mg/L)", f"{res['mae']:.2f}")

col_left, col_right = st.columns(2)

with col_left:
    st.markdown("**Observed vs predicted (test set)**")
    plot_df = pd.DataFrame({
        "Observed NO3 (mg/L)": res["y_test"],
        "Predicted NO3 (mg/L)": res["y_pred"],
    })
    fig = px.scatter(
        plot_df,
        x="Observed NO3 (mg/L)",
        y="Predicted NO3 (mg/L)",
        opacity=0.6,
        height=420,
    )
    # 1:1 line = perfect prediction
    lims = [plot_df.min().min(), plot_df.max().max()]
    fig.add_shape(type="line", x0=lims[0], y0=lims[0],
                  x1=lims[1], y1=lims[1],
                  line=dict(dash="dash", color="gray"))
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.markdown(f"**{res['importance_label']}**")
    imp = res["importance"].sort_values()
    fig_imp = px.bar(
        imp,
        orientation="h",
        labels={"value": res["importance_label"], "index": "Predictor"},
        height=420,
    )
    fig_imp.update_layout(showlegend=False)
    st.plotly_chart(fig_imp, use_container_width=True)

st.info(
    "Interpretation notes: Linear regression is the transparent baseline; "
    "Random Forest is compared against it, not assumed to be better. "
    "With real data I will add cross-validation and discuss "
    "spatial/temporal dependence (data leakage risk) with the supervisor."
)
