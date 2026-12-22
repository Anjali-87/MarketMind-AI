
import re

from modules.rag.document_loader import load_documents


REQUIRED_POLICY_TERMS = {
    "refund": [
        "refund period",
        "return eligibility",
        "refund conditions"
    ],
    "warranty": [
        "warranty duration",
        "warranty coverage",
        "warranty exclusions"
    ],
    "delivery": [
        "processing time",
        "transit time",
        "delivery charges"
    ],
    "inventory": [
        "supplier lead time",
        "safety stock",
        "reorder point"
    ]
}


QUESTION_KEYWORDS = {
    "refund": [
        "refund", "return", "money back", "cancellation"
    ],
    "warranty": [
        "warranty", "guarantee", "repair", "replacement"
    ],
    "delivery": [
        "delivery", "shipping", "shipment", "dispatch",
        "transit", "arrive"
    ],
    "inventory": [
        "inventory", "stock", "reorder", "supplier",
        "availability", "stockout"
    ]
}


DOCUMENT_KEYWORDS = {
    "refund": ["refund", "return"],
    "warranty": ["warranty"],
    "delivery": ["delivery"],
    "inventory": ["inventory"]
}


def normalize(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


def detect_policy_types(question=None):

    if not question:
        return list(REQUIRED_POLICY_TERMS.keys())

    question = normalize(question)

    matched_types = []

    for policy_type, keywords in QUESTION_KEYWORDS.items():

        if any(keyword in question for keyword in keywords):
            matched_types.append(policy_type)

    # If the question is general, validate all policies.
    if not matched_types:
        return list(REQUIRED_POLICY_TERMS.keys())

    return matched_types


def check_missing_information(document):

    content = normalize(document["content"])
    metadata = document["metadata"]

    document_name = normalize(metadata["document_name"])
    missing = []

    for policy_type, required_terms in REQUIRED_POLICY_TERMS.items():

        if not any(
            keyword in document_name
            for keyword in DOCUMENT_KEYWORDS[policy_type]
        ):
            continue

        for term in required_terms:

            if term not in content:
                missing.append(term)

    return {
        "policy_type": next(
            (
                policy_type
                for policy_type, keywords in DOCUMENT_KEYWORDS.items()
                if any(keyword in document_name for keyword in keywords)
            ),
            "unknown"
        ),
        "document": metadata["document_name"],
        "source": metadata["source"],
        "version": metadata["version"],
        "missing_information": missing
    }


def detect_conflicts(documents, relevant_types=None):

    conflicts = []

    relevant_types = relevant_types or list(REQUIRED_POLICY_TERMS.keys())

    versions_by_name = {}

    for document in documents:

        metadata = document["metadata"]
        name = metadata["document_name"]

        versions_by_name.setdefault(name, set()).add(
            metadata["version"]
        )

    for name, versions in versions_by_name.items():

        known_versions = {
            version for version in versions
            if version != "UNKNOWN"
        }

        if len(known_versions) > 1:

            conflicts.append({
                "type": "VERSION_CONFLICT",
                "document": name,
                "details": (
                    "Multiple versions found: "
                    + ", ".join(sorted(known_versions))
                )
            })

    patterns = {
        "refund": {
            "refund_period": r"(\d+)\s*days?.{0,40}(?:refund|return)"
        },
        "warranty": {
            "warranty_period": (
                r"(\d+)\s*(?:months?|years?).{0,40}warranty"
            )
        },
        "delivery": {
            "delivery_period": r"(\d+)\s*days?.{0,40}delivery"
        }
    }

    values = {}

    for document in documents:

        content = normalize(document["content"])
        metadata = document["metadata"]

        for policy_type, policy_patterns in patterns.items():

            if policy_type not in relevant_types:
                continue

            for conflict_name, pattern in policy_patterns.items():

                matches = re.findall(pattern, content)

                for value in matches:

                    values.setdefault(conflict_name, {})
                    values[conflict_name].setdefault(value, [])

                    values[conflict_name][value].append(
                        metadata["source"]
                    )

    for policy_name, found_values in values.items():

        if len(found_values) > 1:

            conflicts.append({
                "type": "POLICY_VALUE_CONFLICT",
                "policy": policy_name,
                "details": (
                    "Different values found: "
                    + ", ".join(
                        f"{value} ({', '.join(sources)})"
                        for value, sources in found_values.items()
                    )
                )
            })

    return conflicts


def validate_policies(question=None):

    documents = load_documents()

    relevant_types = detect_policy_types(question)

    missing_results = []

    for document in documents:

        result = check_missing_information(document)

        if (
            result["policy_type"] in relevant_types
            and result["missing_information"]
        ):
            missing_results.append(result)

    conflicts = detect_conflicts(
        documents,
        relevant_types
    )

    sample_documents = [
        document["metadata"]["source"]
        for document in documents
        if "SAMPLE" in document["metadata"]["status"].upper()
        and any(
            keyword in normalize(document["metadata"]["document_name"])
            for policy_type in relevant_types
            for keyword in DOCUMENT_KEYWORDS[policy_type]
        )
    ]

    return {
        "documents_checked": len(documents),
        "relevant_policy_types": relevant_types,
        "missing_information": missing_results,
        "conflicts": conflicts,
        "sample_documents": sample_documents
    }


if __name__ == "__main__":

    question = input(
        "\nEnter a policy question "
        "(press Enter to validate all policies): "
    ).strip()

    report = validate_policies(question or None)

    print("\nMARKETMIND AI - POLICY VALIDATION REPORT")
    print("=" * 60)

    print("\nDocuments checked:", report["documents_checked"])

    print("Relevant policies:", ", ".join(
        report["relevant_policy_types"]
    ))

    print("\nMISSING POLICY INFORMATION")

    if report["missing_information"]:

        for item in report["missing_information"]:

            print("\nDocument:", item["document"])
            print("Source:", item["source"])
            print("Version:", item["version"])

            for missing in item["missing_information"]:
                print("- Missing:", missing)

    else:
        print("No missing information detected for relevant policies.")

    print("\nPOLICY CONFLICTS")

    if report["conflicts"]:

        for conflict in report["conflicts"]:
            print("\nType:", conflict["type"])
            print("Details:", conflict["details"])

    else:
        print("No conflicts detected.")

    print("\nSAMPLE DOCUMENT WARNING")

    if report["sample_documents"]:

        for filename in report["sample_documents"]:
            print("-", filename)

        print("Official business policies must be verified.")

    else:
        print("No sample documents found for relevant policies.")

    print("\nHUMAN REVIEW")

    if report["missing_information"] or report["conflicts"]:
        print("Human review required.")
    elif report["sample_documents"]:
        print("Verify sample policies before operational use.")
    else:
        print("No missing information or conflicts detected.")
