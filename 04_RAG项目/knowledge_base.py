"""
知识库
"""

import os
import configuration as conf
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime

os.environ["OPENAI_API_KEY"] = "***"
os.environ["DASHSCOPE_API_KEY"] = "***"
def check_md5(md5_str: str):
    # 检查文件的MD5值是否正确
    if not os.path.exists(conf.md5_path):
        open(conf.md5_path, "w",encoding="utf-8").close()
        return False
    else:
        for line in open(conf.md5_path, "r",encoding="utf-8").readlines():
            line = line.strip()  # 去除换行符、空格
            if line == md5_str:
                return True
        return False


def save_md5(md5_str: str):
    # 保存文件的MD5值
    with open(conf.md5_path, "a",encoding="utf-8") as f:
        f.write(md5_str + "\n")


def get_string_md5(input_str: str, encoding='utf-8') :
    # 将传入的字符串计算出MD5字符串

    # 将字符串转为bate串
    str_bytes = input_str.encode(encoding)

    md5_obj = hashlib.md5()  # 创建md5对象
    md5_obj.update(str_bytes)   # 传入字符串进行md5加密
    md5_hex = md5_obj.hexdigest() # 获取md5加密后的值

    return md5_hex


class KonwledgeBaseService:
    """
    知识库服务
    """
    def __init__(self):
        os.makedirs(conf.persist_directory, exist_ok=True)
        self.chroma = Chroma(
            collection_name= conf.collection_name,
            embedding_function= DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory= conf.persist_directory

        ) # 向量存储的实例chroma向量库对象


        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size= conf.chunk_size, # 分割的块大小
            chunk_overlap= conf.chunk_overlap, # 连续文本快重叠文本数量
            separators= conf.separators, # 分割符列表
            length_function= len # 计算文本长度的函数,
        ) # 文本分割器对象

    def opload_by_str(self, data: str, file_name):
        # 添加文档到知识库
        # 先拿到传入字符的MD5值
        md5_hex = get_string_md5(data)

        if check_md5(md5_hex):
            # 如果已经存在了，则不处理
            return '[跳过]文件已经存在了，请勿重复上传'

        if len(data) > conf.max_split_size:
            konwledge_chunks: list[str] = self.spliter.split_text(data)

        else:
            konwledge_chunks = [data]


        matedata = {
            "source": file_name,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "Suny"
        }
        # 添加文档
        self.chroma.add_texts(
            texts= konwledge_chunks,
            metadatas= [matedata for _ in konwledge_chunks] # 每个文本块都添加相同的元数据
        )

        save_md5(md5_hex)

        return '[成功] 文件已成功上传到知识库！'



if __name__ == "__main__":
    service = KonwledgeBaseService()
    r = service.opload_by_str("这是一个测试", "test.txt")
    print(r)
