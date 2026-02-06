from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="qwen3:30b")

# res = llm.invoke("你是谁，你能做什么?")
res = llm.stream("你是谁，你能做什么?")

# print(res)

for chunk in res:
    print(chunk, end="", flush=True)