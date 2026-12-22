import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("My Orders")

    st.write("View orders containing your products.")

    orders = get_api("/seller/orders/")

    show_table(orders)

    st.info(
        "Only orders associated with the signed-in seller "
        "should be returned by the backend."
    )