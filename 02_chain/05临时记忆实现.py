from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama.chat_models import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

model = ChatOllama(model='qwen2.5:32b')

prompt = ChatPromptTemplate.from_messages([
    ("system", "你需要根据历史消息来回答用户的问题。"),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "请回答下边问题：{input}")
])


def print_prompt(inputs):
    print("="*10 + inputs.to_string() +"="*10)
    return inputs


base_chain = prompt | print_prompt | model | StrOutputParser()

store = {}
def get_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


new_chain = RunnableWithMessageHistory(
    base_chain,
    get_history,
    input_messages_key="input",
    history_key="chat_history",
)

if __name__ == "__main__":
    session_conf = {
        "configurable": {"session_id": "user_001"}
    }
    res = new_chain.invoke({"input": "小明有一只猫", "chat_history":[]}, session_conf)
    print("第一次调用结果：", res)
    res = new_chain.invoke({"input": "小红有两只狗", "chat_history":[]}, session_conf)
    print("第二次调用结果：", res)
    res = new_chain.invoke({"input": "他们一共有几只动物？", "chat_history":[]}, session_conf)
    print("第三次调用结果：", res)

