# Hunt report | LAB-HUNT-007

**Synthetic hunt · 13 Dec 2026 UTC · Medium investigative priority**

14:00 and 14:04: DemoHelper.exe (marked unsigned in synthetic data) starts under OfficeViewer.exe on WIN-LAB-01 and WIN-LAB-03. At 14:08 the signed ApprovedMacroHost.exe is a comparison event. At 14:10 AdminTool.exe starts from Explorer on WIN-LAB-03 and merits independent validation.

The two-host recurrence supports the hunt hypothesis within the sample, but does not establish malware, phishing delivery or user execution. Investigate hashes, signature, prevalence, deployment records, process command lines, account role and network relationships. If maliciousness is corroborated, scope fleet-wide and follow authorised containment. Otherwise document confirmed legitimate application behaviour and refine rule logic.

**Detection engineering outcome:** two positive records, three negative/control records for the stated criterion. No performance metrics on enterprise telemetry are claimed.
