# Incident report | LAB-ID-001

**Training simulation · 10 Dec 2026 UTC · Provisional severity: High**

## Executive summary
One fictional identity recorded four failures at 08:02–08:06 from 198.51.100.24, two successful authentications from 203.0.113.77 at 08:14 and 08:19, one file-read event and independent user denial at 08:35. Suspected unauthorised access merits prompt identity-team escalation; method and breadth remain unverified.

## Evidence and interpretation
| Finding | Source | Confidence |
|---|---|---|
| Four failed sign-ins, two successes for Alex | Sign-in CSV | High within sample |
| Different source address and unknown device | Sign-in CSV | High within sample, location approximate |
| One recorded document read | Audit CSV | High within sample; no download or exfiltration proof |
| The account owner denies the new session | Synthetic validation record | Medium as corroboration |
| Jamie had one failed attempt | Sign-in CSV | High; not evidence of compromise |

## Scope and impact
One suspected affected identity; one additional identity requires follow-up. Office Portal and SharePoint are in the observed scope. No evidence establishes privilege escalation, data theft or further access. Estimated business impact is potential unauthorised document access, pending audit review.

## Timeline
See [timeline.csv](timeline.csv). All timestamps UTC.

## Response plan
1. P1/P2 routing per policy; preserve logs, source metadata and case ID.
2. Seek approved session revocation and credential reset; require secure MFA registration review.
3. Inventory sign-in methods, device registrations, consent changes and privileged role changes.
4. Review application audit events and check for access across other identities.
5. Restore access through trusted verification, monitor recurrence and document approvals, actions, owners and timestamps.

**Containment is proposed, not performed.** Closure requires user confirmation, verified session revocation and documented resource-access scope. See [ATT&CK mapping](MITRE-ATTACK-Mapping.md).
