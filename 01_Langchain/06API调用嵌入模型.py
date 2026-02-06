from langchain_community.embeddings import DashScopeEmbeddings

import os
os.environ["OPENAI_API_KEY"] = "***"
os.environ["DASHSCOPE_API_KEY"] = "***"

embed = DashScopeEmbeddings()

print(embed.embed_query("你好"))