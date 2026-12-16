"""Reproduce offline portfolio evidence summaries using Python's standard library."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime
from email import policy
from email.parser import BytesParser
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "projects"

def readcsv(path):
    with (PROJECT / path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))

def readjson(path):
    return json.loads((PROJECT / path).read_text(encoding="utf-8"))

def identity():
    rows = readcsv("01-identity-compromise/data/signin-events.csv")
    audit = readcsv("01-identity-compromise/data/audit-events.csv")
    alex = [r for r in rows if r["UserPrincipalName"] == "alex.morgan@example.test"]
    failures = [r for r in alex if r["ResultType"] != "0"]
    successes = [r for r in alex if r["ResultType"] == "0"]
    return {"case": "LAB-ID-001", "total_signins": len(rows), "account_failures": len(failures),
            "account_successes": len(successes), "failure_ips": sorted({r["IPAddress"] for r in failures}),
            "success_ips": sorted({r["IPAddress"] for r in successes}),
            "other_failed_accounts": sorted({r["UserPrincipalName"] for r in rows if r not in alex and r["ResultType"] != "0"}),
            "audit_file_reads": sum(r["EventType"] == "FileAccess" for r in audit),
            "user_validation_records": sum(r["EventType"] == "UserValidation" for r in audit),
            "containment_requested": sum(r["EventType"] == "ContainmentRequested" for r in audit)}

def bins(rows, threshold=10):
    """Count failures per fixed 15-minute UTC bin and source IP."""
    groups = defaultdict(list)
    for row in rows:
        if row["ResultType"] == "0":
            continue
        dt = datetime.fromisoformat(row["TimeGenerated"].replace("Z", "+00:00"))
        bucket = dt.replace(minute=(dt.minute // 15) * 15, second=0, microsecond=0)
        groups[(row["IPAddress"], bucket.isoformat())].append(row)
    result = []
    for (ip, bucket), events in sorted(groups.items()):
        if len(events) >= threshold:
            result.append({"ip": ip, "bin": bucket, "failures": len(events),
                           "targeted_users": len({r["UserPrincipalName"] for r in events})})
    return result

def brute_force():
    rows = readcsv("02-brute-force-detection/data/signins.csv")
    hits = bins(rows)
    for hit in hits:
        hit["successes_in_sample"] = sum(r["ResultType"] == "0" and r["IPAddress"] == hit["ip"] for r in rows)
    return {"case": "LAB-AUTH-002", "events": len(rows), "threshold": 10, "alerts": hits}

def phishing():
    raw = (PROJECT / "03-phishing-investigation/data/suspicious-email.eml").read_bytes()
    msg = BytesParser(policy=policy.default).parsebytes(raw)
    rows = readcsv("03-phishing-investigation/data/message-trace.csv")
    return {"case": "LAB-PHISH-003", "from": str(msg["From"]), "reply_to": str(msg["Reply-To"]),
            "authentication_results": str(msg["Authentication-Results"]),
            "unique_recipients": len({r["Recipient"] for r in rows}),
            "delivery_records": sum(r["Delivery"] == "Delivered" for r in rows),
            "quarantine_records": sum(r["Delivery"] == "Quarantined" for r in rows),
            "clicks_observed": sum(r["ClickObserved"].lower() == "true" for r in rows)}

def endpoint():
    rows = readcsv("04-endpoint-malware/data/sysmon-events.csv")
    chain = sorted([r for r in rows if r["ProcessGuid"] == "P-101"], key=lambda r:r["UTC"])
    return {"case": "LAB-END-004", "process_guid": "P-101", "host": chain[0]["Host"],
            "event_ids": [int(r["EventID"]) for r in chain], "correlated_events": len(chain),
            "total_hosts": len({r["Host"] for r in rows})}

def network():
    rows = readcsv("05-network-forensics/data/conn.csv")
    dns = readcsv("05-network-forensics/data/dns.csv")
    flow = sorted([r for r in rows if r["id.orig_h"] == "192.0.2.10" and r["id.resp_h"] == "203.0.113.90"], key=lambda r:r["UTC"])
    t = [datetime.fromisoformat(r["UTC"].replace("Z", "+00:00")) for r in flow]
    return {"case": "LAB-NET-005", "connections": len(flow),
            "intervals_seconds": [int((b-a).total_seconds()) for a,b in zip(t,t[1:])],
            "originator_bytes": sum(int(r["orig_bytes"]) for r in flow),
            "responder_bytes": sum(int(r["resp_bytes"]) for r in flow),
            "dns_names": sorted({r["query"] for r in dns if r["answers"] == "203.0.113.90"})}

def soar():
    script = PROJECT / "06-soar-automation/scripts/triage.py"
    data = PROJECT / "06-soar-automation/data/alerts.json"
    result = subprocess.run([sys.executable, str(script), str(data)], check=True, capture_output=True, text=True)
    return json.loads(result.stdout)

def hunt():
    rows = readcsv("07-threat-hunting/data/process-events.csv")
    hits = [r for r in rows if r["InitiatingProcessFileName"].lower() == "officeviewer.exe" and r["IsSigned"].lower() == "false"]
    return {"case": "LAB-HUNT-007", "total_events": len(rows), "hits": len(hits),
            "hosts": sorted({r["DeviceName"] for r in hits}), "file_names": sorted({r["FileName"] for r in hits})}

def lab():
    rows = readjson("08-soc-home-lab/data/lab-alerts.json")
    return {"case": "LAB-INFRA-008", "alerts": len(rows),
            "hosts": sorted({r["host"] for r in rows}),
            "by_severity": dict(sorted(Counter(r["severity"] for r in rows).items()))}

CASES = {"identity": identity, "brute-force": brute_force, "phishing": phishing,
         "endpoint": endpoint, "network": network, "soar": soar, "hunt": hunt, "lab": lab}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=list(CASES) + ["all"])
    args = parser.parse_args()
    results = {name: func() for name, func in CASES.items()} if args.case == "all" else CASES[args.case]()
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
