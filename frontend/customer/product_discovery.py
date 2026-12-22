import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("Product Discovery")

    st.write("Discover products available in the marketplace.")

    search = st.text_input("Search Products")

    products = get_api("/products/")

    if isinstance(products, dict):
        products = products.get("items", products.get("products", []))

    if products is not None:

        if search:
            products = [
                p for p in products
                if search.lower() in str(p).lower()
            ]

        show_table(products)

    else:
        st.info("Product catalogue is currently unavailable.")