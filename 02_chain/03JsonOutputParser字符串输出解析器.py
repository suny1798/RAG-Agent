from langchain_core.prompts import PromptTemplate


from langchain_ollama.chat_models import ChatOllama
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser

first_template = PromptTemplate.from_template(
    "我的邻居姓{name}，刚生了个{gender}，请你帮我起一个名字，并封装为JSON格式返回给我。要求key为name，value为名字。请严格按照要求"
)
second_template = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义"
)

model = ChatOllama(model = 'qwen2.5:32b')

# 字符串解析器
str_parser= StrOutputParser()
json_parser = JsonOutputParser()
chain = first_template | model | json_parser | second_template | model | str_parser

# 输出
for chunk in chain.stream({"name": "张", "gender": "女"}):
    print(chunk, end='', flush=True)

