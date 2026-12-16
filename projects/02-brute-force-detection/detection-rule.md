# Detection specification

| Property | Example |
|---|---|
| Rule ID | LAB-AUTH-002 |
| Name | Concentrated authentication failures |
| Source | SigninLogs |
| Schedule concept | 15 minutes; allow ingestion latency |
| Grouping | IPAddress and fixed 15-minute time bins |
| Threshold | At least 10 non-success sign-ins |
| Enrichment | Distinct users, subsequent successes, trusted egress context |
| Severity | Medium initially; elevate with corroboration |
| ATT&CK | T1110; T1110.003 hypothesis |

For production, evaluate rolling-window boundary misses, failure result codes, known proxies, service accounts, baseline noise, duplicates/overlapping windows and delayed ingestion. Use incident grouping and record tuning rationale. Do not globally suppress trusted networks without review.

### Test cases
- Positive: 12 failures, 3 identities, one success from same IP -> alert.
- Negative: two failures then expected success -> no alert.
- Boundary: 9 failures in same bin -> no alert; 10 -> alert.
- Edge: split across bin boundary -> evaluate rolling-window variant separately.
