import streamlit as st
from theme import apply_theme

st.set_page_config(page_title="Sign up | JOBify", page_icon="💼", layout="centered")
apply_theme()

if st.button("⬅ Back"):
    st.switch_page("landingpage.py")

st.markdown('<div class="page-title">✨ Create your account</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Takes less than a minute.</div>', unsafe_allow_html=True)

with st.form("signup"):
    name = st.text_input("Full name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Create account")

if submitted:
    if not (name and email and password):
        st.error("Fill in every field to continue.")
    else:
        # TODO: save the user in your database / Django backend here.
        st.success("Account created. You can sign in now.")

if st.button("Already have an account? Sign in"):
    st.switch_page("pages/signin.py")