# Case report | LAB-AUTH-002

**Synthetic evidence · 11 Dec 2026 UTC · Medium, investigate promptly**

| UTC | Evidence |
|---|---|
| 09:00–09:11 | 12 failures from 198.51.100.50 across Alex, Jamie and Sam |
| 09:02–09:07 | 2 failures and a success from 192.0.2.20 for Pat |
| 09:13 | Alex succeeds from first source |

One source qualifies under the proposed detection. Multiple identities suggest possible password spraying (T1110.003), but the data do not establish whether passwords were reused, whether a shared proxy generated events or whether Alex's login was unauthorised.

**Scope:** three targeted fictional identities, one success requiring validation; the second source is a negative control.

**Response:** review MFA, device and application events, contact Alex via trusted channel, assess related alerts and authorised blocking options; escalate if additional evidence supports takeover. Preserve the result, tune threshold based on observed noise, and document closure criteria. No live response performed.
