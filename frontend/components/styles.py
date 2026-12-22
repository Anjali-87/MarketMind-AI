import streamlit as st


def apply_styles():

    st.markdown("""
    <style>

    /* Main Theme */

    :root {
        --porcelain: #F3EFE6;
        --sand: #D9BDA3;
        --charcoal: #30333A;
        --border: #E2DDD4;
        --white: #FFFFFF;
    }

    /* Main Background */

    .stApp {
        background-color: var(--porcelain);
        color: var(--charcoal);
    }

    /* Sidebar */

    [data-testid="stSidebar"] {
        background-color: var(--porcelain);
        border-right: 1px solid var(--border);
    }

    /* Headings */

    h1, h2, h3, h4 {
        color: var(--charcoal);
        font-weight: 650;
    }

    /* Paragraphs */

    p, label, span {
        color: var(--charcoal);
    }

    /* Metric Cards */

    div[data-testid="stMetric"] {
        background-color: var(--white);
        padding: 18px;
        border-radius: 14px;
        border: 1px solid var(--border);
    }

    /* Buttons */

    .stButton > button {
        background-color: var(--sand);
        color: var(--charcoal);
        border: 1px solid var(--border);
        border-radius: 10px;
        font-weight: 600;
        padding: 8px 18px;
    }

    .stButton > button:hover {
        background-color: var(--porcelain);
        border: 1px solid var(--sand);
        color: var(--charcoal);
    }

    /* Input Fields */

    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background-color: var(--white);
        border-radius: 8px;
        border: 1px solid var(--border);
        color: var(--charcoal);
    }

    /* Select Boxes */

    div[data-baseweb="select"] {
        background-color: var(--white);
        border-radius: 8px;
    }

    /* Login Card */

    .login-card {
        background-color: var(--sand);
        padding: 35px;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 25px;
    }

    .login-card h1 {
        color: var(--charcoal);
        font-size: 42px;
    }

    .login-card p {
        color: var(--charcoal);
    }

    /* General Cards */

    .custom-card {
        background-color: var(--white);
        padding: 22px;
        border-radius: 14px;
        border: 1px solid var(--border);
        margin-bottom: 15px;
    }

    .custom-card h3 {
        color: var(--charcoal);
    }

    </style>
    """, unsafe_allow_html=True)