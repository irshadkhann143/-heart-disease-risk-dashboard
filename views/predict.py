
"""Risk prediction page (simulated prediction for now)."""
import plotly.graph_objects as go
import streamlit as st

from database.db import save_prediction
from utils.data_utils import CHEST_PAIN_LABELS, SLOPE_LABELS
from utils.simulator import risk_level, simulate_risk

LEVEL_COLORS = {"Low Risk": "#2e9e5b", "Moderate Risk": "#e0a800", "High Risk": "#d9534f"}


def render():
    st.title("Heart Disease Risk Prediction")
    st.warning(
        "Simulated prediction for demonstration only. The real ML model will be "
        "added in the final project. This is not medical advice."
    )

    with st.form("predict_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            age = st.slider("Age", 18, 100, 50)
            sex = st.selectbox(
                "Sex", ["M", "F"], format_func=lambda x: "Male" if x == "M" else "Female"
            )
            chest_pain = st.selectbox(
                "Chest Pain Type", list(CHEST_PAIN_LABELS), format_func=CHEST_PAIN_LABELS.get
            )
            resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80, 220, 130)
        with col2:
            cholesterol = st.number_input("Cholesterol (mg/dl)", 100, 600, 240)
            fasting_bs = st.selectbox(
                "Fasting Blood Sugar > 120 mg/dl", [0, 1],
                format_func=lambda x: "Yes" if x else "No",
            )
            resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
            max_hr = st.slider("Maximum Heart Rate", 60, 220, 140)
        with col3:
            exercise_angina = st.selectbox(
                "Exercise-induced Angina", ["N", "Y"],
                format_func=lambda x: "Yes" if x == "Y" else "No",
            )
            oldpeak = st.number_input("Oldpeak (ST depression)", 0.0, 7.0, 1.0, step=0.1)
            st_slope = st.selectbox(
                "ST Slope", list(SLOPE_LABELS), format_func=SLOPE_LABELS.get
            )
        submitted = st.form_submit_button("Predict Risk")

    if not submitted:
        return

    inputs = {
        "Age": age,
        "Sex": sex,
        "ChestPainType": chest_pain,
        "RestingBP": resting_bp,
        "Cholesterol": cholesterol,
        "FastingBS": fasting_bs,
        "RestingECG": resting_ecg,
        "MaxHR": max_hr,
        "ExerciseAngina": exercise_angina,
        "Oldpeak": oldpeak,
        "ST_Slope": st_slope,
    }
    score = simulate_risk(inputs)
    level = risk_level(score)
    save_prediction(st.session_state.user["id"], inputs, score, level)

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=round(score * 100, 1),
            number={"suffix": "%"},
            title={"text": "Estimated Risk"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": LEVEL_COLORS[level]},
                "steps": [
                    {"range": [0, 35], "color": "#d9f2e3"},
                    {"range": [35, 65], "color": "#fff1c2"},
                    {"range": [65, 100], "color": "#f8d7da"},
                ],
            },
        )
    )
    left, right = st.columns([1, 1])
    with left:
        st.plotly_chart(gauge)
    with right:
        st.subheader(level)
        if level == "High Risk":
            st.error("The entered values suggest a high risk. Please consult a doctor.")
        elif level == "Moderate Risk":
            st.warning("Moderate risk. Regular check-ups and a healthy lifestyle are advised.")
        else:
            st.success("Low risk. Keep maintaining a healthy lifestyle.")
        st.caption("This result was saved to your Prediction History.")