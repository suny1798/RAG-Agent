from langchain_ollama.embeddings import OllamaEmbeddings

import os
os.environ["OPENAI_API_KEY"] = "***"
os.environ["DASHSCOPE_API_KEY"] = "***"

embed = OllamaEmbeddings(model="nomic-embed-text")

print(embed.embed_query("你好"))

