# Project 03 — Phishing email investigation

**Email headers · VirusTotal · urlscan.io** | Beginner | Synthetic training exercise

Investigate a reported suspicious email by preserving the message, reviewing authentication headers, extracting safe indicators and evaluating affected recipients.

> All evidence is synthetic. Findings describe the provided lab data, not professional incidents. No live tenant, production logs or real malicious services were accessed.

## Case LAB-PHISH-003
A fictional accounts mailbox reports a message requesting invoice review. Sender and Reply-To differ, authentication checks in the illustrative header fail, and the message includes a defanged example URL. Determine whether the content warrants escalation and whether user interaction is recorded.

## Evidence and deliverables
- [Synthetic message (.eml)](data/suspicious-email.eml), plain text only
- [Message trace](data/message-trace.csv)
- [Indicator register](indicators.csv) — reserved domains and IPs, no live reputation claims
- [Incident report](incident-report.md)
- [Offline parser](../../tools/analyse.py) (`python3 tools/analyse.py phishing`, then compare [expected results](../../expected-results/phishing.json))

## Methodology
1. Export and preserve original email as an authorised attachment, not a forwarded rewrite.
2. Compare From, Reply-To, envelope/Authentication-Results and Received headers; establish trusted mail gateway context before relying on header claims.
3. Defang indicators, check for other recipients and click telemetry, and preserve evidence references.
4. For real authorised investigations, use approved existing VirusTotal/URLScan reports only when organisational policy allows. Never submit private mail, sensitive attachments, or confidential URLs to public services.
5. Recommend containment and user guidance; verify whether interactions occurred.

**Expected conclusion:** suspicious phishing-like message; one delivered recipient and one quarantined recipient; no click observed in this limited trace. Absence of observed clicks is not proof of no interaction.

**ATT&CK:** [T1566 — Phishing](https://attack.mitre.org/techniques/T1566/), [T1566.002 — Spearphishing Link](https://attack.mitre.org/techniques/T1566/002/) (hypothesis).

## Additional hands-on lab case

- [TryHackMe Sentinel — Microsoft impersonation phishing investigation](tryhackme-sentinel-microsoft-impersonation.md): observed email and firewall correlation using KQL; includes the phishing sample, query methodology, investigation timeline, mistakes corrected, impact limits and recommended escalation. This is a separate simulated lab exercise from LAB-PHISH-003.
