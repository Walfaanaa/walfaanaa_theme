
# EGSA2025 PLC - Advertisement / Information Page

import streamlit as st
import requests

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="EGSA2025 PLC | Walfaanaa",
    page_icon="🌟",
    layout="wide"
)

# --------------------------------------------------
# Load Central Walfaanaa Theme
# --------------------------------------------------
THEME_URL = (
    "https://raw.githubusercontent.com/"
    "Walfaanaa/walfaanaa_theme/main/style.css"
)

@st.cache_data(ttl=300)
def load_walfaanaa_theme():
    response = requests.get(THEME_URL, timeout=15)
    response.raise_for_status()
    return response.text

try:
    css = load_walfaanaa_theme()
    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )
except requests.RequestException:
    st.warning("Central Walfaanaa theme unavailable. Using default styling.")

# --------------------------------------------------
# Hero Section
# --------------------------------------------------
st.title("🌟 Welcome to EGSA2025 PLC")
st.subheader("Empowering the New Generation of Investors")

st.markdown(
    """
    <div style="text-align:center; padding:20px;">
        <img
            src="https://github.com/Walfaanaa/EGSA/blob/main/EGSA%20Logo.png?raw=true"
            style="width:100%; max-width:600px; border-radius:18px;"
        >
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# About EGSA2025
# --------------------------------------------------
st.header("About EGSA2025")

st.markdown("""
EGSA2025 PLC is a modern member-based platform that brings together
individuals to **grow together, access loans, and benefit from shared opportunities**.

**Our Mission:**
- Provide accessible and fair opportunities for our members.
- Foster a strong, engaged financial community.
- Build sustainable growth and value for everyone involved.

**Our Vision:**

To be the leading platform for financial empowerment among the new generation.
""")

st.divider()

# --------------------------------------------------
# Financial Strategy
# --------------------------------------------------
st.header("📘 EGSA Financial Strategy & Investment Principle")

st.markdown("""
The principle guiding financially successful institutions is the use of structured systems
rather than emotional or spontaneous decision-making. In alignment with this philosophy,
EGSA has adopted a system-driven approach as the foundation for its present and future operations.

Building a strong internal financial system is considered an effective strategy for ensuring
long-term organizational growth and stability.

A central component of this system is the investment-focused financial principle.
Sustainable wealth is generated not merely through saving but through **strategic investment**.

EGSA implements a disciplined financial allocation structure:
""")

# Financial Allocation Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Investment", "80%")

with col2:
    st.metric("Savings & Emergency", "20%")

with col3:
    st.metric("Non-productive Expenses", "0%")

st.divider()

# --------------------------------------------------
# Member Benefits
# --------------------------------------------------
st.header("Why Join EGSA2025?")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("👥 Exclusive Membership")
    st.write("Join a growing community of active and engaged members.")

with col2:
    st.subheader("💰 Access to Loans")
    st.write("Members can access fair and flexible loans from our pooled resources.")

with col3:
    st.subheader("🤝 Shared Benefits")
    st.write("Enjoy bonuses and opportunities as the company grows.")

st.divider()

# --------------------------------------------------
# Contact Section
# --------------------------------------------------
st.header("Become a Member Today!")

st.markdown("""
📞 **Phone:** +251912861288

📧 **Email:** walfanamegersa3@gmail.com
""")

if st.button("📩 Contact Us / Join Now"):
    st.success(
        "Thank you for your interest! "
        "Please contact us via phone or email."
    )

st.caption("© EGSA2025 PLC | Powered by Walfaanaa Digital Platform")
