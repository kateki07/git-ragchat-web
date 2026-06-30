import asyncio
import logging
import streamlit as st

from api import get_collections, get_users, chat
from base_message import AIMessage, HumanMessage

st.set_page_config(page_title="首页会话", layout="wide")

logger = logging.getLogger(__name__)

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

# region 显示聊天记录
async def show_chat_message(user_id: str):
    logger.info(f"显示聊天记录 用户ID: {user_id}")
    chat_container.empty()
    user_message_key = "messages-" + user_id
    if user_message_key not in st.session_state:
        st.session_state[user_message_key] = []
        logger.info(f"创建用户session_state: {user_message_key}")
    with chat_container:
        for message in st.session_state[user_message_key]:
            if isinstance(message, HumanMessage):
                logger.info(f"显示用户消息: {message.content}")
                with st.chat_message("user"):
                    st.markdown(message.content)
            elif isinstance(message, AIMessage):
                logger.info(f"显示AI消息: {message.content}")
                with st.chat_message("assistant"):
                    st.markdown(message.content)
            else:
                logger.info(f"未知消息类型: {message.content}")

if "selected_user" not in st.session_state:
    st.session_state["selected_user"] = user_display_options[0] if user_display_options else None

asyncio.run(show_chat_message(user_list[st.session_state["selected_user"]]))
# endregion


# region 定义回调函数，用于处理用户输入
def handle_user_input():
    user_input = st.session_state.get("user_input", "")
    selected_user_id = user_list[st.session_state["selected_user"]]
    if user_input:
        user_message_key = "messages-" + selected_user_id

        # ユーザー入力を保存する
        st.session_state[user_message_key].append(HumanMessage(content=user_input))

        if st.session_state["home_selected_collection"] == "选择知识空间":
            selected_collection_id = ""
        else:
            selected_collection_id = collection_list[st.session_state["home_selected_collection"]]

        logger.info(f"用户ID: {selected_user_id}, 在空间: 【{selected_collection_id}】里面发送消息")

        # AI チャットAPIを呼び出す
        ai_message = asyncio.run(chat(selected_user_id, user_input, selected_collection_id))
        if ai_message is None:
            st.session_state[user_message_key].append(AIMessage(content="AI 消息获取失败"))
        else:
            st.session_state[user_message_key].append(AIMessage(content=ai_message["content"]))
# endregion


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
        st.chat_input(
            f"{st.session_state['selected_user']}说: 输入的消息...",
            key="user_input",
            on_submit=handle_user_input,
        )
