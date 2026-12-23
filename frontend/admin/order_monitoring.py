import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("Order Monitoring")

    st.write("Monitor marketplace order activity.")

    response = get_api("/orders/")

    if isinstance(response, dict):
        orders = response.get("orders", [])
    else:
        orders = response

    if orders:
        st.metric("Total Orders", len(orders))

        st.subheader("Order Details")
        show_table(orders)
    else:
        st.warning("No order records available.")