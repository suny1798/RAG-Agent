from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    file_path="./data/1.pdf",
    mode="page",
)

i=0
for doc in loader.lazy_load():
    i=i+1
    print(doc)
    print("="*20 + f"第 {i} 页" + "="*20)