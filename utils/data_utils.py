
"""Dataset loading. Uses data/heart.csv if present, otherwise dummy data."""
import os
import numpy as np
import pandas as pd
import streamlit as st
from utils.simulator import simulate_risk
DATA_PATH = os.path.join("data", "heart.csv")
CHEST_PAIN_LABELS = {
    "ASY": "Asymptomatic (ASY)",
    "NAP": "Non-anginal pain (NAP)",
    "ATA": "Atypical angina (ATA)",
    "TA": "Typical angina (TA)",
}
SLOPE_LABELS = {"Up": "Upsloping", "Flat": "Flat", "Down": "Downsloping"}
def generate_dummy_data(n=600, seed=42):
   """Create a fake dataset with the same columns as the Kaggle heart dataset."""
   rng = np.random.default_rng(seed)
   df = pd.DataFrame(
      {
          "Age": rng.integers(29, 78, n),
          "Sex": rng.choice(["M", "F"], n, p=[0.75, 0.25]),
          "ChestPainType": rng.choice(
            ["ASY", "NAP", "ATA", "TA"], n, p=[0.5, 0.22, 0.19, 0.09]
        ),
        "RestingBP": rng.normal(132, 18, n).clip(90, 200).astype(int),
        "Cholesterol": rng.normal(240, 55, n).clip(120, 480).astype(int),
        "FastingBS": rng.choice([0, 1], n, p=[0.77, 0.23]),
        "RestingECG": rng.choice(["Normal", "ST", "LVH"], n, p=[0.6, 0.2, 0.2]),
        "MaxHR": rng.normal(140, 24, n).clip(70, 200).astype(int),
        "ExerciseAngina": rng.choice(["N", "Y"], n, p=[0.6, 0.4]),
        "Oldpeak": rng.gamma(2.0, 0.5, n).round(1),
        "ST_Slope": rng.choice(["Up", "Flat", "Down"], n, p=[0.4, 0.5, 0.1]),
       }
    )
   probabilities = df.apply(lambda row: simulate_risk(row.to_dict()), axis=1)
   df["HeartDisease"] = (rng.random(n) < probabilities).astype(int)
   return df
@st.cache_data
def get_data():
   """Return (dataframe, source) where source is 'csv' or 'dummy'."""
   if os.path.exists(DATA_PATH):
      return pd.read_csv(DATA_PATH), "csv"
   return generate_dummy_data(), "dummy"
