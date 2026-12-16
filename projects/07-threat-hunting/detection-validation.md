# Hunt-to-detection validation

| Test | Expected |
|---|---|
| Unsigned helper with office parent on two hosts | Both hits, one file name |
| Signed office helper | Excluded |
| Signed services updater | Excluded |
| Signed admin tool from Explorer | Excluded from this hypothesis; review separately |
| Missing signature metadata | Investigate separately, do not assume unsigned |

In a real deployment, obtain signer trust, file origin, prevalence, command-line and endpoint protection context. Track true/false positives per rule version and validate ingestion and event coverage. Never exclude by file name alone if identity/signature can be verified.

**Operationalisation:** define rule logic and owner; replay historical authorised telemetry; peer review; initially monitor in audit mode; document tuning and threshold changes; alert on rule health. No live rule created.
