# TryHackMe Sentinel Phishing Investigation — Microsoft Impersonation

**Portfolio case study | SOC alert triage | Microsoft Sentinel / KQL | Training lab | 16 December 2026**

> **Scope:** This is a TryHackMe simulated investigation, not an incident in a live organisation. The case is separate from the offline synthetic LAB-PHISH-003 scenario in this project's main README. Values are transcribed from the learner's observed lab results. IP addresses/domains are lab indicators, not independently verified live threats. URLs are defanged outside KQL examples; do not visit them.

## Executive summary

I investigated an email impersonating Microsoft that warned of unusual account sign-in activity and directed an employee to a lookalike sign-in website. I used Microsoft Sentinel's Kusto Query Language (KQL) to correlate email telemetry with firewall traffic. The firewall recorded an **allowed connection** from the recipient's workstation to the suspicious URL **69 seconds** after the email was received.

**Disposition:** True positive phishing email; **escalation recommended** due to possible credential exposure. An allowed web connection does **not** establish that the user submitted credentials or that the account was compromised. The observed evidence establishes **one recipient and one matching outbound firewall event** in the searches described, not a proven organisation-wide campaign.

## Alert and affected entities

| Item | Lab evidence |
| --- | --- |
| Date | 2026-12-16 (lab timestamps; time zone not independently verified) |
| Email logged | 21:16:27.832 |
| Suspicious website accessed | 21:17:36.832 |
| Subject | Unusual Sign-In Activity on Your Microsoft Account |
| Sender | `no-reply@m1crosoftsupport.co` |
| Recipient | `c.allen@thetrydaily.thm` |
| Employee | Charlotte Allen |
| Department | Web Development |
| Hostname | `win-3463` |
| Workstation / firewall `SourceIP` | `10.20.2.25` |
| Website / firewall `URL_s` | `https://m1crosoftsupport.co/login` |
| Observed firewall destination | `45.148.10.131` |
| Firewall decision | `allowed` |
| IP stated *inside the email* | `102.89.222.143` (unverified claim; **not** the observed firewall destination) |
| Email attachment | None indicated in alert |

### Sample phishing email (faithful summary, not verbatim export)

> **From:** no-reply@m1crosoftsupport[.]co  
> **To:** c.allen@thetrydaily.thm  
> **Subject:** Unusual Sign-In Activity on Your Microsoft Account  
>
> We noticed unusual sign-in activity on your Microsoft account from Lagos, Nigeria (IP `102.89.222.143`). Secure your account immediately by visiting `hxxps://m1crosoftsupport[.]co/login`.

This reconstruction captures the reported wording and indicators; the original full email/headers were not exported for this case. The warning relies on **brand impersonation**, **lookalike-domain typosquatting** (`m1crosoft` substitutes the digit 1 for the letter i), and **urgency**. The sender address appearing to be Microsoft-like does not on its own prove header spoofing; SPF/DKIM/DMARC or full headers would be needed for that narrower conclusion.

## How I searched Sentinel: methodology and KQL

### 1. Find the current data table before filtering

When the lab workspace or data ingestion changed, I did not assume the prior table name still applied. In Sentinel Logs, discover available tables and validate the relevant schema before writing detailed filters.

```kql
search *
| summarize Count = count() by $table
| order by Count desc
```

In this lab the working table was `tbl121792021_CL` (87 records seen at discovery). It held different event types, distinguished by `datasource_s`.

**Field decision guide:**

| Question | Data source | Filter field | Useful output columns |
| --- | --- | --- | --- |
| Was an email delivered / who received it? | `email` | `sender_s`, `recipient_s`, `subject_s` | `timestamp_s`, `sender_s`, `recipient_s`, `subject_s`, `content_s` |
| Did anyone request the suspicious URL? | `firewall` | `URL_s` | `timestamp_s`, `SourceIP`, `DestinationIP_s`, `URL_s`, `Action_s` |
| What did the affected workstation do? | `firewall` | `SourceIP` | `timestamp_s`, `DestinationIP_s`, `URL_s`, `Action_s` |
| Was the connection permitted? | `firewall` | `Action_s` (inspect output) | `Action_s`, `Rule_s` when available |

**Core logic:** Select the table, select the event source, then select the **field representing the question being investigated**. Email sender information should not be confused with firewall source or destination IPs.

### 2. Search email events

Check whether the suspicious sender appears in email logs and identify recipients and timestamps.

```kql
tbl121792021_CL
| where datasource_s == "email"
| where sender_s == "no-reply@m1crosoftsupport.co"
| project timestamp_s, sender_s, recipient_s, subject_s, content_s
| order by timestamp_s asc
```

**Observed:** One matching email in the queried results, to Charlotte Allen, logged at `2026-12-16 21:16:27.832`. The alert described an unusual sign-in warning and a link to the fake login page.

For broader email scoping, the following is a **suggested follow-up**, not a separately confirmed result:

```kql
tbl121792021_CL
| where datasource_s == "email"
| where sender_s contains "m1crosoftsupport.co"
    or content_s contains "m1crosoftsupport.co"
| project timestamp_s, sender_s, recipient_s, subject_s
| order by timestamp_s asc
```

A domain search may find additional recipients and variants that an exact sender search misses.

### 3. Pivot from the email URL to firewall evidence

To check for interaction with the suspicious website, search by **destination URL**, across **all workstation source IPs** first.

```kql
tbl121792021_CL
| where datasource_s == "firewall"
| where URL_s contains "m1crosoftsupport.co"
| project timestamp_s, SourceIP, DestinationIP_s, URL_s, Action_s
| order by timestamp_s asc
```

**Observed firewall match:**

```text
2026-12-16 21:17:36.832
SourceIP         10.20.2.25
DestinationIP_s  45.148.10.131
URL_s            https://m1crosoftsupport.co/login
Action_s         allowed
```

**Why `contains`?** Exact equality with a full URL can miss other paths or parameters. Searching the domain catches more variants (though substring searches can also produce false matches; inspect returned values carefully). Do not use the email's claimed Lagos IP as the firewall **source** IP.

### 4. Pivot from the observed source IP to the full workstation timeline

Correlate `SourceIP = 10.20.2.25` with the employee directory identifying Charlotte's `win-3463` workstation. Then pull **all** firewall events for that workstation to look before and after the suspicious connection.

```kql
tbl121792021_CL
| where datasource_s == "firewall"
| where SourceIP == "10.20.2.25"
| project timestamp_s, SourceIP, DestinationIP_s, URL_s, Action_s
| order by timestamp_s asc
```

This investigation used the internal IP as an endpoint identifier. It did **not** treat the email's claimed `102.89.222.143` as a proven attacker source.

### 5. Reconstruct the sequence and assess evidence limits

| Time (2026-12-16) | Observed event | Interpretation |
| --- | --- | --- |
| 21:13:18.832 | Google search about competitor analysis tools | No obvious phishing connection |
| 21:16:26.832 | Facebook Ads Manager and Asana traffic | No obvious phishing connection |
| 21:16:27.832 | Suspicious email logged | Inbound lure |
| 21:16:49.832 | Internal inventory/reorders site | Internal business activity |
| 21:17:10.832 | Internal admin/orders site | Internal business activity |
| **21:17:36.832** | **`m1crosoftsupport.co/login` — allowed** | **Observed visit/connection to suspect site** |
| 21:18:37.832 | Google search about managing Asana tasks | No obvious phishing connection |

There was roughly **69 seconds** between the logged email and the website request. This supports a plausible email-to-click relationship but does not prove the email was the only route to the URL. The supplied firewall events showed no *obvious* further malicious destinations, which is **not proof of no compromise**. Firewall URL logging alone does not show credentials entered into a page.

## Real investigation struggles and corrections

The learning process included incorrect KQL and attribution assumptions. Recording them demonstrates how I revised my approach rather than presenting only a polished result.

| Attempt / misunderstanding | Why it was wrong | Correction / lesson |
| --- | --- | --- |
| Filtered `SourceIP == "102.89.222.143"` | That number was only a claimed login IP in the phishing message, not Charlotte's workstation IP. | Search the suspicious `URL_s` across all source IPs; treat email body claims as untrusted. |
| Wrote `sourceURL_s == "https://m1crosoftsupport.co/login"` | The field name did not match the firewall schema (`URL_s`). | Verify column names in results; use `URL_s contains "m1crosoftsupport.co"` to scope paths. |
| Wrote `URL_s contains "*"` to retrieve all network events | `contains "*"` looks for a literal asterisk; it is not a wildcard for all URLs. | Remove the URL filter; filter `SourceIP == "10.20.2.25"`. |
| Forgot which field identifies the initiating host | Risk of confusing destination, source, and email-provided IPs. | `SourceIP` = initiator; `DestinationIP_s` = network destination; `URL_s` = requested URL. |
| Proposed blocking the IP in the email body | It was an attacker-controlled narrative claim, not a corroborated destination. | Use observed destination `45.148.10.131` for a block assessment, alongside domain-based controls. |
| Identified `10.20.2.25` as the phishing destination | It is Charlotte's internal source address. | Read `DestinationIP_s` for the site: `45.148.10.131`. |
| Described this as a phishing **campaign** | The reviewed evidence showed one email and one recipient, not broad distribution. | Say **confirmed phishing alert**; hunt across senders/recipients before claiming a campaign. |
| Considered a clean online URL/IP result exculpatory | Reputation tools can miss new or short-lived phishing infrastructure. | Correlate content, lookalike domain and observed permitted website connection; use enrichment as supporting, not decisive, evidence. |

The **key analytical habit** learned: before running a query, state the investigative question and map it to the corresponding data source and field.

## Findings, classification and escalation

**True positive:** The email contained a suspicious Microsoft lookalike URL and a social-engineering pretext. A matching web connection from the recipient's workstation was logged and allowed. This supports classification of the alert as a genuine phishing attempt, rather than a benign notification.

**Escalation recommended:** Possible account credential exposure after an allowed connection to the suspected login page. Escalation permits identity sign-in review, containment approval, organisation-wide scoping and further telemetry checks. **Credential submission, malware execution, successful account takeover and a wider campaign were not confirmed.**

## Recommended response (not claimed as executed)

1. Notify incident response / identity team and preserve email, firewall and authentication logs.
2. Review Charlotte's Microsoft/Entra sign-in activity, MFA changes, unusual sessions and token issuance; verify with the user whether any credentials were entered.
3. If indicated by policy and risk, reset credentials and revoke active sign-in sessions/refresh tokens. Review registered MFA methods and remove unauthorised changes rather than blindly deleting all MFA.
4. Quarantine the suspicious message and search for other recipients, sender variants and similar subjects/domains.
5. Block or otherwise deny access to `m1crosoftsupport.co` at web/DNS/email controls. Assess `45.148.10.131` for IP-level controls only after considering shared hosting and collateral impact.
6. Hunt for other firewall connections to the domain/IP and monitor for further sign-in anomalies. Provide targeted user awareness guidance.

## Indicators and attribution confidence

| Indicator | Role | Confidence / caveat |
| --- | --- | --- |
| `no-reply@m1crosoftsupport[.]co` | Suspicious sender address | Observed email field; not proof of mail-header spoofing |
| `m1crosoftsupport[.]co` | Lookalike phishing domain | Present in email and firewall URL |
| `hxxps://m1crosoftsupport[.]co/login` | Phishing login lure | Email URL matched firewall activity |
| `45.148.10.131` | Website's observed destination IP | Firewall evidence; investigate shared-hosting risk before blanket block |
| `10.20.2.25` | Affected workstation's source IP | **Not** an attacker IP |
| `102.89.222.143` | IP alleged in phishing email body | **Unverified claim, not a confirmed IOC** |

## Further validation I would seek

- Original email headers and authentication results (SPF/DKIM/DMARC), message ID and mail-gateway verdict.
- Additional email recipients and firewall requests from other devices.
- Identity-provider sign-ins and risk events after the click; MFA registration or consent changes.
- Endpoint/browser evidence or secure web proxy logs showing page and form activity, where available.
- Firewall time zone, data retention and coverage, and source-to-host mapping at the event time.

## Skills demonstrated

**Microsoft Sentinel · KQL · Email triage · URL/domain investigation · Firewall correlation · Incident timelines · False-positive control · Evidence-driven escalation · SOC documentation**

**MITRE ATT&CK context:** [T1566.002 — Spearphishing Link](https://attack.mitre.org/techniques/T1566/002/) is consistent with the observed lure. This is a technique mapping, not proof of later-stage compromise.

---

*Prepared as a hands-on SOC learning write-up from a simulated TryHackMe Sentinel phishing exercise. Queries and timestamps reflect the observed lab data; suggested follow-up hunting and response actions are clearly identified as such.*
