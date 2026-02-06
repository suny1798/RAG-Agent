md5_path = "./data/md5.txt"  # 存储文件MD5值的路径

collection_name = "rag"   # 向量数据库集合名称

persist_directory = "./chroma_db"  # 向量数据库存储路径

chunk_size = 1000  # 分割的块大小

chunk_overlap = 100  # 分割的块重叠大小

separators = ['\n\n', '\n', '', ',', '.']   # 文本分割符

max_split_size = 1000   # 超过该大小的文本将进行分割，单位：字符

top_k = 2 # 检索时返回的相似文本块数量

embedding_model_name = "text-embedding-v4"  # 使用的嵌入模型名称

chat_model_name = "qwen3-max"  # 使用的聊天模型名称


session_conf = {"configurable": {"session_id": "user_001"}}

# chat_model_name_ollama = "qwen3:30b"
chat_model_name_ollama = "qwen2.5:32b"
