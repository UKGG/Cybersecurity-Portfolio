# Gennaro Giroletta | Cybersecurity Portfolio

**Enterprise IT · Cyber Defence · Security Operations**

A practical cybersecurity learning portfolio focused on SOC investigations, identity and endpoint security, detection engineering, and evidence-led incident response. Designed to complement my enterprise IT infrastructure, incident management and escalation background while preparing for Senior SOC Analyst / Cyber Event Analyst opportunities.

[Project index](projects/README.md) · [Professional profile](PROFILE.md) · [Learning & certifications](certifications/README.md) · [Portfolio website source](index.html)

## Projects

| Project | Tools and focus | Lab status |
|---|---|---|
| [01 · Identity compromise investigation](projects/01-identity-compromise/) | Microsoft Sentinel · Entra ID · Defender XDR · KQL | Simulated case + offline evidence |
| [02 · Brute-force & password-spray detection](projects/02-brute-force-detection/) | Microsoft Sentinel · KQL · Python | Simulated case + offline evidence |
| [03 · Phishing email investigation](projects/03-phishing-investigation/) | Email headers · VirusTotal · urlscan.io | Simulated case + offline evidence |
| [04 · Endpoint malware triage](projects/04-endpoint-malware/) | Sysmon · Windows events · Defender XDR | Simulated case + offline evidence |
| [05 · Network traffic forensics](projects/05-network-forensics/) | Wireshark · Zeek · Python | Simulated case + offline evidence |
| [06 · SOC automation & response](projects/06-soar-automation/) | Python · PowerShell · SOAR | Simulated case + offline evidence |
| [07 · Threat hunting & detection engineering](projects/07-threat-hunting/) | KQL · Splunk SPL · MITRE ATT&CK | Simulated case + offline evidence |
| [08 · Enterprise SOC home lab](projects/08-soc-home-lab/) | Wazuh · Windows · Ubuntu · Sentinel | Design + offline exercise |

Start with [identity compromise](projects/01-identity-compromise/), including a [PDF incident report](projects/01-identity-compromise/Incident-Report.pdf), then explore the [SOAR playbook](projects/06-soar-automation/playbook.md) and [hunt-to-detection validation](projects/07-threat-hunting/detection-validation.md).

## Reproduce the evidence

Clone this public repository and work from the root:

```bash
git clone https://github.com/UKGG/Cybersecurity-Portfolio.git
cd Cybersecurity-Portfolio
python3 tools/analyse.py all
python3 -m unittest discover -s tests -v
```

The offline Python analyser uses only the standard library. Each project includes a scenario, evidence, findings, response recommendations and limitations. [Expected outputs](expected-results/) are used in the tests. The supplied KQL/SPL/PowerShell examples are not claimed to be deployed or validated in live platforms.

## Investigation approach

1. Validate alert, telemetry and time window.
2. Scope related identities, resources, devices and network events.
3. Correlate evidence and build a UTC timeline.
4. Separate observations from hypotheses; assess confidence and business impact.
5. Recommend proportionate containment, recovery and monitoring, subject to approvals.
6. Document findings and tune detections to reduce noise.

## Professional and learning focus

Microsoft Sentinel, Entra ID, Defender XDR, Sysmon, Windows event logs, network forensics, Wazuh, KQL, Splunk SPL, Python and PowerShell. See [learning and credentials](certifications/) and [authorised practice plan](PRACTICE-PLAN.md).

## Scope and ethics

**All included cases use synthetic evidence.** Example IPs and domains are reserved for documentation, and scenario names are fictional. The portfolio is a study and demonstration resource, not a claim of completed professional incidents, live SIEM deployment or certification attainment. The home lab is a design and runbook; deploy it only within an environment you own or have explicit permission to use.

GitHub: [UKGG](https://github.com/UKGG).
