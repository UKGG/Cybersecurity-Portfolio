# Project 01 — Identity Compromise Investigation

<sub>Microsoft Sentinel / Microsoft Entra ID concepts · KQL · MITRE ATT&CK · Simulated lab</sub>

## Executive summary
This exercise investigates a synthetic identity-security alert involving an account with an unusual sign-in pattern. The analyst correlates authentication events, checks for risky context, constructs an incident timeline and recommends containment and recovery actions.

**Scenario only:** all usernames, IP addresses, locations and event records are fictional. This is not a real customer or employment incident, and the data does not prove that a real account was compromised.

## Objectives
- Establish what happened and which identity is in scope.
- Identify anomalous authentication activity without treating a single signal as proof.
- Build a repeatable timeline from sign-in telemetry.
- Map relevant behaviour to MITRE ATT&CK.
- Recommend validation, containment and recovery steps.

## Scenario
A monitoring rule flags a user account after repeated authentication failures followed by a successful sign-in from a different network context. The analyst must determine whether the pattern is consistent with password guessing, user travel, VPN use, misconfiguration or possible account compromise.

## Lab contents
- [Synthetic sign-in events](data/signin-events.csv)
- [KQL investigation queries](queries/investigation.kql)
- [Investigation notes and decision log](investigation-notes.md)

## Investigation workflow
1. **Validate the alert:** confirm the account, time window, source fields and alert rule logic.
2. **Scope authentication activity:** review successes and failures for the identity and surrounding period.
3. **Compare context:** assess IP, application, device, location fields and authentication method where available. Treat geolocation as approximate.
4. **Correlate:** look for repeated failures, unusual success, unfamiliar device context and subsequent activity.
5. **Assess impact:** identify whether other accounts or resources show related activity.
6. **Respond:** follow the organisation's approved incident process; validate with the user and identity team before disruptive action unless immediate containment is authorised.
7. **Document:** preserve relevant event identifiers, timestamps, query scope, findings and uncertainty.

## Example finding
The supplied synthetic dataset contains a cluster of failed sign-ins followed by a successful event from a different source address. This is suspicious enough to investigate, but it is **not sufficient by itself to conclude compromise**. Confirm device, MFA, user activity and downstream resource access before assigning a final incident verdict.

## MITRE ATT&CK mapping
- **T1110 — Brute Force:** relevant as a hypothesis when repeated authentication failures indicate password guessing. The event pattern alone does not establish the technique.
- **T1078 — Valid Accounts:** relevant if an unauthorised party is confirmed to have used legitimate credentials.

Use the [MITRE ATT&CK website](https://attack.mitre.org/) for current technique descriptions.

## Response recommendations
- Verify the activity with the account owner through a trusted channel.
- Review MFA outcomes, authentication methods and registered devices.
- If compromise is substantiated, revoke active sessions, reset credentials and require strong MFA according to policy.
- Review audit logs for mailbox, application, role and data-access changes.
- Check for persistence, newly registered credentials or suspicious consent grants.
- Record actions, approvals, timestamps and evidence references.

## Limitations
The dataset is intentionally small and synthetic. It does not include full Entra audit logs, device telemetry, conditional access evaluation details or downstream resource events. No real-world attribution or definitive compromise conclusion can be made.

## Reproduce
Open the CSV and run the queries in a Sentinel workspace populated with equivalent table fields, or adapt the query to your own authorised lab schema. Table availability and column names vary by connector and workspace configuration.
