
import json
from pathlib import Path
from datetime import datetime


PROJECT_ROOT = Path(__file__).resolve().parents[2]
REPORTS_DIR = PROJECT_ROOT / "reports"
AUDIT_FILE = REPORTS_DIR / "audit_log.jsonl"


def log_workflow(
    workflow,
    inputs=None,
    outputs=None,
    human_review_required=False,
    warnings=None
):
    """
    Record workflow activity for explainability and auditing.
    This logger does not modify business records.
    """

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    audit_record = {
        "audit_id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "workflow": str(workflow),
        "inputs": inputs or {},
        "outputs": outputs or {},
        "warnings": warnings or [],
        "human_review_required": bool(human_review_required),
        "source": "MarketMind AI workflow"
    }

    with open(AUDIT_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(audit_record, default=str) + "\n")

    print("\nAUDIT LOG")
    print("-" * 45)
    print("Audit ID:", audit_record["audit_id"])
    print("Workflow:", audit_record["workflow"])
    print("Human review required:",
          audit_record["human_review_required"])
    print("Saved to:", AUDIT_FILE)

    return audit_record


def read_audit_logs():
    """Read saved audit records without modifying them."""

    if not AUDIT_FILE.exists():
        return []

    records = []

    with open(AUDIT_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


if __name__ == "__main__":
    log_workflow(
        workflow="Demand Forecasting and Inventory",
        inputs={
            "product_id": "P001",
            "current_stock": 20,
            "forecast_days": 7,
            "lead_time_days": 7,
            "safety_stock": 5
        },
        outputs={
            "predicted_demand": 16.08,
            "inventory_status": "Low",
            "recommended_reorder_quantity": 1.08
        },
        human_review_required=True,
        warnings=[
            "Demonstration dataset",
            "Replenishment requires human approval"
        ]
    )

    print("\nTOTAL AUDIT RECORDS:",
          len(read_audit_logs()))
