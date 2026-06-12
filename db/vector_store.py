import chromadb

client = chromadb.PersistentClient(path="./db")
collection = client.get_or_create_collection("rags_docs")
def add_to_db(chunks , embeddings):
     for i,(chunks,embeddings) in enumerate(zip(chunks,embeddings)):
         
        collection.add(
            documents=[chunks],
            embeddings=[embeddings],
            ids=[str(i)]
        )
def search(query_embedding, k=3):
         results = collection.query(
         query_embeddings=[query_embedding.tolist()],
         n_results=k
    )
         return results["documents"][0]