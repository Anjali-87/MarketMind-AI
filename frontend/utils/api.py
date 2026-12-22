import os
import requests
import streamlit as st


API_BASE_URL = os.getenv(
    "SHOPWISE_API_URL",
    "http://127.0.0.1:8000"
)


def get_api(path, params=None):

    try:

        response = requests.get(
            f"{API_BASE_URL.rstrip('/')}/{path.lstrip('/')}",
            params=params,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:

        st.warning(
            f"Backend connection error: {error}"
        )

        return None


def post_api(path, payload):

    try:

        response = requests.post(
            f"{API_BASE_URL.rstrip('/')}/{path.lstrip('/')}",
            json=payload,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:

        st.warning(
            f"Backend connection error: {error}"
        )

        return None


def put_api(path, payload):

    try:

        response = requests.put(
            f"{API_BASE_URL.rstrip('/')}/{path.lstrip('/')}",
            json=payload,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:

        st.warning(
            f"Backend connection error: {error}"
        )

        return None


def delete_api(path):

    try:

        response = requests.delete(
            f"{API_BASE_URL.rstrip('/')}/{path.lstrip('/')}",
            timeout=10
        )

        response.raise_for_status()

        return response.json() if response.content else {
            "success": True
        }

    except requests.RequestException as error:

        st.warning(
            f"Backend connection error: {error}"
        )

        return None