# Project 07 — Threat hunting & detection engineering

**KQL · Splunk SPL · MITRE ATT&CK** | Advanced | Synthetic training exercise

Convert an investigation hypothesis into testable detection logic, compare KQL and Splunk SPL approaches, and record tuning and evidence limitations.

> This lab is educational: no production system, customer data, real tenant or security incident is represented.

## Hypothesis LAB-HUNT-007
A fictional office application may spawn an uncommon unsigned helper process on more than one workstation. Hunt for the parent-child behaviour, establish affected hosts and compare a documented benign signed helper.

## Deliverables
- [Synthetic process events](data/process-events.csv)
- [KQL hunt](queries/hunt.kql) and [Splunk SPL hunt](queries/hunt.spl)
- [Detection test/tuning specification](detection-validation.md)
- [Hunt report](incident-report.md)

## Reproduce
Run `python3 tools/analyse.py hunt`; compare [expected output](../../expected-results/hunt.json). KQL and SPL are candidate hunt queries; neither was executed in Sentinel, Defender or Splunk. For Splunk CSV replay configure timestamp recognition, source type and index explicitly; for KQL use an authorised custom table or adapt to a native table.

## Expected findings
Two hits (WIN-LAB-01 and WIN-LAB-03) meet the synthetic criterion; signed helper and service updater are negative controls. A separately observed signed administrative process on WIN-LAB-03 needs context, not an automatic privilege-escalation label.

**MITRE ATT&CK:** [T1204 User Execution](https://attack.mitre.org/techniques/T1204/) is a hypothesis, not a conclusion; no code, exploit or malware was executed.
