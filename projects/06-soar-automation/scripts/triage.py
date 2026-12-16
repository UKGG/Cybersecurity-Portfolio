"""Offline SOAR exercise. Never contacts systems or executes containment."""
import argparse
import json
from pathlib import Path

VALID_SEVERITIES = {"low", "medium", "high", "critical"}

def triage(alerts):
    if not isinstance(alerts, list):
        raise ValueError("Expected an array of alert records")
    results, seen, duplicates = [], set(), 0
    for a in alerts:
        if not isinstance(a, dict):
            raise ValueError("Each alert must be an object")
        for field in ("case_id", "category", "severity", "entity"):
            if not isinstance(a.get(field), str) or not a[field].strip():
                raise ValueError(f"Missing or invalid {field}")
        if a["severity"] not in VALID_SEVERITIES:
            raise ValueError("Invalid severity")
        count = a.get("evidence_count")
        if type(count) is not int or count < 0:
            raise ValueError("Invalid evidence_count")
        cid = a["case_id"]
        if cid in seen:
            duplicates += 1
            continue
        seen.add(cid)
        if count == 0:
            queue, action = "manual-review", "Collect and validate evidence"
        elif a["severity"] in {"high", "critical"}:
            queue, action = "priority", "Escalate and request approved containment review"
        else:
            queue, action = "standard", "Investigate and document findings"
        results.append({"case_id": cid, "entity": a["entity"], "queue": queue,
                        "recommendation": action, "requires_human_approval": True})
    return {"input_count": len(alerts), "duplicates": duplicates,
            "recommendations": results, "actions_executed": 0}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("alerts", type=Path)
    args = parser.parse_args()
    try:
        result = triage(json.loads(args.alerts.read_text(encoding="utf-8")))
    except (ValueError, OSError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
