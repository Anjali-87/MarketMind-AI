import streamlit as st
from utils.api import get_api


def render():

    st.title("📦 Order Tracking")
    st.write("Track your marketplace orders.")

    order_id = st.text_input(
        "Enter Order ID",
        placeholder="Example: 1",
        key="customer_order_id"
    )

    if st.button("Track Order", key="track_order_button"):

        if not order_id.strip():
            st.warning("Please enter an Order ID.")
            return

        result = get_api(f"/orders/{order_id.strip()}")

        if not result:
            st.error("Order not found or information unavailable.")
            return

        if not isinstance(result, dict):
            st.error("Unexpected order information received.")
            return

        st.divider()
        st.subheader("📋 Order Details")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Order ID", result.get("order_id", order_id))
            st.metric("Customer ID", result.get("customer_id", "N/A"))

        with col2:
            st.metric("Order Status", result.get("status", "Unknown"))
            st.metric(
                "Total Amount",
                f"₹{result.get('total_amount', 0)}"
            )

        st.divider()

        st.subheader("Delivery Information")

        st.write(
            f"**Order Date:** {result.get('order_date', 'N/A')}"
        )

        st.write(
            f"**Payment Status:** {result.get('payment_status', 'N/A')}"
        )

        status = str(result.get("status", "")).lower()

        if status in ["delivered", "completed"]:
            st.success("Your order has been delivered!")
        elif status in ["shipped", "out_for_delivery"]:
            st.info("Your order is on its way!")
        elif status in ["cancelled", "canceled"]:
            st.error("This order has been cancelled.")
        elif status:
            st.warning(f"Current order status: {status.title()}")
        else:
            st.info("Order status is not available.")

    st.caption("MarketMind AI | Customer Order Tracking")