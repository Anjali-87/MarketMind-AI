import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("Order Monitoring")

    st.write("Monitor marketplace order activity.")

    orders = get_api("/orders/")

    show_table(orders)

    st.info(
        "Order information requires the corresponding "
        "FastAPI endpoint."
    )