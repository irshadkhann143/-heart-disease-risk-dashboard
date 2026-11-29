
"""Login page."""
import os
import streamlit as st
from auth.auth_utils import login_user
MAX_ATTEMPTS = int(os.getenv("MAX_LOGIN_ATTEMPTS", "5"))
def render():
   st.markdown("<h3 style='text-align:center'>Login</h3>", unsafe_allow_html=True)
   if st.session_state.get("signup_success"):
      st.success("Account created! Please log in.")
      st.session_state.signup_success = False
   attempts = st.session_state.get("failed_attempts", 0)
   if attempts >= MAX_ATTEMPTS:
      st.error("Too many failed attempts. Please reload the page and try again.")
      return
   with st.form("login_form"):
      identifier = st.text_input("Username or Email")
      password = st.text_input("Password", type="password")
      submitted = st.form_submit_button("Login")
   if submitted:
      success, message, user = login_user(identifier, password)
      if success:
      # Never keep the password hash in the session.
        st.session_state.user = {
           "id": user["id"],
           "full_name": user["full_name"],
           "username": user["username"],
           "email": user["email"],
        }
        st.session_state.logged_in = True
        st.session_state.failed_attempts = 0
        st.rerun()
      else:
        st.session_state.failed_attempts = attempts + 1
        st.error(message)
   st.write("Don't have an account?")
   if st.button("Go to Sign Up"):
     st.session_state.auth_page = "signup"
     st.rerun()
