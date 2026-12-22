import streamlit as st
from utils.api import get_api


def render():

    st.title("Product Comparison")

    st.write("Compare two products.")

    col1, col2 = st.columns(2)

    with col1:
        product_a = st.text_input("Product A ID")

    with col2:
        product_b = st.text_input("Product B ID")

    if st.button("Compare Products"):

        if product_a and product_b:

            a = get_api(f"/products/{product_a}")
            b = get_api(f"/products/{product_b}")

            if a is not None and b is not None:

                st.subheader("Comparison Results")

                left, right = st.columns(2)

                with left:
                    st.markdown("### Product A")
                    st.json(a)

                with right:
                    st.markdown("### Product B")
                    st.json(b)

        else:
            st.warning("Enter both product IDs.")