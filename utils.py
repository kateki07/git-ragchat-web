import streamlit as st


def show_toast(message: str, success: bool = True):
    if success:
        st.success(message)
    else:
        st.error(message)
