from langchain.agents import create_agent
from langchain_ollama.chat_models import ChatOllama
from langchain_core.tools import tool


@tool(description="查询股票价格")
def get_price(name: str) -> str:
    # 这里是一个模拟的天气查询函数，实际应用中可以调用天气API
    return "股票{name}的价格是20元。"

@tool(description="查询股票信息")
def get_info(name: str) -> str:
    return f"{name}的相关信息是......"



agent = create_agent(
    model=ChatOllama(model="qwen2.5:32b"),
    tools=[get_price,get_info],
    system_prompt="""
    你是一个智能助手，可以回答股票问题，记住请告诉我思考过程，让我知道为什么你调用某个工具.
    """,
)



for chunk in  agent.stream(
    {"messages": [{"role": "user", "content": "腾讯的股票价格是多少？并介绍一下"}]},
    stream_mode="values",
):
    latest_msg = chunk["messages"][-1]

    if latest_msg.content:
        print(type(latest_msg).__name__, latest_msg.content)    

    try:
        if latest_msg.tool_calls:
            print(f"工具调用：{[tc['name'] for tc in latest_msg.tool_calls]}")
    except AttributeError:
        pass
