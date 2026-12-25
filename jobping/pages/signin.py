import streamlit as st
from theme import apply_theme

st.set_page_config(page_title="Sign in | JOBify", page_icon="💼", layout="centered")
apply_theme()

if st.button("⬅ Back"):
    st.switch_page("landingpage.py")

st.markdown('<div class="page-title">🔐 Welcome back</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Sign in to see jobs picked for you.</div>', unsafe_allow_html=True)

with st.form("signin"):
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Sign in")

if submitted:
    if not (email and password):
        st.error("Enter your email and password.")
    else:
        # TODO: check the credentials against your database / Django backend here.
        st.success("Signed in.")

if st.button("New here? Create an account"):
    st.switch_page("pages/signup.py")