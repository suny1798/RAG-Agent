from langchain_community.document_loaders import JSONLoader

loader = JSONLoader(
    file_path="./data/stu.json",
    jq_schema=".[]",
    text_content=False,

)

documents = loader.load()
for doc in documents:
    print(doc.page_content)