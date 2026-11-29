
"""Sign up page."""
import streamlit as st
from auth.auth_utils import register_user
def render():
   st.markdown("<h3 style='text-align:center'>Create Account</h3>", unsafe_allow_html=True)
   with st.form("signup_form"):
      full_name = st.text_input("Full Name")
      username = st.text_input("Username", help="3-20 characters: letters, numbers, _")
      email = st.text_input("Email")
      password = st.text_input(
            "Password",
            type="password",
            max_chars=64,
            help="8+ characters with uppercase, lowercase and a number",
        )
      confirm_password = st.text_input("Confirm Password", type="password", max_chars=64)
      submitted = st.form_submit_button("Sign Up")
   if submitted:
      success, messages = register_user(
          full_name, username, email, password, confirm_password
        )
      if success:
         st.session_state.signup_success = True
         st.session_state.auth_page = "login"
         st.rerun()
      else:
          for message in messages:
            st.error(message)
   st.write("Already have an account?")
   if st.button("Go to Login"):
      st.session_state.auth_page = "login"
      st.rerun()
