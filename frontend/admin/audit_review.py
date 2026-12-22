import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("Audit & Human Review")

    st.write("Review AI recommendations and operational decisions.")

    audit_records = get_api("/audit/")

    show_table(audit_records)

    st.subheader("Human Approval")

    recommendation = st.text_area(
        "Recommendation for Review"
    )

    decision = st.selectbox(
        "Review Decision",
        ["Pending", "Approved", "Rejected"]
    )

    if st.button("Submit Review"):

        if recommendation.strip():

            st.success(
                f"Review decision selected: {decision}"
            )

            st.info(
                "Connect the audit approval endpoint "
                "to save this decision."
            )

        else:
            st.warning("Enter a recommendation.")

    st.warning(
        "AI recommendations should not execute sensitive "
        "operational actions without human approval."
    )