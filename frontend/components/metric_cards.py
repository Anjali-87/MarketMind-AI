import streamlit as st


def show_metrics(items):

    columns = st.columns(len(items))

    for column, item in zip(columns, items):

        label, value, description = item

        with column:

            st.metric(
                label=label,
                value=value,
                delta=description
            )