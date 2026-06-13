import streamlit as st

st.set_page_config(page_title="首页会话", layout="wide")

top_container = st.container()

chat_container = st.container()

input_container = st.container()

with top_container:
    st.selectbox(
        label="选择知识空间",
        options=("选择知识空间", "空间A", "空间B", "空间C"),
        label_visibility="collapsed"
    )

with chat_container:
    with st.chat_message("user"):
        st.markdown("你好，你是谁？")
    with st.chat_message("assistant"):
        st.markdown("我是一个AI助手，你可以向我提问任何问题。")
    with st.chat_message("user"):
        st.markdown("请问北京明天天气如何？")
    with st.chat_message("assistant"):
        st.markdown("我不知道")

with input_container:
    col1, col2 = st.columns([1, 9])

    st.chat_input("请输入信息")
