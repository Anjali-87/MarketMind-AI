import streamlit as st
import pandas as pd

from utils.api import get_api, post_api


def render():

    st.title("Replenishment Planning")

    st.write("Plan inventory replenishment using current stock levels.")

    # Fetch backend data
    inventory_response = get_api("/inventory/")
    products_response = get_api("/products/")

    inventory = (
        inventory_response.get("inventory", [])
        if isinstance(inventory_response, dict)
        else []
    )

    products = (
        products_response.get("products", [])
        if isinstance(products_response, dict)
        else []
    )

    # Map product IDs to product names
    product_names = {
        product["product_id"]: product["product_name"]
        for product in products
    }

    if not inventory:

        st.info("No inventory records available.")

        return

    # Generate replenishment recommendations
    recommendations = []

    for item in inventory:

        product_id = item["product_id"]
        current_stock = item["stock"]
        minimum_stock = item["minimum_stock"]

        reorder_quantity = max(
            0,
            minimum_stock - current_stock
        )

        recommendations.append({
            "Product ID": product_id,
            "Product": product_names.get(
                product_id,
                "Unknown Product"
            ),
            "Current Stock": current_stock,
            "Minimum Stock": minimum_stock,
            "Suggested Reorder": reorder_quantity,
            "Status": (
                "Review Required"
                if reorder_quantity > 0
                else "Stock Sufficient"
            )
        })

    st.subheader("Inventory Replenishment Overview")

    dataframe = pd.DataFrame(recommendations)

    st.dataframe(
        dataframe,
        use_container_width=True,
        hide_index=True
    )

    # Human review
    st.divider()

    st.subheader("Replenishment Recommendation Review")

    product_options = {
        f"{item['Product']} (ID: {item['Product ID']})":
        item
        for item in recommendations
        if item["Suggested Reorder"] > 0
    }

    if product_options:

        selected_product = st.selectbox(
            "Select Product",
            list(product_options.keys())
        )

        selected_item = product_options[selected_product]

        decision = st.selectbox(
            "Review Decision",
            ["Pending", "Approved", "Rejected"]
        )

        if st.button("Submit Review"):

            response = post_api(
                "/audit/",
                {
                    "action": "Inventory Replenishment Review",
                    "product_id": selected_item["Product ID"],
                    "decision": decision,
                    "explanation": (
                        f"Current stock: {selected_item['Current Stock']}. "
                        f"Minimum stock: {selected_item['Minimum Stock']}. "
                        f"Suggested reorder: {selected_item['Suggested Reorder']}."
                    ),
                    "status": decision
                }
            )

            if response and response.get("success"):
                st.success("Replenishment review saved successfully!")

    else:

        st.success("No products currently require replenishment.")

    st.warning(
        "Recommendations are advisory. "
        "No purchase orders are automatically created."
    )