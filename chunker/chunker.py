from vector import store_chunks

# pdf --> read text --> chunk --> chromadb
def create_chunk(text:str,chunk_size:int=500) :
    words = text.split() # hi hello how are you
    print(words)
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk=" ".join(words[i:i+chunk_size])
        # print("chunk",chunk)
        chunks.append(chunk)
    store_chunks(chunks)
    return chunks
create_chunk("hi hello how are you ",3)