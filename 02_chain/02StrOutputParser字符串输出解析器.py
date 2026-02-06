from langchain_core.prompts import PromptTemplate


from langchain_ollama.chat_models import ChatOllama
from langchain_core.output_parsers import StrOutputParser

chat_template = PromptTemplate.from_template(
    "我的邻居姓{name}，刚生了个{gender}，请你帮我起一个名字"
)

model = ChatOllama(model = 'qwen3:30b')

# 字符串解析器
parser= StrOutputParser()
chain = chat_template | model | parser | model | parser

# 流式输出
for token in chain.stream({"name": "张", "gender": "女"}):
    print(token, end='', flush=True)

