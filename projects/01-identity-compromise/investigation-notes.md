# Analyst decision log | LAB-ID-001

- **08:10 UTC:** repeated failures justify triage; neither password guessing nor takeover confirmed.
- **08:23 UTC:** successful sign-ins from a second IP and later document-read event raise severity. Conditional Access success is not equivalent to confirmed MFA.
- **08:35 UTC:** information in the synthetic analyst record says the account owner denies the new session; escalate suspected unauthorised activity.
- **08:42 UTC:** containment requested, pending approval. No account was changed.
- **Next evidence:** sign-in correlation IDs, AuthenticationDetails, device ID/compliance, Conditional Access evaluation, user confirmation, audit trail, role and consent changes, file activity.

See [report](incident-report.md). Dates, users, addresses and decisions are illustrative, not employer information.
