import streamlit as st

from auth.authentication import show_authentication, logout
from components.styles import apply_styles
from components.navigation import render_navigation

from customer.dashboard import render_customer_dashboard
from admin.dashboard import render_admin_dashboard
from seller.dashboard import render_seller_dashboard

st.set_page_config(
    page_title="Shopwise AI",
    page_icon="🛍️",
    layout="wide"
)

apply_styles()

if "user" not in st.session_state:
    st.session_state.user = None

if not st.session_state.user:
    show_authentication()

else:
    user = st.session_state.user

    with st.sidebar:
        st.markdown("# Shopwise AI")
        st.caption("AI-Powered Marketplace Assistant")
        st.divider()

        st.write(f"Welcome, **{user['name']}**")
        st.caption(f"Role: {user['role'].title()}")

        if st.button("Logout", use_container_width=True):
            logout()
            st.rerun()

    page = render_navigation(user["role"])

    if user["role"] == "customer":
        if page == "Overview":
            render_customer_dashboard()
        else:
            from customer import (
                product_discovery, product_comparison,
                wishlist, order_tracking, customer_support
            )

            routes = {
                "Product Discovery": product_discovery,
                "Product Comparison": product_comparison,
                "Wishlist": wishlist,
                "Order Tracking": order_tracking,
                "Customer Support": customer_support
            }

            routes[page].render()

    elif user["role"] == "admin":
        if page == "Overview":
            render_admin_dashboard()
        else:
            from admin import (
                product_management, inventory_management,
                demand_forecasting, replenishment_planning,
                seller_management, order_monitoring,
                ai_insights, what_if_analysis, audit_review
            )

            routes = {
                "Product Management": product_management,
                "Inventory Management": inventory_management,
                "Demand Forecasting": demand_forecasting,
                "Replenishment Planning": replenishment_planning,
                "Seller Management": seller_management,
                "Order Monitoring": order_monitoring,
                "AI Insights": ai_insights,
                "What-if Analysis": what_if_analysis,
                "Audit & Review": audit_review
            }

            routes[page].render()

    elif user["role"] == "seller":
        if page == "Overview":
            render_seller_dashboard()
        else:
            from seller import (
                product_management, inventory_management,
                order_management, seller_analytics
            )

            routes = {
                "My Products": product_management,
                "My Inventory": inventory_management,
                "My Orders": order_management,
                "Seller Analytics": seller_analytics
            }

            routes[page].render()