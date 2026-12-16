# Project 06 — SOC automation & response

**Python · PowerShell · SOAR** | Advanced | Synthetic training exercise

Build a safe, auditable SOAR-style workflow that normalises alerts, deduplicates by case ID, assigns investigation priority and recommends actions for human approval.

> This lab is educational: no production system, customer data, real tenant or security incident is represented.

## Case LAB-SOAR-006
A queue contains duplicate alerts, a high-risk identity event, a routine endpoint event and a case with incomplete evidence. Generate a deterministic local triage report without changing accounts, endpoints or network rules.

## Deliverables
- [Input alerts](data/alerts.json) and [Python workflow](scripts/triage.py)
- [PowerShell workflow](scripts/Invoke-Triage.ps1) (local, read-only)
- [SOAR playbook](playbook.md)
- [Incident/automation review](incident-report.md)

## Reproduce
```bash
python3 projects/06-soar-automation/scripts/triage.py projects/06-soar-automation/data/alerts.json
python3 -m unittest discover -s tests -v
```
Compare the first command with [expected output](../../expected-results/soar.json).
Optional on a system with PowerShell: `pwsh -File projects/06-soar-automation/scripts/Invoke-Triage.ps1`.

## Safety design
Local JSON only; no credentials, API access, network requests, account changes or destructive actions. Validate required fields, deduplicate records, preserve provenance, leave incomplete alerts for manual review, and require human approval before actions in any future real system. Triage recommendations are not final incident verdicts.

## Extension plan
Map the event fields to an authorised Sentinel Logic Apps playbook and build a test-only approval route. Review connector permissions, secrets, logging, retry/idempotency and rollback before deployment. The provided scripts are offline demonstrations, not a deployed SOAR integration.
