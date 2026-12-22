import streamlit as st
from utils.api import get_api


def render():

    st.title("Order Tracking")

    st.write("Track your marketplace orders.")

    order_id = st.text_input("Enter Order ID")

    if st.button("Track Order"):

        if order_id:

            result = get_api(f"/orders/{order_id}")

            if result is not None:
                st.subheader("Order Details")
                st.json(result)

            else:
                st.warning("Order information is unavailable.")

        else:
            st.warning("Please enter an Order ID.")

    st.caption("Demo interface. No real orders are placed.")