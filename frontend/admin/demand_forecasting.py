import streamlit as st
from utils.api import get_api


def render():

    st.title("Demand Forecasting")

    st.write("Predict future product demand.")

    horizon = st.selectbox(
        "Forecast Period",
        [7, 30, 90],
        format_func=lambda x: f"Next {x} Days"
    )

    product_id = st.text_input("Product ID")

    if st.button("Generate Forecast"):

        st.info(
            f"Selected forecast period: {horizon} days."
        )

        st.warning(
            "Connect this page to your actual forecasting API. "
            "The endpoint and request format must match your backend."
        )

    st.subheader("Forecast Insights")

    st.markdown("""
    - Predicted product demand
    - Expected inventory requirements
    - Demand trends
    - Forecast confidence
    - Model performance
    """)