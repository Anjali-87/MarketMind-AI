from .audit_utils import get_timestamp, read_json, save_json


def record_decision(decision, reason, confidence=0.0):
    history = read_json("decision_history.json")

    record = {
        "timestamp": get_timestamp(),
        "decision": decision,
        "reason": reason,
        "confidence": confidence
    }

    history.append(record)

    save_json(history, "decision_history.json")

    return record


def get_decision_history():
    return read_json("decision_history.json")


if __name__ == "__main__":
    result = record_decision(
        "Recommend Laptop",
        "High customer demand",
        0.95
    )

    print("Decision Recorded:")
    print(result)

    print("Decision History:")
    print(get_decision_history())