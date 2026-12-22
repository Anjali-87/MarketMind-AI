import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("My Products")

    st.write("View your listed products.")

    products = get_api("/seller/products/")

    show_table(products)

    st.info(
        "The backend must return only products "
        "belonging to the authenticated seller."
    )