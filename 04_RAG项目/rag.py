from vector_stores import VectorStoreService
from langchain_community.embeddings import DashScopeEmbeddings
import configuration as conf
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_ollama.chat_models import ChatOllama
from langchain_core.runnables import RunnablePassthrough
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableWithMessageHistory, RunnableLambda
from file_history_store import get_history


def print_prompt(inputs):
    print("=" * 20)
    print(inputs.to_string())
    print("=" * 20)
    return inputs


class RagService(object):
    """RAG服务类"""

    def __init__(self):
        self.vector_service = VectorStoreService(
            embedding=DashScopeEmbeddings(model=conf.embedding_model_name)
        )

        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "请根据我提供的已知参考资料，简介回答用户问题。(注：如果参考资料和用户的提问无关，则无需按照参考资料回答)\n参考资料：{context}。",
                ),
                ("system", "并且我提供用户的历史对话记录，如下。"),
                MessagesPlaceholder(variable_name="history"),
                ("user", "请回答问题：{input}"),
            ]
        )

        # self.chat_model = ChatTongyi(
        #     model=conf.chat_model_name,
        # )
        
        # Ollama部署的模型 
        self.chat_model = ChatOllama(
            model=conf.chat_model_name_ollama,
        )

        self.chain = self.__get_chain()

    def __get_chain(self):
        # 获取最终链
        retriever = self.vector_service.get_retriever()

        def format_documents(docs: list[Document]):
            if not docs:
                return "无参考资料"
            formatted = ""
            for doc in docs:
                formatted += f"参考资料：{doc.page_content}\n资料元数据：{doc.metadata}"
            return formatted

        def formort_for_retriever(value: dict) -> str:
            return value["input"]

        def formort_for_prompt_template(value: dict) -> str:
            new_valve = {}
            new_valve["input"] = value["input"]["input"]
            new_valve["history"] = value["input"]["history"]
            new_valve["context"] = value["context"]
            return new_valve

        chain = (
            {
                "input": RunnablePassthrough(),
                "context": RunnableLambda(formort_for_retriever)
                | retriever
                | format_documents,
            }
            | RunnableLambda(formort_for_prompt_template)
            | self.prompt_template
            | print_prompt
            | self.chat_model
            | StrOutputParser()
        )

        new_chain = RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history",
        )

        return new_chain


if __name__ == "__main__":
    # session_id 配置

    session_conf = {"configurable": {"session_id": "user_001"}}
    res = RagService().chain.invoke({"input": "好的"}, session_conf)
    print(res)
