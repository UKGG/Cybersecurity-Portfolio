# SOAR playbook design

```mermaid
flowchart TD
    A[Local alert JSON] --> B[Validate required fields]
    B --> C{Duplicate case ID?}
    C -- Yes --> D[Record duplicate]
    C -- No --> E{Evidence present?}
    E -- No --> F[Manual review]
    E -- Yes --> G{Severity high or critical?}
    G -- Yes --> H[Priority escalation]
    G -- No --> I[Standard investigation]
    F --> J[Log recommendation]
    H --> J
    I --> J
    J --> K[Human approval gate]
```

## Implementation boundary
All paths end at recommendations. A real integration would require explicit approvals, least-privilege service identities, validated target IDs, dry run, rate controls, retry limits, immutable audit events and rollback procedures. Duplicate case IDs in this exercise keep the first record; a real queue should surface conflicting versions for review.

## Test matrix
| Input | Expected |
|---|---|
| High severity with evidence | Priority queue |
| Medium severity with evidence | Standard queue |
| High severity/no evidence | Manual review |
| Duplicate ID | One recommendation, duplicate counted |
| Invalid severity or missing field | Reject input |
| Any valid input | Actions executed equals zero |
