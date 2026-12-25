import streamlit as st

st.set_page_config(page_title="JOBify | Welcome", page_icon="💼", layout="centered")

# ---------- which page to show ----------
if "page" not in st.session_state:
    st.session_state.page = "home"


def go(page):
    st.session_state.page = page


# ---------- styling ----------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

html, body, .stApp, [data-testid="stAppViewContainer"] {
    background: linear-gradient(160deg, #0b1230 0%, #1a2358 55%, #232a6b 100%);
    background-attachment: fixed;
    font-family: 'Poppins', sans-serif;
    color: #ffffff;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { max-width: 860px; padding-top: 2rem; padding-bottom: 3rem; }

.topbar { display:flex; justify-content:space-between; align-items:center;
    background:rgba(255,255,255,0.06); border:1px solid rgba(255,255,255,0.12);
    border-radius:16px; padding:1rem 1.5rem; }
.brand { font-size:1.4rem; font-weight:700; color:#4da3ff; }
.tag { font-size:.9rem; color:#dbe4ff; }

.hero { text-align:center; margin:5rem 0 4rem; }
.hero h1 { font-size:clamp(2.4rem,6vw,3.6rem); font-weight:700; margin:0; }
.hero h1 span { color:#4da3ff; }
.hero .line1 { font-size:1.2rem; margin:1.2rem 0 .6rem; color:#e6ecff; }
.hero .line1 b { color:#8cc4ff; }
.hero .line2 { font-size:.95rem; color:#c3cdf0; }

.section-title { font-size:1.3rem; font-weight:600; margin:0 0 1rem; }
.cards { display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:1rem; }
.card { background:rgba(255,255,255,0.06); border:1px solid rgba(255,255,255,0.12);
    border-radius:16px; padding:1.8rem 1.2rem; text-align:center; }
.card .icon { font-size:1.8rem; }
.card h4 { color:#6db6ff; font-size:1rem; font-weight:600; margin:.8rem 0 .5rem; }
.card p { font-size:.8rem; line-height:1.6; color:#c3cdf0; margin:0; }

.cta { text-align:center; margin:4.5rem 0 1.5rem; }
.cta h2 { font-size:1.8rem; font-weight:700; margin:0 0 .6rem; }
.cta p { color:#c3cdf0; font-size:.95rem; }

.stButton > button, .stFormSubmitButton > button {
    background:linear-gradient(90deg,#3b82f6,#6366f1); color:#fff; border:none;
    border-radius:10px; padding:.6rem 1.2rem; font-weight:500; }
.stButton > button:hover, .stFormSubmitButton > button:hover { filter:brightness(1.12); color:#fff; }

[data-testid="stForm"] { background:rgba(255,255,255,0.06); border:1px solid rgba(255,255,255,0.12); border-radius:16px; }
[data-testid="stWidgetLabel"] p { color:#e6ecff; }
div[data-baseweb="input"], div[data-baseweb="base-input"] { background:rgba(255,255,255,0.08); border-radius:10px; }
div[data-baseweb="input"] input { color:#ffffff; }
.page-title { font-size:2rem; font-weight:700; margin:2rem 0 .3rem; }
.sub { color:#c3cdf0; margin-bottom:1rem; }
.footer { text-align:center; color:#9fb0e8; font-size:.8rem; margin-top:4rem; }
</style>
""",
    unsafe_allow_html=True,
)


# ---------- home page ----------
def home():
    st.markdown(
        """
<div class="topbar">
  <div class="brand">💼 JOBify</div>
  <div class="tag">Your Career Journey Starts Here 🚀</div>
</div>
<div class="hero">
  <h1>Welcome to <span>JOBify</span></h1>
  <p class="line1">Where you meet your <b>first job.</b></p>
  <p class="line2">Discover opportunities. Build your skills. Take the first step towards your dream career.</p>
</div>
<div class="section-title">✨ Why Choose JOBify?</div>
<div class="cards">
  <div class="card"><div class="icon">🔍</div><h4>Find Opportunities</h4>
    <p>Explore job opportunities that match your skills and interests.</p></div>
  <div class="card"><div class="icon">🚀</div><h4>Start Your Career</h4>
    <p>Take your first step into the professional world with confidence.</p></div>
  <div class="card"><div class="icon">🎯</div><h4>Achieve Your Goals</h4>
    <p>Connect your ambitions with the right career opportunities.</p></div>
</div>
<div class="cta">
  <h2>Ready to Begin?</h2>
  <p>Join JOBify and make your career dreams happen.</p>
</div>
""",
        unsafe_allow_html=True,
    )

    _, mid, _ = st.columns([1, 1.3, 1])
    with mid:
        st.button("✨ Sign Up - New User", width="stretch", on_click=go, args=("signup",))
        st.button("🔐 Sign In - Existing User", width="stretch", on_click=go, args=("signin",))

    st.markdown('<div class="footer">© 2026 JOBify | Empowering Your Career Journey 💙</div>', unsafe_allow_html=True)


# ---------- sign up page ----------
def signup():
    st.button("⬅ Back", on_click=go, args=("home",))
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

    st.button("Already have an account? Sign in", on_click=go, args=("signin",))


# ---------- sign in page ----------
def signin():
    st.button("⬅ Back", on_click=go, args=("home",))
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

    st.button("New here? Create an account", on_click=go, args=("signup",))


# ---------- show the right page ----------
if st.session_state.page == "home":
    home()
elif st.session_state.page == "signup":
    signup()
else:
    signin()