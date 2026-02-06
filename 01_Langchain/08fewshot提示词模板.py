from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate
from langchain_community.llms.tongyi import Tongyi
from langchain_ollama.llms import OllamaLLM
import os
os.environ["OPENAI_API_KEY"] = "***"
os.environ["DASHSCOPE_API_KEY"] = "***"

example_prompt = PromptTemplate.from_template("单词是: {word},翻译成英文是{english}。")
example_text = [
    {"word": "苹果", "english": "apple"},
    {"word": "香蕉", "english": "banana"},
]

few_shot_template = FewShotPromptTemplate(
    example_prompt=example_prompt,  # 模板
    examples=example_text,     # 例子注入模板
    prefix="你是一个翻译小助手，请将单词翻译成英文。提供以下示例：",
    suffix="单词是: {input}，请翻译为英文是？",
    input_variables=["input"],
)

prompt_text = few_shot_template.invoke(input={"input": "橘子"})


# model = Tongyi(model = "qwen-max")   # 模型调用
model = OllamaLLM(model = "qwen3:30b") # ollama模型调用

print(model.invoke(prompt_text)) 