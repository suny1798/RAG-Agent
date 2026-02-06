import sys
import os

# 获取当前文件所在目录的上一级目录（即项目根目录）
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from langchain_chroma import Chroma
from utils.config_handler import chroma_conf
from model.factory import embed_model
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from utils.path_tool import get_abs_path
from utils.file_handler import (
    pdf_loader,
    txt_loader,
    listdir_with_allowed_type,
    get_file_md5_hex,
)
from utils.logger_handler import logger


class VectorStoreService:
    def __init__(self):
        self.vector_store = Chroma(
            collection_name=chroma_conf["collection_name"],  # 可以指定集合名称
            embedding_function=embed_model,  # 可以指定嵌入函数
            persist_directory=chroma_conf["persist_directory"],  # 可以指定持久化目录
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_conf["chunk_size"],
            chunk_overlap=chroma_conf["chunk_overlap"],
            separators=chroma_conf["separators"],
            length_function=len,
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": chroma_conf["k"]})

    def load_documents(self):
        def check_md5_hex(md5_for_check: str):
            if not os.path.exists(get_abs_path(chroma_conf["md5_hex_store"])):
                open(
                    get_abs_path(chroma_conf["md5_hex_store"]), "w", encoding="utf-8"
                ).close()
                return False
            with open(
                get_abs_path(chroma_conf["md5_hex_store"]), "r", encoding="utf-8"
            ) as f:
                for line in f.readlines():
                    if line.strip() == md5_for_check:
                        return True

                return False

        def save_md5_hex(md5_hex: str):
            with open(
                get_abs_path(chroma_conf["md5_hex_store"]), "a", encoding="utf-8"
            ) as f:
                f.write(md5_hex + "\n")

        def get_file_documents(file_path: str):
            if file_path.endswith("txt"):
                return txt_loader(file_path)

            if file_path.endswith("pdf"):
                return pdf_loader(file_path)

            return []

        allowed_with_path = listdir_with_allowed_type(
            get_abs_path(chroma_conf["data_path"]),
            tuple(chroma_conf["allow_konwledge_file_type"]),
        )

        for path in allowed_with_path:
            md5_hex = get_file_md5_hex(path)

            if check_md5_hex(md5_hex):
                logger.info(f"[加载知识库]文件 {path} 已经存在，跳过")
                continue

            try:
                documents = get_file_documents(path)
                if not documents:
                    logger.warning(f"[加载知识库]文件 {path} 无法解析，跳过")
                    continue

                split_documents = self.spliter.split_documents(documents)
                if not split_documents:
                    logger.warning(f"[加载知识库]文件 {path} 无法切分，跳过")
                    continue

                # 存入向量库
                self.vector_store.add_documents(split_documents)
                save_md5_hex(md5_hex)
                logger.info(f"[加载知识库]文件 {path} 加载成功")
            except Exception as e:
                logger.error(f"[加载知识库]文件 {path} 加载失败，错误信息: {str(e)}")


if __name__ == "__main__":
    vss = VectorStoreService()
    vss.load_documents()

    retriever = vss.get_retriever()
    res = retriever.invoke("迷路")
    for r in res:
        print(r.page_content)
        print("-----")
