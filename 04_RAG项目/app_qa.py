import streamlit as st
from rag import RagService
import configuration as conf
from knowledge_base import KonwledgeBaseService
import time

from pathlib import Path

HISTORY_DIR = Path("chat_history")
USER_ID = conf.session_conf["configurable"]["session_id"]
HISTORY_FILE = HISTORY_DIR / f"{USER_ID}"


def clear_history():
    # 1. 清空内存对话
    st.session_state["messages"] = [
        {"role": "assistant", "content": "当前页面已清空，请重新输入问题。"}
    ]


def clear_file_history():
    # 2. 删除本地 jsonl 历史文件
    if HISTORY_FILE.exists():
        HISTORY_FILE.unlink()


# 服务初始化
if "rag_service" not in st.session_state:
    st.session_state["rag_service"] = RagService()

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {
            "role": "assistant",
            "content": "欢迎使用 RAG 问答系统，请在下方输入你的问题。",
        }
    ]


# Sidebar 页面选择
with st.sidebar:
    st.title("📚 RAG 系统")
    page = st.radio("功能选择", ["💬 RAG 问答", "知识库更新服务"])

    if st.button("🗑️ 清空页面"):
        clear_history()
        st.rerun()

    if st.button("🗑️ 清空历史对话"):
        clear_file_history()
        clear_history()
        st.rerun()

# 页面一：上传知识库
if page == "知识库更新服务":
    st.title("📤 上传知识库")

    # 文件上传
    file_uploader = st.file_uploader(
        "上传新的知识库文件（支持文本格式）",
        type=["txt"],
        accept_multiple_files=False,  # 是否允许上传多个文件
    )

    if "service" not in st.session_state:
        st.session_state["service"] = KonwledgeBaseService()

    if file_uploader is not None:
        file_name = file_uploader.name  # 获取文件名
        file_size = file_uploader.size / 1024  # 获取文件大小，单位为字节
        file_type = file_uploader.type  # 获取文件类型（MIME类型）

        st.subheader(f"文件名:{file_name}")
        st.write(f"格式：{file_type}，文件大小: {file_size:.2f} KB")

        text = file_uploader.getvalue().decode()  # 读取文件内容

        with st.spinner("正在处理..."):
            time.sleep(1)  # 模拟处理时间
            res = st.session_state["service"].opload_by_str(text, file_name)
            st.write(res)


# 页面二：问答页面
elif page == "💬 RAG 问答":
    # 页面基础配置
    st.set_page_config(page_title="RAG 问答系统", page_icon="📚", layout="centered")

    st.title("📚 RAG 问答系统")
    st.caption("基于检索增强生成（Retrieval-Augmented Generation）的智能问答")
    st.divider()

    # 历史消息渲染
    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # 用户输入（固定在底部）
    prompt = st.chat_input("请输入你的问题，例如：这个系统是如何工作的？")

    if prompt:
        # 显示用户输入
        st.session_state["messages"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # 模型回答
        with st.chat_message("assistant"):
            with st.spinner("🔍 检索知识并生成回答中..."):
                res_stream = st.session_state["rag_service"].chain.stream(
                    {"input": prompt}, conf.session_conf
                )

                ai_chunks = []

                def stream_wrapper(generator, buffer):
                    for chunk in generator:
                        buffer.append(chunk)
                        yield chunk

                st.write_stream(stream_wrapper(res_stream, ai_chunks))

        # 保存完整回答
        st.session_state["messages"].append(
            {"role": "assistant", "content": "".join(ai_chunks)}
        )
