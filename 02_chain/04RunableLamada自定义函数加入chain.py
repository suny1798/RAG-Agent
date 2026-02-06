from langchain_core.prompts import PromptTemplate


from langchain_ollama.chat_models import ChatOllama
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_core.runnables import RunnableLambda

first_template = PromptTemplate.from_template(
    "我的邻居姓{name}，刚生了个{gender}，请你帮我起一个名字。仅告诉我名字，不要说别的"
)
second_template = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义"
)

my_func = RunnableLambda(
    lambda ai_msg: {"name": ai_msg.content}
)


model = ChatOllama(model = 'qwen2.5:32b')

# 字符串解析器
str_parser= StrOutputParser()
json_parser = JsonOutputParser()
chain = first_template | model | my_func | second_template | model | str_parser

# 输出
for chunk in chain.stream({"name": "张", "gender": "女"}):
    print(chunk, end='', flush=True)

