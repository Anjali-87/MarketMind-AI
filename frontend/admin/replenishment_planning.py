import streamlit as st


def render():

    st.title("Replenishment Planning")

    st.write("Plan inventory replenishment.")

    data = [
        {
            "Product": "Demo Product",
            "Current Stock": 12,
            "Expected Demand": 35,
            "Suggested Reorder": 23,
            "Status": "Review Required"
        }
    ]

    st.dataframe(data, use_container_width=True)

    st.subheader("Replenishment Recommendation")

    if st.button("Review Recommendation"):

        st.success("Recommendation marked for human review.")

    st.warning(
        "Recommendations are advisory. "
        "No purchase orders are automatically created."
    )