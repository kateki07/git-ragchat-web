import asyncio
import streamlit as st
from api import get_collections, upload_file


def main():
    st.title("上传文件")

    collections = asyncio.run(get_collections())
    if not collections:
        st.error("没有可用的知识空间，请先创建。")
        if st.button("返回"):
            st.switch_page("pages/03_知识库.py")
        return

    collection_options = {c["name"]: c["uuid"] for c in collections}
    selected_name = st.selectbox("选择知识空间", options=list(collection_options.keys()))
    selected_uuid = collection_options[selected_name]

    uploaded_file = st.file_uploader("选择文件", type=["pdf", "docx"])

    col1, col2 = st.columns(2)

    with col1:
        if st.button("上传"):
            if uploaded_file is not None:
                with st.spinner("正在上传并处理文件，请稍候..."):
                    result = asyncio.run(
                        upload_file(selected_uuid, uploaded_file.read(), uploaded_file.name)
                    )
                if result is not None:
                    st.success(f"文件 {uploaded_file.name} 上传成功！")
                    st.switch_page("pages/03_知识库.py")
            else:
                st.error("请选择要上传的文件。")

    with col2:
        if st.button("取消"):
            st.switch_page("pages/03_知识库.py")


main()
