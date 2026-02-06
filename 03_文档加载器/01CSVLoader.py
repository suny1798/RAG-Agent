from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(
    file_path="./data/stu.csv",
    encoding="utf-8",
    
    
)

# documents = loader.load()

# for doc in documents:
#     print(type(doc), doc)

# 懒加载模式

for doc in loader.lazy_load():
    print(doc)
