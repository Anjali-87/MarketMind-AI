import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("Seller Management")

    st.write("Monitor marketplace seller performance.")

    # Fetch sellers from backend API
    response = get_api("/sellers/")

    # Extract seller records from API response
    if isinstance(response, dict):
        sellers = response.get("sellers", [])
    else:
        sellers = response

    # Display seller count
    st.metric("Total Sellers", len(sellers) if sellers else 0)

    # Display seller records
    if sellers:
        st.subheader("Seller Details")
        show_table(sellers)
    else:
        st.warning("No seller records available.")

    st.subheader("Seller Performance")

    st.info(
        "Detailed sales and fulfilment analytics "
        "will be added in the next development phase."
    )