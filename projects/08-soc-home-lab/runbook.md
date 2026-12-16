# Build runbook

## Prerequisites
A host with sufficient RAM/storage for the chosen Wazuh deployment and supported VMs; ISO/licence access; isolated virtual lab network. Review [Wazuh quickstart](https://documentation.wazuh.com/current/quickstart.html) and vendor requirements before installation. Use official signed installers; do not publish setup credentials.

## Steps
1. Create isolated Windows and Ubuntu test VMs with distinct hostnames and a management VM/network. Snapshot clean states.
2. Install Wazuh components using the official quickstart for the selected version. Restrict management access; change initial credentials and store them locally.
3. Enrol test agents via the dashboard/official instructions, validate agent status and time sync.
4. Install Sysmon on the Windows test VM with an appropriate reviewed configuration; confirm the Operational event channel. Configure authorised collection of relevant Windows and Linux authentication logs.
5. Generate harmless local activity: open Calculator, create a text file in a lab folder, and perform one intentional incorrect password attempt against your own test account. Confirm telemetry appears. Do not brute-force, execute malware, or test external hosts.
6. Optionally create an authorised isolated Microsoft sandbox. Review costs and licence/permissions, connect available sources per official guidance; run project queries individually on lab records.
7. Capture redacted evidence: agent inventory, event record, timestamps, SIEM query and case notes. Check ingest delays and missing fields.
8. Stop/delete cloud resources you created and remove temporary lab access; record cleanup.

## Acceptance checklist
- [ ] Isolated topology and time sync documented
- [ ] Agents active; harmless test event visible from each VM
- [ ] Evidence redacted and source/UTC time recorded
- [ ] Offline analysis tests pass
- [ ] One incident triaged and documented using authorised telemetry
- [ ] Cleanup complete and optional cloud cost reviewed

The checklist intentionally remains unchecked until you actually perform these steps.
