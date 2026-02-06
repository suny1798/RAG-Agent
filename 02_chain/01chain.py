from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder

from langchain_ollama.chat_models import ChatOllama

chat_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个数学答疑助手，请回答问题."),
        MessagesPlaceholder("chat_history"),
        ("human", "请再次计算"),
    ]
)

history = [
    {"role": "human", "content": "你来回答1+99999等于多少？."},
    {"role": "system", "content": "等于200000."},
    {"role": "human", "content": "不对，重新计算."},  
    {"role": "system", "content": "等于100000."},
]

# prompt_text = chat_template.invoke({"chat_history": history})

# print(prompt_text)

model = ChatOllama(model = 'qwen3:30b')

# model_response = model.invoke(prompt_text)

#chain

chain = chat_template | model

print(type(chain))

# 流式输出
# for token in chain.stream({"chat_history": history}):
#     print(token.content, end='', flush=True)