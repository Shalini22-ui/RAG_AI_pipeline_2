from embeddings import get_embeddings
from db.vector_store import search


def retrieve(query, k=3):
    """
    Retrieve most relevant chunks for a user query.
    """

    # Convert query into embedding
    query_embedding = get_embeddings([query])[0]

    # Search vector database
    results = search(query_embedding, k)

    return results