# Project 05 — Network traffic forensics

**Wireshark · Zeek · Python** | Intermediate | Synthetic training exercise

Use normalised Zeek-style connection and DNS telemetry to identify periodic outbound activity, scope the host and distinguish a suspicious pattern from a benign service.

> All evidence is synthetic. Findings describe the provided lab data, not professional incidents. No live tenant, production logs or real malicious services were accessed.

## Case LAB-NET-005
A fictional monitoring analyst observes repeated outbound connections from 192.0.2.10 to 203.0.113.90 every 60 seconds. DNS associates a reserved training name with that destination.

## Deliverables
- [Normalised connection log](data/conn.csv) and [DNS log](data/dns.csv)
- [Investigation report](incident-report.md)
- [Wireshark/Zeek replay guide](replay.md)

From repo root: `python3 tools/analyse.py network` and compare [expected output](../../expected-results/network.json). The CSVs are simplified exports resembling Zeek fields, not produced by a live capture.

## Key findings
Six connections, 60-second spacing, 720 aggregate originator bytes and 1,560 responder bytes. Periodicity is compatible with automated software and is not sufficient to infer command-and-control. A separate host with a single connection provides a negative control.

**ATT&CK hypothesis:** [T1071 — Application Layer Protocol](https://attack.mitre.org/techniques/T1071/); no content visibility or proof of C2. [Zeek log reference](https://docs.zeek.org/en/current/reference/zeekscript/log-files.html).
