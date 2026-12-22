import streamlit as st
from utils.api import post_api


def render():

    st.title("AI Insights")

    st.write("AI-powered marketplace operational assistant.")

    question = st.text_area(
        "Ask Shopwise AI",
        placeholder="Which products may experience stock shortages?"
    )

    if st.button("Generate AI Insight"):

        if question.strip():

            st.info(
                "Connect the AI agent endpoint to generate "
                "a response with supporting evidence."
            )

        else:
            st.warning("Please enter your question.")

    st.subheader("AI Capabilities")

    st.markdown("""
    - Product demand analysis
    - Inventory risk detection
    - Seller performance insights
    - Replenishment recommendations
    - Operational decision support
    """)