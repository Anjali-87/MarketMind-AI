import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("Payment Management")

    st.write("Monitor marketplace payment transactions.")

    response = get_api("/payments/")

    if isinstance(response, dict):
        payments = response.get("payments", [])
    else:
        payments = response

    if payments:

        st.metric("Total Payments", len(payments))

        st.subheader("Payment Transactions")

        show_table(payments)

        successful = sum(
            1 for payment in payments
            if payment["payment_status"].lower() == "success"
        )

        st.metric("Successful Payments", successful)

    else:
        st.warning("No payment records available.")