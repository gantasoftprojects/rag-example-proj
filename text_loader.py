from langchain_community.document_loaders import TextLoader

loader=TextLoader("documents/company.txt",encoding="utf-8")

document=loader.load()

for sentence in document:
    print(sentence.page_content)