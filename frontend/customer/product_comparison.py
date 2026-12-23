import streamlit as st
from utils.api import get_api


def render():

    st.title("⚖️ Product Comparison")
    st.write("Compare products before making your purchase.")

    response = get_api("/products/")

    if isinstance(response, dict):
        products = response.get("products", response.get("items", []))
    elif isinstance(response, list):
        products = response
    else:
        products = []

    if not products:
        st.warning("Product catalogue is unavailable.")
        return

    product_options = {
        f"{p.get('product_name', 'Product')} ({p.get('product_id')})": p
        for p in products
    }

    names = list(product_options.keys())

    if len(names) < 2:
        st.warning("At least two products are required.")
        return

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Product A")
        selected_a = st.selectbox(
            "Select first product",
            names,
            key="compare_product_a"
        )

    with col2:
        st.subheader("Product B")
        selected_b = st.selectbox(
            "Select second product",
            names,
            index=1,
            key="compare_product_b"
        )

    if selected_a == selected_b:
        st.warning("Please select two different products.")
        return

    a = product_options[selected_a]
    b = product_options[selected_b]

    price_a = float(a.get("price", a.get("unit_price_inr", 0)) or 0)
    price_b = float(b.get("price", b.get("unit_price_inr", 0)) or 0)

    rating_a = float(a.get("product_rating") or 0)
    rating_b = float(b.get("product_rating") or 0)

    st.divider()
    st.subheader("Comparison Results")

    left, right = st.columns(2)

    with left:
        st.markdown(f"### {a.get('product_name', 'Product A')}")
        st.write(f"Product ID: {a.get('product_id')}")
        st.write(f"Category: {a.get('category', 'N/A')}")
        st.markdown(f"## ₹{price_a:,.2f}")
        st.write(f"⭐ Rating: {rating_a or 'Not available'}")

    with right:
        st.markdown(f"### {b.get('product_name', 'Product B')}")
        st.write(f"Product ID: {b.get('product_id')}")
        st.write(f"Category: {b.get('category', 'N/A')}")
        st.markdown(f"## ₹{price_b:,.2f}")
        st.write(f"⭐ Rating: {rating_b or 'Not available'}")

    st.divider()
    st.subheader("Comparison Summary")

    if price_a < price_b:
        st.success(f"{a.get('product_name')} is cheaper by ₹{price_b - price_a:,.2f}.")
    elif price_b < price_a:
        st.success(f"{b.get('product_name')} is cheaper by ₹{price_a - price_b:,.2f}.")
    else:
        st.info("Both products have the same price.")

    if rating_a > rating_b:
        st.info(f"{a.get('product_name')} has the higher rating.")
    elif rating_b > rating_a:
        st.info(f"{b.get('product_name')} has the higher rating.")
    else:
        st.info("Both products have equal ratings or no ratings.")