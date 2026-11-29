
"""Entry point. Run with:  streamlit run app.py"""
import streamlit as st

from database.db import init_db
from views import about, eda, history, home, login, predict, signup

st.set_page_config(page_title="Heart Risk Predictor", layout="wide")

PAGES = {
    "Home": home.render,
    "Data Explorer": eda.render,
    "Risk Prediction": predict.render,
    "Prediction History": history.render,
    "About": about.render,
}


def init_session():
    defaults = {
        "logged_in": False,
        "user": None,
        "auth_page": "login",
        "failed_attempts": 0,
        "signup_success": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def show_auth():
    _, middle, _ = st.columns([1, 1.2, 1])
    with middle:
        st.markdown(
            "<h1 style='text-align:center'>Heart Risk Predictor</h1>",
            unsafe_allow_html=True,
        )
        if st.session_state.auth_page == "login":
            login.render()
        else:
            signup.render()


def show_dashboard():
    user = st.session_state.user
    st.sidebar.title("Heart Risk Predictor")
    st.sidebar.write(f"Logged in as **{user['username']}**")
    choice = st.sidebar.radio("Navigation", list(PAGES))
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.user = None
        st.session_state.auth_page = "login"
        st.rerun()
    PAGES[choice]()


def main():
    init_db()
    init_session()
    if st.session_state.logged_in and st.session_state.user:
        show_dashboard()
    else:
        show_auth()


main()