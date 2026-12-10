from chromadb.utils import results

from vector import search_chunks

question =input("What is the question: ")

results=search_chunks(question,top_k=3)
documents=results["documents"][0]

print("Documents",documents)
