import streamlit as st


def render():

    st.title("What-if Analysis")

    st.write("Simulate different marketplace situations.")

    demand_change = st.slider(
        "Demand Change (%)",
        -50, 100, 10
    )

    lead_time = st.slider(
        "Supplier Lead Time (Days)",
        1, 60, 7
    )

    current_demand = st.number_input(
        "Current Demand",
        min_value=0,
        value=100
    )

    predicted_demand = current_demand * (
        1 + demand_change / 100
    )

    st.subheader("Scenario Results")

    col1, col2 = st.columns(2)

    col1.metric(
        "Simulated Demand",
        f"{predicted_demand:.0f}"
    )

    col2.metric(
        "Supplier Lead Time",
        f"{lead_time} Days"
    )

    st.caption(
        "This is a simulation only. "
        "It does not change actual inventory."
    )