from langchain.agents import create_agent, AgentState
from langchain.agents.middleware import before_agent, after_agent, before_model, after_model, wrap_model_call, wrap_tool_call
from langchain_ollama.chat_models import ChatOllama
from langchain_core.tools import tool
from langgraph.runtime import Runtime

@tool(description="查询天气, 传入地点, 返回天气情况")
def get_weather(name:str) -> int:
    return f"{name}今天：晴天，20-25度"

@before_agent
def before_agent_step(agent_state: AgentState, runtime: Runtime):
    print("=== Before Agent Step ===")
    print( f"附带{len(agent_state['messages'])}个历史消息")

@after_agent
def after_agent_step(agent_state: AgentState, runtime: Runtime):
    print("=== After Agent Step ===")
    print( f"附带{len(agent_state['messages'])}个历史消息")

@before_model
def before_model_step(agent_state: AgentState, runtime: Runtime):
    print("=== Before Model Step ===")
    print( f"附带{len(agent_state['messages'])}个历史消息")

@after_model
def after_model_step(agent_state: AgentState, runtime: Runtime):
    print("=== After Model Step ===")
    print( f"附带{len(agent_state['messages'])}个历史消息")

@wrap_model_call
def wrap_model_call_fn(request, handler):
    print("=== Wrap Model Call ===")
    print("模型调用开始")
    return handler(request)

@wrap_tool_call
def wrap_tool_call_fn(request, handler) -> str:
    print("=== Wrap Tool Call ===")
    print(f"工具调用开始，工具名称：{request.tool_call['name']}")
    print(f"工具调用参数：{request.tool_call['args']}")
    return handler(request)


agent = create_agent(
    model=ChatOllama(model="qwen2.5:32b"),
    tools=[get_weather],
    middleware=[
        before_agent_step,
        after_agent_step,
        before_model_step,
        after_model_step,
        wrap_model_call_fn,
        wrap_tool_call_fn,
    ],
    system_prompt="""你是严格遵循ReAct框架的智能体，必须按「思考行动一观察一再思考」的流程解决问题.
    并告知我你的思考过程，工具的调用原因，按思考、行动、观察三个结构告知我
    """,
)


res = agent.invoke(
    {"messages": [{"role": "user", "content": "请告诉我嘉祥的天气怎么样？如何穿衣？"}]},
)

print("=== Final Response ===")
print(res)