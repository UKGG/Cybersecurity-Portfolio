# Case report | LAB-NET-005

**Synthetic network investigation · Low/Medium · 12 Dec 2026 UTC**

- 11:59:55: DNS maps telemetry.example.test to reserved IP 203.0.113.90.
- 12:00–12:05: six completed TCP connections to port 443 by 192.0.2.10, 60 seconds apart.
- 12:05:15: unrelated 192.0.2.11 connects once to a separate IP.

The periodic flow is a hunt lead, not confirmed beaconing. The client sends 720 bytes in aggregate; responders return 1,560 bytes. No payload, process identity, TLS certificate or known malicious reputation is present.

**Scope:** one source/destination pair and one comparison host. **Response:** correlate with process and asset inventory; identify whether the activity matches an approved agent or service; review proxy/TLS metadata and baseline; if corroborated malicious, request authorised blocks and containment; otherwise document a justified benign closure. No actual traffic or threat-intelligence query performed.
