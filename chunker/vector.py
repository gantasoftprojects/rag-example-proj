import chromadb
from openai import embeddings
from sentence_transformers import SentenceTransformer
# load model
model=SentenceTransformer('all-MiniLM-L6-v2')
#create chroma db client
client = chromadb.PersistentClient(path="./data/chroma")
# create collection
collection = client.get_or_create_collection(name="rag_example")

def store_chunks(chunks):
   embeddings= model.encode(chunks).tolist()
 
   # print("embeddings :: ",embeddings)
   ids=[f"chunk_{i}" for i in range(0,len(chunks))]

   collection.add(ids=ids, embeddings=embeddings,documents=chunks)

def search_chunks(question:str,top_k:int=3):
    question_embeddings= model.encode(question).tolist()

    results=collection.query(query_embeddings=question_embeddings, n_results= top_k)

    return results



