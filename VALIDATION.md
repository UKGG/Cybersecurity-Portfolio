# Validation log

**16 December 2026 — offline source and sample validation**

- Python 3.12: `python3 -m unittest discover -s tests -v` — 5 tests passed, including all eight expected result comparisons, threshold boundary, duplicate handling, missing evidence and invalid severity.
- `python3 tools/analyse.py all` — completed successfully.
- Relative Markdown links checked against the repository file structure.
- Identity report PDF generated and rendered for visual review; includes a synthetic sign-in chart, not a live product screenshot.

## Not validated against a live service
Sentinel, Defender XDR, Splunk, Wazuh, Wireshark/Zeek, VirusTotal and urlscan.io were not accessed or deployed for these exercises. KQL and SPL are illustrative platform queries, PowerShell examples have not been executed in this build environment, and the home lab is a proposed architecture. The offline Python scripts and supplied data are the reproducible, validated portion. Browser-based website publishing depends on repository Pages configuration.
