from langchain.agents import create_agent
from langchain_ollama.chat_models import ChatOllama
from langchain_core.tools import tool


@tool(description="获取体重")
def get_weight() -> int:
    return 60

@tool(description="获取身高")
def get_height() -> int:
    return 170



agent = create_agent(
    model=ChatOllama(model="qwen2.5:32b"),
    tools=[get_weight,get_height],
    system_prompt="""你是严格遵循ReAct框架的智能体，必须按「思考行动一观察一再思考」的流程解决问题.
    并告知我你的思考过程，工具的调用原因，按思考、行动、观察三个结构告知我
    """,
)



for chunk in  agent.stream(
    {"messages": [{"role": "user", "content": "请告诉我BMI是多少？"}]},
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
