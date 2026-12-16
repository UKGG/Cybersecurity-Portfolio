# Project 01 — Identity compromise investigation

**Microsoft Sentinel · Entra ID · Defender XDR · KQL** | Intermediate | Synthetic training exercise

Investigate an unusual Entra-style sign-in sequence and correlate authentication, application and user-validation evidence to assess possible account takeover.

> All evidence is synthetic. Findings describe the provided lab data, not professional incidents. No live tenant, production logs or real malicious services were accessed.

## Case LAB-ID-001
At 08:02 UTC, Alex Morgan's fictional identity records repeated failed password attempts. A new source address then authenticates successfully and accesses a document application. Triage whether an unauthorised session occurred, assess scope, and recommend proportionate action.

## Evidence
- [Sign-in events](data/signin-events.csv) — 7 synthetic records, 10 December 2026.
- [Audit and user-validation evidence](data/audit-events.csv) — 4 additional records.
- [Investigation queries](queries/investigation.kql) — run individually in a compatible authorised Sentinel workspace; fixed dates reproduce the scenario.
- [Investigation report](incident-report.md) · [PDF report](Incident-Report.pdf)
- [Timeline](timeline.csv) · [MITRE ATT&CK mapping](MITRE-ATTACK-Mapping.md)
- [Investigation notes](investigation-notes.md) · [Evidence capture guide](Screenshots/README.md)

## Reproduce offline
From repository root, run `python3 tools/analyse.py identity`. Compare the output with [expected results](../../expected-results/identity.json). The offline script uses the CSVs and does not require Azure. The KQL examples target the native SigninLogs table; the sample CSV uses a simplified schema, so load it into a custom table and adapt field names/types, or replay via a datatable. Do not imply the queries ran in a live tenant.

## Investigation approach
1. Validate whether the four failures share user, source address and time window.
2. Examine both successful events, device context and Conditional Access. A policy success is not proof of user intent or MFA method.
3. Correlate application audit activity and independent user validation.
4. Assess the separate failed event for Jamie, but avoid claiming a second compromise.
5. Preserve evidence, seek authorisation for containment, and review downstream activity.

## Decision and rationale
**High-priority simulated suspected account compromise.** The recorded user denies the new session, and two successful logins plus an audit event corroborate unexpected application activity. Because the sample lacks session token details, full MFA and file-level audit coverage, the precise mechanism and impact remain unconfirmed.

## References
- [Microsoft SigninLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)
- [MITRE ATT&CK T1110](https://attack.mitre.org/techniques/T1110/)
- [MITRE ATT&CK T1078](https://attack.mitre.org/techniques/T1078/)
