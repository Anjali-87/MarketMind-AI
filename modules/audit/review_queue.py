
import json
from pathlib import Path
from datetime import datetime


PROJECT_ROOT = Path(__file__).resolve().parents[2]
REPORTS_DIR = PROJECT_ROOT / "reports"
REVIEW_QUEUE_FILE = REPORTS_DIR / "human_review_queue.jsonl"


def add_to_review_queue(
    workflow,
    reason,
    details=None,
    priority="Medium"
):
    """
    Add an exception to the simulated human review queue.
    This function records information only.
    It does not modify business records.
    """

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    review_item = {
        "review_id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "workflow": str(workflow),
        "reason": str(reason),
        "priority": str(priority),
        "details": details or {},
        "status": "Pending Human Review"
    }

    with open(
        REVIEW_QUEUE_FILE,
        "a",
        encoding="utf-8"
    ) as file:
        file.write(json.dumps(review_item, default=str) + "\n")

    print("\nHUMAN REVIEW QUEUE")
    print("-" * 45)
    print("Review ID:", review_item["review_id"])
    print("Reason:", review_item["reason"])
    print("Priority:", review_item["priority"])
    print("Status:", review_item["status"])

    return review_item


def get_pending_reviews():
    """Read pending review items without modifying them."""

    if not REVIEW_QUEUE_FILE.exists():
        return []

    pending_reviews = []

    with open(
        REVIEW_QUEUE_FILE,
        "r",
        encoding="utf-8"
    ) as file:
        for line in file:
            if line.strip():
                item = json.loads(line)

                if item.get("status") == "Pending Human Review":
                    pending_reviews.append(item)

    return pending_reviews


if __name__ == "__main__":
    add_to_review_queue(
        workflow="Test Workflow",
        reason="Sample exception requiring human approval",
        details={"test": True},
        priority="Medium"
    )

    print("\nPENDING REVIEW ITEMS:")
    for item in get_pending_reviews():
        print(item)
