from .audit_utils import get_timestamp, read_json, save_json


def log_event(event, details=None):
    logs = read_json("audit_logs.json")

    new_log = {
        "timestamp": get_timestamp(),
        "event": event,
        "details": details or {}
    }

    logs.append(new_log)

    save_json(logs, "audit_logs.json")

    return new_log


if __name__ == "__main__":
    result = log_event(
        "Product Added",
        {"product": "Laptop", "price": 50000}
    )

    print("Audit Event Recorded:")
    print(result)