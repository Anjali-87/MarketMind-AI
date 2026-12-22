import streamlit as st
import pandas as pd
import plotly.express as px


def show_bar(data, x, y, title):

    dataframe = pd.DataFrame(data)

    if dataframe.empty:
        st.info("No chart data available.")
        return

    if x not in dataframe.columns or y not in dataframe.columns:
        st.warning("Required chart columns are missing.")
        return

    fig = px.bar(
        dataframe,
        x=x,
        y=y,
        title=title
    )

    fig.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#F3EFE6",
        font_color="#30333A"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def show_line(data, x, y, title):

    dataframe = pd.DataFrame(data)

    if dataframe.empty:
        st.info("No chart data available.")
        return

    fig = px.line(
        dataframe,
        x=x,
        y=y,
        title=title,
        markers=True
    )

    fig.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#F3EFE6",
        font_color="#30333A"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )