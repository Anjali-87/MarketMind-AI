import streamlit as st
import pandas as pd


def show_table(data, empty_message="No records available."):

    if data is None:
        st.info(empty_message)
        return

    if isinstance(data, dict):

        for key in ["items", "products", "inventory", "data"]:
            if isinstance(data.get(key), list):
                data = data[key]
                break

    if isinstance(data, list):
        dataframe = pd.DataFrame(data)

    elif isinstance(data, pd.DataFrame):
        dataframe = data

    else:
        st.json(data)
        return

    if dataframe.empty:
        st.info(empty_message)

    else:
        st.dataframe(
            dataframe,
            use_container_width=True,
            hide_index=True
        )