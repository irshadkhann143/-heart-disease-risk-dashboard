
"""About page."""
import streamlit as st


def render():
    st.title("About This Project")
    st.markdown(
        """
**Heart Disease Risk Prediction** is a classification project: given a patient's
basic medical measurements, estimate whether they are at risk of heart disease.

**Current stage (Assignment 2)**
- Secure signup and login with SQLite and bcrypt password hashing
- Interactive dashboard with navigation, charts and a prediction form
- Simulated predictions using dummy data

**Final project (next stage)**
- Data preprocessing and full EDA
- Training and comparing ML models (Logistic Regression, Random Forest, ...)
- Model evaluation (accuracy, precision, recall, F1, ROC-AUC)
- Real predictions inside this dashboard

*Disclaimer: this tool is for education only and is not a medical device.*
"""
    )