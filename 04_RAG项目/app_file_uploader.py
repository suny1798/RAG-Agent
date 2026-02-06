import streamlit as st
from knowledge_base import KonwledgeBaseService
import time
# 添加网页标题

st.title("知识库更新服务")

# 文件上传
file_uploader = st.file_uploader(
    "上传新的知识库文件（支持文本格式）",
    type=["txt"],
    accept_multiple_files=False, # 是否允许上传多个文件

)

if "service" not in st.session_state:
    st.session_state["service"] = KonwledgeBaseService()

if file_uploader is not None:
    file_name = file_uploader.name  # 获取文件名
    file_size = file_uploader.size /1024 # 获取文件大小，单位为字节
    file_type = file_uploader.type  # 获取文件类型（MIME类型）

    st.subheader(f"文件名:{file_name}")
    st.write(f"格式：{file_type}，文件大小: {file_size:.2f} KB")

    text = file_uploader.getvalue().decode()  # 读取文件内容

    with st.spinner("正在处理..."):
        time.sleep(1)  # 模拟处理时间
        res = st.session_state["service"].opload_by_str(text, file_name)
        st.write(res)





