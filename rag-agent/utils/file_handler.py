import os
import hashlib
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader, TextLoader


# 获取文件的md5的十六进制字符串
def get_file_md5_hex(file_path: str, encoding="utf-8") -> str:
    if not os.path.exists(file_path):
        logger.error(f"[md5计算]文件: {file_path}不存在")

    if not os.path.isfile(file_path):
        logger.error(f"[md5计算]路径: {file_path}不是文件")

    md5_obj = hashlib.md5()
    chunk_size = 8192
    try:
        with open(file_path, "rb") as f:  # 必须以二进制模式打开文件
            while chunk := f.read(chunk_size):
                md5_obj.update(chunk)

            md5_hex = md5_obj.hexdigest()
            return md5_hex
    except Exception as e:
        logger.error(f"[md5计算]文件: {file_path}计算md5失败, 错误信息: {e}")
        return None


# 列出目录下的文件列表
def listdir_with_allowed_type(file_path: str, allowed_type: tuple[str]):
    files = []

    if not os.path.exists(file_path):
        logger.error(f"[listdir_with_allowed_type]{file_path}不是文件夹")
        return allowed_type

    for f in os.listdir(file_path):
        if f.endswith(allowed_type):
            files.append(os.path.join(file_path, f))

    return tuple(files)


def pdf_loader(file_path: str, password=None) -> list[Document]:
    return PyPDFLoader(file_path, password).load()


def txt_loader(file_path: str, encoding="utf-8") -> list[Document]:
    return TextLoader(file_path, encoding=encoding).load()
