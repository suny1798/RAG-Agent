import os
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage


os.environ["OPENAI_API_KEY"] = "***"
os.environ["DASHSCOPE_API_KEY"] = "***"

model = ChatOllama(model="qwen3:30b")


messahes = [
    # SystemMessage(content="你是一个Python专家。"),
    # HumanMessage(content="循环输出1到10的数字，使用python代码.")
    ("system", "你是一个Python专家。"),
    ("human", "循环输出1到10的数字，使用python代码.")
]

res = model.stream(messahes)

for chunk in res:
    print(chunk.content, end="", flush=True) # 聊天模型需要使用content