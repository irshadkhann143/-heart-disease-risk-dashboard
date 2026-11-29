
"""Simulated risk score (placeholder until the real ML model is trained)."""
import math
def simulate_risk(data):
   """Return a risk probability between 0 and 1 using a simple weighted formula."""
   z = -2.2
   z += 0.045 * (data["Age"] - 50)
   z += 0.6 if data["Sex"] == "M" else 0.0
   z += {"ASY": 1.4, "NAP": 0.2, "ATA": -0.5, "TA": 0.1}[data["ChestPainType"]]
   z += 0.012 * (data["RestingBP"] - 130)
   z += 0.004 * (data["Cholesterol"] - 240)
   z += 0.5 if data["FastingBS"] == 1 else 0.0
   z += {"Normal": 0.0, "ST": 0.3, "LVH": 0.2}[data["RestingECG"]]
   z -= 0.02 * (data["MaxHR"] - 140)
   z += 0.9 if data["ExerciseAngina"] == "Y" else 0.0
   z += 0.5 * data["Oldpeak"]
   z += {"Up": -0.6, "Flat": 0.7, "Down": 0.5}[data["ST_Slope"]]
   return 1 / (1 + math.exp(-z))
def risk_level(score):
   """Convert a probability into a text level."""
   if score < 0.35:
      return "Low Risk"
   if score < 0.65:
      return "Moderate Risk"
   return "High Risk"
