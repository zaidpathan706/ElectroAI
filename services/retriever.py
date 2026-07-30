import chromadb
from services.embeddings import get_embedding

client = chromadb.PersistentClient(path="vectorstore")
collection = client.get_collection("electronics_products")


def retrieve_products(query, top_k=5):
    embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[embedding],
        n_results=top_k
    )

    return results["documents"][0]