import asyncio
import streamlit as st

from api import get_collections, get_users

st.set_page_config(page_title="首页会话", layout="wide")

top_container = st.container()
chat_container = st.container()
input_container = st.container()

# ユーザーリストを動的取得
user_list = {}
users = asyncio.run(get_users())
if users:
    user_list = {user["name"]: user["id"] for user in users}
user_display_options = list(user_list.keys())

# 知識空間リストを動的取得
collection_list = {}
collections = asyncio.run(get_collections())
if collections:
    collection_list = {collection["name"]: collection["uuid"] for collection in collections}
collection_display_options = list(collection_list.keys())
collection_display_options.insert(0, "选择知识空间")

with top_container:
    st.selectbox(
        "选择知识空间",
        options=collection_display_options,
        key="home_selected_collection",
        label_visibility="collapsed",
    )

with chat_container:
    pass

with input_container:
    col1, col2 = st.columns([1, 9], gap="small")
    with col1:
        st.selectbox(
            "用户",
            user_display_options,
            key="selected_user",
            label_visibility="collapsed",
        )
    with col2:
        st.chat_input("请输入信息")
