import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("Seller Management")

    st.write("Monitor marketplace seller performance.")

    sellers = get_api("/sellers/")

    show_table(sellers)

    st.subheader("Seller Performance")

    st.info(
        "Seller ratings, sales, fulfilment, and performance "
        "details will appear after the seller API is connected."
    )