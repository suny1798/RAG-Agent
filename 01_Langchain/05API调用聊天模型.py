
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

import os
os.environ["OPENAI_API_KEY"] = "***"
os.environ["DASHSCOPE_API_KEY"] = "***"

model = ChatTongyi(model="qwen3-max")


messahes = [
    SystemMessage(content="你是一个Python专家。"),
    HumanMessage(content="循环输出1到10的数字，使用python代码.")
]

res = model.stream(messahes)

for chunk in res:
    print(chunk.content, end="", flush=True) # 聊天模型需要使用content