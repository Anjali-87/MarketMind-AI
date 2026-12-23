import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("My Inventory")

    st.write("Monitor your product stock.")

    response = get_api("/inventory/")

    inventory = response.get("inventory", []) if response else []


    show_table(inventory)

    st.info(
        "Inventory information must be filtered "
        "by the authenticated seller."
    )