from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

import os
os.environ["OPENAI_API_KEY"] = "***"
os.environ["DASHSCOPE_API_KEY"] = "***"


prompt_template = PromptTemplate.from_template("我的邻居是: {name},刚生了{gender},请你帮我起个名字,简单回答")


prompt_text = prompt_template.format(name="小王", gender="男")


model = Tongyi(model="qwen-max")

# res = model.invoke(input=prompt_text)

# print(res)

chain = prompt_template | model

res = chain.invoke(input={"name": "小王", "gender": "男"})
print(res)