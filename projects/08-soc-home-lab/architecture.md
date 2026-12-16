# Proposed SOC architecture

```mermaid
flowchart LR
    subgraph Isolated_lab[Isolated local lab network]
      W[Windows VM: Sysmon + agent] --> M[Wazuh manager]
      U[Ubuntu VM: auth logs + agent] --> M
      Z[Optional Zeek sensor] -. authorised logs .-> M
      M --> I[Indexer]
      I --> D[Dashboard]
    end
    D --> A[Analyst workstation]
    subgraph Optional_cloud[Separate authorised cloud sandbox]
      E[Entra ID sign-in telemetry] --> S[Microsoft Sentinel]
      X[Defender XDR alerts] -. optional connector .-> S
    end
    S -. separate analyst access .-> A
    A --> R[Redacted evidence / incident notes]
```

Telemetry paths are conceptual; verify ingest configuration and permissions before use. The local and cloud environments are separate: no automatic forwarding to a public service is implied.

### Design decisions
- Use isolated virtual networks, least privilege, local access only and snapshots.
- Maintain UTC synchronisation; label lab data and archive only redacted, synthetic evidence.
- Optional cloud workspace can incur costs; configure budget alerts, review licence requirements and delete authorised resources after the exercise.
