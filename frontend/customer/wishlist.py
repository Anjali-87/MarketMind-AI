import streamlit as st


def render():

    st.title("My Wishlist")

    if "wishlist" not in st.session_state:
        st.session_state.wishlist = []

    product = st.text_input("Product Name or ID")

    if st.button("Add to Wishlist"):

        if product.strip():
            st.session_state.wishlist.append(product.strip())
            st.success("Product added to wishlist.")

    st.subheader("Saved Products")

    if st.session_state.wishlist:

        for index, item in enumerate(st.session_state.wishlist):

            col1, col2 = st.columns([4, 1])

            col1.write(item)

            if col2.button("Remove", key=f"remove_{index}"):

                st.session_state.wishlist.pop(index)
                st.rerun()

    else:
        st.info("Your wishlist is empty.")