import streamlit as st
from utils.api import get_api

CATEGORY_IMAGES = {
    "electronics": "https://images.unsplash.com/photo-1498049794561-7780e7231661?w=500",
    "fashion": "https://images.unsplash.com/photo-1445205170230-053b83016050?w=500",
    "clothing": "https://images.unsplash.com/photo-1445205170230-053b83016050?w=500",
    "home": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=500",
    "groceries": "https://images.unsplash.com/photo-1542838132-92c53300491e?w=500",
    "books": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=500",
    "default": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500"
}


def get_product_image(product):

    image_url = product.get("image_url") or product.get("image")

    if image_url:
        return image_url

    category = str(product.get("category", "")).lower()

    for keyword, image in CATEGORY_IMAGES.items():
        if keyword != "default" and keyword in category:
            return image

    return CATEGORY_IMAGES["default"]


def render():

    st.title("🛍️ Product Discovery")
    st.write("Discover and shop products from our marketplace.")

    search = st.text_input(
        "🔍 Search Products",
        placeholder="Search by product name or category...",
        key="customer_product_search"
    )

    response = get_api("/products/")

    if isinstance(response, dict):
        products = response.get("products", response.get("items", []))
    elif isinstance(response, list):
        products = response
    else:
        products = []

    if not products:
        st.warning("No products available right now.")
        return

    if search:
        products = [
            product for product in products
            if search.lower() in str(product).lower()
        ]

    st.subheader(f"Available Products ({len(products)})")

    if not products:
        st.info("No matching products found.")
        return

    if "wishlist" not in st.session_state:
        st.session_state.wishlist = []

    columns = st.columns(3)

    for index, product in enumerate(products):

        with columns[index % 3]:

            image_url = get_product_image(product)

            st.image(image_url, use_container_width=True)

            st.markdown(
                f"**{product.get('product_name', 'Unnamed Product')}**"
            )

            st.caption(
                f"Category: {product.get('category', 'General')}"
            )

            price = product.get(
                "price",
                product.get("unit_price_inr", 0)
            )

            st.markdown(f"### ₹{price}")

            rating = product.get("product_rating")

            if rating is not None:
                st.write(f"⭐ Rating: {rating}")

            product_id = product.get("product_id", index)

            if st.button(
                "♡ Add to Wishlist",
                key=f"wishlist_{product_id}",
                use_container_width=True
            ):

                existing_ids = [
                    item.get("product_id")
                    for item in st.session_state.wishlist
                ]

                if product.get("product_id") not in existing_ids:
                    st.session_state.wishlist.append(product)
                    st.success("Product added to wishlist!")
                else:
                    st.info("Product already in wishlist.")

            st.divider()