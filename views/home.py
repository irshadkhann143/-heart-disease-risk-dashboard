
"""Dashboard home page: summary cards and overview charts."""
import plotly.express as px
import streamlit as st

from utils.data_utils import get_data


def render():
    user = st.session_state.user
    st.title(f"Welcome, {user['full_name']}")
    st.caption("Heart Disease Risk Prediction Dashboard")

    df, source = get_data()
    if source == "dummy":
        st.info(
            "Showing dummy data. Put the real Kaggle file at data/heart.csv "
            "to use the actual dataset."
        )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Records", f"{len(df):,}")
    col2.metric("Heart Disease Cases", f"{df['HeartDisease'].mean() * 100:.1f}%")
    col3.metric("Average Age", f"{df['Age'].mean():.1f}")
    col4.metric("Average Cholesterol", f"{df['Cholesterol'].mean():.0f}")

    status = df["HeartDisease"].map({0: "No Disease", 1: "Disease"})
    left, right = st.columns(2)

    with left:
        counts = status.value_counts().reset_index()
        counts.columns = ["Status", "Count"]
        st.plotly_chart(
            px.pie(counts, names="Status", values="Count", hole=0.45,
                   title="Target Distribution")
        )
    with right:
        st.plotly_chart(
            px.histogram(
                df.assign(Status=status),
                x="Age",
                color="Status",
                nbins=25,
                barmode="overlay",
                opacity=0.7,
                title="Age Distribution by Status",
            )
        )