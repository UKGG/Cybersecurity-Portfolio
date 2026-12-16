# Investigation notes — Project 01

## Case record
- Case ID: LAB-ID-001
- Classification: Simulated identity-security investigation
- Data period: 10 December 2026 (UTC)
- Account: alex.morgan@example.test
- Evidence source: repository synthetic CSV; illustrative Sentinel SigninLogs queries

## Initial observation
Four failed authentication events are recorded for one identity from the same source address, followed by successful events from a different source address and location. A second identity has a failed event from the first address.

## Assessment
The sequence warrants investigation. It could reflect password guessing followed by a successful authentication, but alternative explanations include a user changing networks, VPN/proxy egress, stale credentials or an incomplete synthetic event sequence. Location derived from IP is approximate and must not be treated as conclusive.

## Evidence to collect next
- Full sign-in details, correlation IDs and authentication requirement/result.
- MFA challenge and outcome; authentication strength and method.
- Device ID, compliance and managed-device state.
- Conditional Access policy evaluation and session details.
- User confirmation via a trusted contact method.
- Entra audit events and subsequent application/resource activity.
- Related alerts for the same IP, identity and time window.

## Provisional severity
**Needs triage — potential account compromise.** Do not label confirmed compromise based only on this sample.

## Recommended actions
1. Escalate according to the identity incident playbook.
2. Confirm whether the successful sign-in was expected.
3. If unauthorised activity is confirmed or active risk is high, revoke sessions and reset credentials under approved procedures.
4. Review MFA registration, OAuth consent, role assignments and mailbox rules.
5. Monitor for recurrence and document all containment actions.

## Closure criteria
Close as benign only when corroborating evidence and user validation support a legitimate explanation. Close as confirmed compromise only when unauthorised access is substantiated. Record the rationale and remaining uncertainty either way.
