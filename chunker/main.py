from langchain_community.document_loaders import PyPDFLoader

# Create loader
loader = PyPDFLoader("document.pdf")

# Load document
documents = loader.load()

# Print document content
for document in documents:
    print(document.page_content)