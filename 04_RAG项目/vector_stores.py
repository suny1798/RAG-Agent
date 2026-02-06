from langchain_chroma import Chroma

import os
import configuration as conf
os.environ["DASHSCOPE_API_KEY"] = "***"

class VectorStoreService(object):
    """
    向量数据库服务
    """
    def __init__(self, embedding):
        
        self.embedding = embedding

        self.vector_store = Chroma(
            collection_name= conf.collection_name,
            embedding_function= self.embedding,
            persist_directory= conf.persist_directory
        )


    def get_retriever(self) -> Chroma:
        """
        返回向量检索器，方便加入chain
        """
        return self.vector_store.as_retriever(search_kwargs={"k": conf.top_k}) # 返回向量数据库实例
    

if __name__ == "__main__":
    from langchain_community.embeddings import DashScopeEmbeddings

    retriever = VectorStoreService(DashScopeEmbeddings(model="text-embedding-v4")).get_retriever()

    res = retriever.invoke("清华源镜像是多少？")

    print(res)