import streamlit as st
from components.metric_cards import show_metrics


def render_customer_dashboard():

    st.title("Customer Dashboard")

    st.write(
        "Welcome to Shopwise AI. "
        "Discover products and make smarter shopping decisions."
    )

    show_metrics([
        ("Products", "Explore", "Marketplace"),
        ("Wishlist", "Saved", "Your products"),
        ("Orders", "Track", "Your purchases")
    ])

    st.subheader("Your Shopping Experience")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="custom-card">
            <h3>Product Discovery</h3>
            <p>Find products from the marketplace.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="custom-card">
            <h3>Smart Comparison</h3>
            <p>Compare products before purchasing.</p>
        </div>
        """, unsafe_allow_html=True)