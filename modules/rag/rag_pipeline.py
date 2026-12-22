
from pathlib import Path

from modules.rag.answer_generator import generate_answer
from modules.rag.policy_validator import validate_policies


def run_rag_pipeline(question):

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    question = question.strip()

    # 1. Generate answer using ChromaDB retrieval.
    answer_result = generate_answer(question)

    # 2. Validate relevant policies.
    policy_validation = validate_policies(question)

    warnings = []

    # 3. Detect sample documents using validator results.
    sample_documents = policy_validation.get(
        "sample_documents", []
    )

    if sample_documents:
        warnings.append(
            "Retrieved information comes from sample documents, "
            "not official business policies."
        )

    if policy_validation["missing_information"]:
        warnings.append(
            "Relevant policy information is missing. "
            "Human review is required."
        )

    if policy_validation["conflicts"]:
        warnings.append(
            "Conflicting policy information detected. "
            "Human review is required."
        )

    sources = answer_result.get("sources", [])

    if not sources:
        warnings.append(
            "No supporting policy sources were retrieved."
        )

    # 4. Human review decision.
    human_review_required = (
        bool(sample_documents)
        or bool(policy_validation["missing_information"])
        or bool(policy_validation["conflicts"])
        or not bool(sources)
    )

    return {
        "question": question,
        "answer": answer_result["answer"],
        "sources": sources,
        "warnings": warnings,
        "policy_validation": policy_validation,
        "human_review_required": human_review_required
    }


def display_pipeline_result(result):

    print("\n" + "=" * 60)
    print("QUESTION")
    print(result["question"])

    print("\nANSWER")
    print(result["answer"])

    print("\nSOURCES")

    for source in result["sources"]:

        filename = (
            source.get("source")
            or source.get("filename")
            or "Unknown"
        )

        document_name = (
            source.get("document_name")
            or source.get("document")
            or source.get("name")
        )

        if not document_name:
            document_name = Path(filename).stem.replace(
                "_", " "
            ).title()

        print(
            f"- {document_name} | "
            f"File: {filename} | "
            f"Version: {source.get('version', 'Unknown')} | "
            f"Effective: {source.get('effective_date', 'Unknown')}"
        )

    if not result["sources"]:
        print("No supporting sources found.")

    print("\nWARNINGS")

    if result["warnings"]:
        for warning in result["warnings"]:
            print("-", warning)
    else:
        print("No warnings.")

    print(
        "\nHUMAN REVIEW REQUIRED:",
        result["human_review_required"]
    )

    validation = result["policy_validation"]

    print("\nPOLICY VALIDATION SUMMARY")
    print("Documents checked:", validation["documents_checked"])

    print(
        "Relevant policies:",
        ", ".join(validation["relevant_policy_types"])
    )

    print(
        "Missing information:",
        len(validation["missing_information"])
    )

    print("Conflicts:", len(validation["conflicts"]))


if __name__ == "__main__":

    print("\nMARKETMIND AI - COMPLETE RAG PIPELINE")

    question = input("\nEnter your question: ")

    try:
        result = run_rag_pipeline(question)
        display_pipeline_result(result)

    except Exception as error:
        print("\nRAG pipeline error:", str(error))
