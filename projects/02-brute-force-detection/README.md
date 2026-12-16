# Project 02 — Brute-force & password-spray detection

**Microsoft Sentinel · KQL · Python** | Intermediate | Synthetic training exercise

Design a threshold-based detection for concentrated failed authentication attempts, investigate subsequent successes, and assess false-positive risks.

> All evidence is synthetic. Findings describe the provided lab data, not professional incidents. No live tenant, production logs or real malicious services were accessed.

## Case LAB-AUTH-002
A fictional identity platform sees an authentication-failure surge. Use a 15-minute fixed UTC bin; flag sources with at least 10 failures, record distinct targeted users, and review later successes. Thresholds are illustrative, not universal.

## Deliverables
- [Authentication data](data/signins.csv)
- [KQL rules and investigation](queries/detection.kql)
- [Detection rule design](detection-rule.md)
- [Investigation report](incident-report.md)

## Reproduce
Run `python3 tools/analyse.py brute-force` from the root. Compare [expected results](../../expected-results/brute-force.json).
For KQL use an authorised workspace; run statements separately and adapt schema for imported CSV. The native-table rule is illustrative and not deployed.

## Expected result
198.51.100.50 generates 12 failures against three identities within the 09:00–09:14:59 UTC bin and one later successful sign-in at 09:13. The second IP has only two failures and is below threshold. The event indicates possible password spraying, not proof of credential compromise.

## ATT&CK references
[T1110 Brute Force](https://attack.mitre.org/techniques/T1110/) and [T1110.003 Password Spraying](https://attack.mitre.org/techniques/T1110/003/) (hypothesis; actual password values are not available).
