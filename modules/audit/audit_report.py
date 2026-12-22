from .audit_utils import read_json, get_timestamp


def generate_audit_report():
    events = read_json("audit_logs.json")
    decisions = read_json("decision_history.json")

    report = {
        "generated_at": get_timestamp(),
        "total_events": len(events),
        "total_decisions": len(decisions),
        "events": events,
        "decisions": decisions
    }

    return report


if __name__ == "__main__":
    report = generate_audit_report()

    print("========== AUDIT REPORT ==========")
    print("Generated At:", report["generated_at"])
    print("Total Events:", report["total_events"])
    print("Total Decisions:", report["total_decisions"])
    print("Events:", report["events"])
    print("Decisions:", report["decisions"])