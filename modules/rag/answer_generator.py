
from modules.rag.retriever import retrieve_documents


def generate_answer(question, top_k=3):

    results = retrieve_documents(question, top_k=top_k)

    if not results:
        return {
            "answer": "I could not find relevant information in the available documents.",
            "sources": [],
            "warning": "Information is missing. Human review is recommended."
        }

    best_result = results[0]
    metadata = best_result["metadata"]

    answer = (
        "Based on the available knowledge-base document:\n\n"
        + best_result["content"]
    )

    sources = []

    for result in results:
        doc = result["metadata"]

        sources.append({
            "document": doc["document_name"],
            "source": doc["source"],
            "version": doc["version"],
            "effective_date": doc["effective_date"],
            "relevance_score": result["relevance_score"]
        })

    warnings = []

    for result in results:
        status = result["metadata"]["status"]

        if "SAMPLE" in status.upper():
            warnings.append(
                "Retrieved information comes from sample documents, "
                "not official business policies."
            )
            break

    if best_result["relevance_score"] < 0.3:
        warnings.append(
            "The retrieved information has low relevance. "
            "Human review is recommended."
        )

    return {
        "answer": answer,
        "sources": sources,
        "warning": warnings
    }


if __name__ == "__main__":

    print("\nMARKETMIND AI - RAG ANSWER GENERATOR")

    question = input("\nEnter your question: ")

    response = generate_answer(question)

    print("\n" + "=" * 60)
    print("GENERATED ANSWER")
    print("=" * 60)

    print(response["answer"])

    print("\nSOURCES")

    for source in response["sources"]:

        print("\nDocument:", source["document"])
        print("File:", source["source"])
        print("Version:", source["version"])
        print("Effective date:", source["effective_date"])
        print("Relevance:", source["relevance_score"])

    print("\nWARNINGS")

    if response["warning"]:
        for warning in response["warning"]:
            print("-", warning)
    else:
        print("No warnings.")
