def explain_decision(product, reason, confidence):
    explanation = {
        "product": product,
        "reason": reason,
        "confidence": confidence,
        "explanation": (
            f"The system recommended {product} because {reason}."
        )
    }

    return explanation


if __name__ == "__main__":
    result = explain_decision(
        "Laptop",
        "It has high customer demand",
        0.95
    )

    print("AI Decision Explanation:")
    print(result)