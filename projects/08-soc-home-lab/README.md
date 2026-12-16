# Project 08 — Enterprise SOC home lab

**Wazuh · Windows · Ubuntu · Sentinel** | Advanced | Synthetic training exercise

Design an isolated SOC training environment that connects endpoint and Linux telemetry to a local SIEM and optionally adds an authorised Microsoft cloud lab.

> This lab is educational: no production system, customer data, real tenant or security incident is represented.

**Status: architecture and lab runbook provided; actual VM deployment, Azure provisioning and tool screenshots are not yet performed.**

## Deliverables
- [Architecture diagram](architecture.md)
- [Build and validation runbook](runbook.md)
- [Synthetic alert export](data/lab-alerts.json)
- [Tabletop exercise report](incident-report.md)

## Recommended components
| Role | Component | Purpose |
|---|---|---|
| Local SIEM | Wazuh server/indexer/dashboard in an isolated environment | Alert aggregation |
| Windows | Windows test VM + Sysmon + Wazuh agent | Process and security events |
| Linux | Ubuntu test VM + Wazuh agent | Authentication and system logs |
| Network | Optional Zeek sensor on permitted lab capture interface | Connection and DNS analysis |
| Optional cloud | Separate authorised Microsoft Sentinel/Entra/Defender sandbox | Identity and cloud telemetry |

Use vendor-supported versions and size the VMs according to official guidance, local resources and budget. Keep this lab separate from employer networks and do not expose the dashboard to the internet.

## Offline demonstration
`python3 tools/analyse.py lab` summarises three sample alerts by host and severity; compare [expected output](../../expected-results/lab.json). This verifies the provided sample pipeline only, not an installed Wazuh system.

## References
- [Wazuh documentation](https://documentation.wazuh.com/current/)
- [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)
- [Microsoft Sentinel documentation](https://learn.microsoft.com/en-us/azure/sentinel/)
- [Zeek documentation](https://docs.zeek.org/en/current/)
