
"""Data explorer page (basic EDA with dummy or real data)."""
import plotly.express as px
import streamlit as st

from utils.data_utils import get_data


def render():
    st.title("Data Explorer")
    df, source = get_data()
    st.caption(f"Data source: {'data/heart.csv' if source == 'csv' else 'dummy data'}")

    st.subheader("Dataset Preview")
    st.dataframe(df.head(20))

    st.subheader("Summary Statistics")
    st.dataframe(df.describe())

    df = df.assign(Status=df["HeartDisease"].map({0: "No Disease", 1: "Disease"}))
    numeric_cols = [c for c in df.select_dtypes("number").columns if c != "HeartDisease"]
    # exclude="number" works for both "object" and the newer "str" text columns
    category_cols = [c for c in df.select_dtypes(exclude="number").columns if c != "Status"]

    st.subheader("Numeric Feature Analysis")
    feature = st.selectbox("Choose a numeric feature", numeric_cols)
    left, right = st.columns(2)
    with left:
        st.plotly_chart(
            px.histogram(df, x=feature, color="Status", barmode="overlay", opacity=0.7)
        )
    with right:
        st.plotly_chart(px.box(df, x="Status", y=feature, color="Status"))

    st.subheader("Categorical Feature Analysis")
    category = st.selectbox("Choose a categorical feature", category_cols)
    st.plotly_chart(px.histogram(df, x=category, color="Status", barmode="group"))

    st.subheader("Correlation Heatmap")
    corr = df[numeric_cols + ["HeartDisease"]].corr()
    st.plotly_chart(
        px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r", zmin=-1, zmax=1)
    )