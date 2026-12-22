import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("Product Management")

    st.write("Manage marketplace product information.")

    products = get_api("/products/")

    if isinstance(products, dict):
        products = products.get("items", products.get("products", []))

    show_table(products)

    st.info(
        "Product creation, editing, and deletion require "
        "matching protected backend endpoints."
    )