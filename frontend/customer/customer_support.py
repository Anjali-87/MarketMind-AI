import streamlit as st
from utils.api import post_api


def render():

    st.title("🎧 Customer Support")

    st.write(
        "Get help with products, orders, payments, and marketplace policies."
    )

    st.divider()

    category = st.selectbox(
        "Select Support Category",
        ["Products", "Orders", "Returns", "Payments", "Other"],
        key="support_category"
    )

    question = st.text_area(
        "How can we help you?",
        placeholder="Type your question here...",
        height=120,
        key="support_question"
    )

    if st.button("Submit Question", use_container_width=True):

        if not question.strip():
            st.warning("Please enter your question.")
            return

        st.session_state["support_ticket"] = {
            "category": category,
            "question": question.strip()
        }

        st.success("Your support question has been submitted.")

    if "support_ticket" in st.session_state:

        ticket = st.session_state["support_ticket"]

        st.divider()
        st.subheader("📋 Your Support Request")

        st.write(f"**Category:** {ticket['category']}")
        st.write(f"**Question:** {ticket['question']}")

        st.info(
            "AI support integration is pending. "
            "Your question is currently stored in this session only."
        )

    st.divider()

    st.subheader("Frequently Asked Questions")

    with st.expander("How can I track my order?"):
        st.write("Open Order Tracking and enter your Order ID.")

    with st.expander("How can I compare products?"):
        st.write("Open Product Comparison and select two products.")

    with st.expander("How can I save favourite products?"):
        st.write("Open Product Discovery and click Add to Wishlist.")

    with st.expander("How can I contact marketplace support?"):
        st.write("Submit your question using the support form above.")

    st.caption("MarketMind AI | Customer Support")