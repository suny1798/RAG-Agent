import os
import json
from typing import Sequence
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama.chat_models import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory, BaseMessage
from langchain_core.messages import message_to_dict, messages_from_dict


class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self, storage_path: str, session_id: str):
        self.storage_path = storage_path
        self.session_id = session_id
        # 文件路径
        self.file_path = os.path.join(self.storage_path, self.session_id)

        # 创建存储目录
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

    @property
    def messages(self) -> list[BaseMessage]:
        try:
            with open(self.file_path,"r",encoding="utf-8",) as f:
                messages_data = json.load(f)
            return messages_from_dict(messages_data)
        except FileNotFoundError:
            return []

    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        all_messages = list(self.messages)  # 已有的消息列表
        all_messages.extend(messages)  # 融合消息列表

        serialized = [message_to_dict(message) for message in all_messages]
        # 写入文件
        with open(self.file_path, "w", encoding="utf-8",) as f:
            json.dump(serialized, f)

    def clear(self) -> None:
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump([], f)


model = ChatOllama(model='qwen2.5:32b')

prompt = ChatPromptTemplate.from_messages([
    ("system", "你需要根据历史消息来回答用户的问题。对话历史："),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "请回答下边问题：{input}")
])


def print_prompt(inputs):
    print("="*10 + inputs.to_string() +"="*10)
    return inputs


base_chain = prompt | print_prompt | model | StrOutputParser()

def get_history(session_id):
    return FileChatMessageHistory(session_id=session_id, storage_path="./storage")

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
    # res = new_chain.invoke({"input": "小明有一只猫", "chat_history":[]}, session_conf)
    # print("第一次调用结果：", res)
    # res = new_chain.invoke({"input": "小红有两只狗", "chat_history":[]}, session_conf)
    # print("第二次调用结果：", res)
    res = new_chain.invoke({"input": "他们一共有几只动物？", "chat_history":[]}, session_conf)
    print("第三次调用结果：", res)

