# Case report | LAB-PHISH-003

**Training simulation · Medium · 11 Dec 2026 UTC**

| UTC | Event |
|---|---|
| 10:05 | Message delivered to accounts |
| 10:06 | Second recipient quarantined |
| 10:10 | First recipient reports suspicious email |

The illustrative Authentication-Results shows SPF and DMARC failure and no DKIM signature; sender/Reply-To mismatch and invoice lure add suspicion. Two recipients are in scope, but the sample has no recorded clicks. No credential submission or compromise can be concluded.

**Response:** preserve the original message and trace; investigate unique Message-ID and sender across mailboxes; quarantine related messages via approved processes; use approved enrichment rather than submitting private data publicly; educate recipient and check proxy, authentication and endpoint telemetry if interaction is suspected.

**Closure criteria:** all recipients and copies scoped, quarantine verified, user interaction assessed, incident classification and evidence recorded. No real email was sent or removed. ATT&CK mapping is T1566/T1566.002 as a simulated hypothesis.
