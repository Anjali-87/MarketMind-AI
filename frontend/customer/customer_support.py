import streamlit as st
from utils.api import post_api


def render():

    st.title("Customer Support")

    st.write("Ask questions about products, orders, and policies.")

    category = st.selectbox(
        "Select Category",
        ["Products", "Orders", "Returns", "Payments", "Other"]
    )

    question = st.text_area("Enter Your Question")

    if st.button("Submit Question"):

        if question.strip():

            st.success("Your question has been captured.")

            st.info(
                "Connect your AI support endpoint to generate "
                "an answer using the knowledge base."
            )

        else:
            st.warning("Please enter your question.")