
import chromadb
from pathlib import Path

from modules.rag.text_splitter import create_document_chunks


PROJECT_ROOT = Path(__file__).resolve().parents[2]

VECTOR_STORE_DIR = PROJECT_ROOT / "data" / "vector_store"

COLLECTION_NAME = "marketmind_policy_documents"


def get_vector_collection():

    VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(
        path=str(VECTOR_STORE_DIR)
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"description": "MarketMind AI policy documents"}
    )

    return collection


def index_documents():

    chunks = create_document_chunks()

    if not chunks:
        raise ValueError("No document chunks available for indexing.")

    collection = get_vector_collection()

    ids = []
    documents = []
    metadatas = []

    for chunk in chunks:

        ids.append(chunk["chunk_id"])
        documents.append(chunk["content"])

        metadatas.append({
            key: str(value)
            for key, value in chunk["metadata"].items()
        })

    # Remove old entries so updated documents are reflected.
    existing = collection.get()

    if existing["ids"]:
        collection.delete(ids=existing["ids"])

    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )

    return {
        "indexed_chunks": len(ids),
        "collection_name": COLLECTION_NAME,
        "storage_path": str(VECTOR_STORE_DIR)
    }


def search_vector_store(query, top_k=3):

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    collection = get_vector_collection()

    if collection.count() == 0:
        raise ValueError(
            "Vector store is empty. Run index_documents() first."
        )

    results = collection.query(
        query_texts=[query],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    output = []

    for index, document in enumerate(results["documents"][0]):

        metadata = results["metadatas"][0][index]
        distance = results["distances"][0][index]

        output.append({
            "content": document,
            "metadata": metadata,
            "distance": round(float(distance), 4)
        })

    return output


if __name__ == "__main__":

    print("\nMARKETMIND AI - CHROMADB VECTOR STORE")

    print("\nIndexing policy documents...")

    index_result = index_documents()

    print("Indexed chunks:", index_result["indexed_chunks"])
    print("Collection:", index_result["collection_name"])
    print("Storage:", index_result["storage_path"])

    query = input("\nEnter a policy search question: ")

    search_results = search_vector_store(query)

    print("\nVECTOR SEARCH RESULTS")

    for index, result in enumerate(search_results, start=1):

        metadata = result["metadata"]

        print("\n" + "=" * 60)
        print("Result:", index)
        print("Document:", metadata["document_name"])
        print("Source:", metadata["source"])
        print("Version:", metadata["version"])
        print("Effective date:", metadata["effective_date"])
        print("Distance:", result["distance"])
        print("Content:", result["content"])
