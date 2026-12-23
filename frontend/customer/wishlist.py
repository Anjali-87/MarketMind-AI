import streamlit as st


def render():

    st.title("❤️ My Wishlist")
    st.write("Your favourite marketplace products.")

    if "wishlist" not in st.session_state:
        st.session_state.wishlist = []

    wishlist = st.session_state.wishlist

    st.subheader(f"Saved Products ({len(wishlist)})")

    if wishlist:

        for index, product in enumerate(wishlist):

            col1, col2 = st.columns([1, 3])

            with col1:

                image_url = (
                    product.get("image_url")
                    or product.get("image")
                )

                if not image_url:
                    image_url = (
                        "https://images.unsplash.com/"
                        "photo-1523275335684-37898b6baf30?w=500"
                    )

                st.image(image_url, use_container_width=True)

            with col2:

                st.markdown(
                    f"### {product.get('product_name', 'Product')}"
                )

                st.write(
                    f"Category: {product.get('category', 'General')}"
                )

                price = product.get(
                    "price",
                    product.get("unit_price_inr", 0)
                )

                st.markdown(f"**Price: ₹{price}**")

                rating = product.get("product_rating")

                if rating is not None:
                    st.write(f"⭐ Rating: {rating}")

                if st.button(
                    "Remove from Wishlist",
                    key=f"remove_wishlist_{index}"
                ):

                    st.session_state.wishlist.pop(index)
                    st.rerun()

            st.divider()

    else:

        st.info("Your wishlist is empty. Explore products and add your favourites!")