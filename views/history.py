
"""Prediction history page (reads from the database)."""
import json

import pandas as pd
import streamlit as st

from database.db import get_predictions


def render():
    st.title("Prediction History")
    rows = get_predictions(st.session_state.user["id"])
    if not rows:
        st.info("No predictions yet. Make one on the Risk Prediction page.")
        return

    table = pd.DataFrame(
        [
            {
                "Date": row["created_at"],
                "Risk %": round(row["risk_score"] * 100, 1),
                "Level": row["risk_level"],
                **json.loads(row["inputs"]),
            }
            for row in rows
        ]
    )
    st.dataframe(table)
    st.caption(f"Total predictions: {len(table)}")