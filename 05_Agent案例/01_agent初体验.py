from langchain.agents import create_agent
from langchain_ollama.chat_models import ChatOllama
from langchain_core.tools import tool


@tool(description="查询天气")
def get_weather(location: str) -> str:
    # 这里是一个模拟的天气查询函数，实际应用中可以调用天气API
    return "明天的天气是晴天，气温在20到25度之间。"


agent = create_agent(
    model=ChatOllama(model="qwen2.5:32b"),
    tools=[get_weather],
    system_prompt="""
    你是一个聊天助手，可以回答用户的问题.
    """,
)

res = agent.invoke(
    {"messages": [{"role": "user", "content": "嘉祥明天的天气怎么样？适合户外运动吗"}]}
)

for message in res["messages"]:
    print(type(message).__name__, message.content)