from ingestion import load_documents
from data.chunking import chunk_text
from embeddings import get_embeddings
from db.vector_store import add_to_db, search


def build_index():
    docs = load_documents("data")

    all_chunks = []

    for doc in docs:
        chunks = chunk_text(doc["text"])
        all_chunks.extend(chunks)

    embeddings = get_embeddings(all_chunks)
    add_to_db(all_chunks, embeddings)

    print("Index built successfully!")


def ask_question(query):
    query_emb = get_embeddings([query])[0]
    results = search(query_emb)

    return results


if __name__ == "__main__":
    build_index()

    while True:
        q = input("\nAsk: ")
        print(ask_question(q))