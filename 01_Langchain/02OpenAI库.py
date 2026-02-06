from openai import OpenAI





client = OpenAI(
    # base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    base_url="http://127.0.0.1:11434/v1"
)

# 调用模型
response =  client.chat.completions.create(
    model="qwen3:30b",
    messages=[
        {"role": "system", "content": "你是一个python专家并且说话简单不废话."},
        {"role": "assistant", "content": "我叫qwen3-max，一个python专家，能够回答我的问题。"},
        {"role": "user", "content": "循环输出1到10的数字，使用python代码."},
    ],
    stream=True  # 开启流式输出
)


# 获取结果

# print(response.choices[0].message.content)

# 流式输出
for chunk in response:
    print(chunk.choices[0].delta.content, end="", flush=True)