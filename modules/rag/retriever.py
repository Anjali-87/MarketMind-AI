
from modules.rag.vector_store import search_vector_store


def retrieve_documents(query, top_k=3):
    """
    Retrieve relevant policy document chunks using
    ChromaDB semantic similarity search.

    Returns the same structure expected by answer_generator.py.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k < 1:
        raise ValueError("top_k must be a positive integer.")

    vector_results = search_vector_store(
        query=query.strip(),
        top_k=top_k
    )

    results = []

    for result in vector_results:

        distance = result["distance"]

        # Convert distance into a bounded similarity score.
        relevance_score = 1 / (1 + distance)

        results.append({
            "chunk_id": result["metadata"].get("chunk_id", ""),
            "content": result["content"],
            "metadata": result["metadata"],
            "relevance_score": round(relevance_score, 3),
            "matched_keywords": []
        })

    return results


if __name__ == "__main__":

    print("MARKETMIND AI - CHROMADB RAG RETRIEVAL TEST")

    query = input("\nEnter your policy question: ")

    results = retrieve_documents(query)

    if not results:
        print("\nNo relevant documents found.")

    for index, result in enumerate(results, start=1):

        metadata = result["metadata"]

        print("\n" + "=" * 60)
        print(f"Result: {index}")
        print("Document:", metadata.get("document_name", "Unknown"))
        print("Source:", metadata.get("source", "Unknown"))
        print("Version:", metadata.get("version", "Unknown"))
        print("Effective date:", metadata.get("effective_date", "Unknown"))
        print("Status:", metadata.get("status", "Unknown"))
        print("Relevance score:", result["relevance_score"])
        print("Content:", result["content"])
