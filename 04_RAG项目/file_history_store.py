from langchain_core.chat_history import BaseChatMessageHistory, BaseMessage
import os
import json
from langchain_core.messages import message_to_dict, messages_from_dict
from typing import Sequence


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

def get_history(session_id):
    return FileChatMessageHistory(session_id=session_id, storage_path="./chat_history")
