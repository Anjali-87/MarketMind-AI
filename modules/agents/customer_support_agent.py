
import pandas as pd
from pathlib import Path

from modules.rag.rag_pipeline import run_rag_pipeline


PROJECT_ROOT = Path(__file__).resolve().parents[2]

ORDERS_PATH = (
    PROJECT_ROOT / "data" / "datasets" / "sample_orders.csv"
)


def load_orders():
    if not ORDERS_PATH.exists():
        raise FileNotFoundError(
            f"Order dataset not found: {ORDERS_PATH}"
        )

    return pd.read_csv(ORDERS_PATH)


def lookup_order(order_id):
    """Look up an order without modifying source records."""

    if not order_id or not order_id.strip():
        raise ValueError("Order ID cannot be empty.")

    orders = load_orders()

    result = orders[
        orders["order_id"].astype(str).str.upper()
        == order_id.strip().upper()
    ]

    if result.empty:
        return {
            "found": False,
            "message": "Order ID not found in demonstration records."
        }

    order = result.iloc[0]

    return {
        "found": True,
        "order": {
            "order_id": order["order_id"],
            "customer_id": order["customer_id"],
            "product_id": order["product_id"],
            "product_name": order["product_name"],
            "quantity": int(order["quantity"]),
            "order_status": order["order_status"],
            "tracking_status": order["tracking_status"]
        },
        "data_source": "Synthetic demonstration order records"
    }


def answer_customer_question(question):
    """Answer a customer question using the RAG policy pipeline."""

    if not question or not question.strip():
        raise ValueError("Customer question cannot be empty.")

    result = run_rag_pipeline(question)

    return {
        "answer": result["answer"],
        "sources": result["sources"],
        "warnings": result["warnings"],
        "human_review_required": result["human_review_required"]
    }


def run_customer_support(order_id=None, question=None):
    """Coordinate order lookup and policy-based support."""

    response = {
        "agent": "Customer Support Agent",
        "order_lookup": None,
        "policy_support": None,
        "human_review_required": False,
        "actions_taken": []
    }

    if order_id:
        order_result = lookup_order(order_id)

        response["order_lookup"] = order_result

        response["actions_taken"].append(
            "Read-only order lookup"
        )

    if question:
        policy_result = answer_customer_question(question)

        response["policy_support"] = policy_result

        response["human_review_required"] = (
            policy_result["human_review_required"]
        )

        response["actions_taken"].append(
            "Retrieved policy information using RAG"
        )

    return response


if __name__ == "__main__":

    print("\nMARKETMIND AI - CUSTOMER SUPPORT AGENT")
    print("=" * 55)

    order_id = input(
        "\nEnter Order ID (example ORD1001, or Enter to skip): "
    ).strip()

    question = input(
        "Enter customer question (or Enter to skip): "
    ).strip()

    if not order_id and not question:
        print("Please enter an Order ID or customer question.")

    else:
        result = run_customer_support(
            order_id=order_id or None,
            question=question or None
        )

        print("\nORDER LOOKUP")
        print("-" * 55)
        print(result["order_lookup"])

        print("\nPOLICY SUPPORT")
        print("-" * 55)

        if result["policy_support"]:
            print(result["policy_support"]["answer"])

            print("\nSOURCES")
            for source in result["policy_support"]["sources"]:
                print(source)

            print("\nWARNINGS")
            for warning in result["policy_support"]["warnings"]:
                print("-", warning)

        else:
            print("No policy question provided.")

        print(
            "\nHUMAN REVIEW REQUIRED:",
            result["human_review_required"]
        )

        print("\nACTIONS TAKEN")
        for action in result["actions_taken"]:
            print("-", action)

        print("\nNo order or policy records were modified.")
