# Cybersecurity Internship Portfolio

A practical portfolio covering the four internship tasks: packet analysis, phishing awareness, secure code review, and network intrusion detection.

> **Authorized-lab use only.** Capture traffic only on networks and devices you own or have explicit permission to monitor. Do not inspect other people's private traffic. Payload previews are disabled by default.

## Repository structure

```text
cybersecurity-internship-portfolio/
├── task-1-network-sniffer/
│   ├── sniffer.py
│   ├── requirements.txt
│   └── README.md
├── task-2-phishing-awareness/
│   ├── awareness_module.html
│   ├── presentation.md
│   └── README.md
├── task-3-secure-coding-review/
│   ├── vulnerable_app.py
│   ├── secure_app.py
│   ├── requirements-dev.txt
│   ├── SECURITY_REVIEW.md
│   └── README.md
├── task-4-network-ids/
│   ├── local.rules
│   ├── suricata.yaml.example
│   ├── response_playbook.md
│   └── README.md
└── .gitignore
```

## Tasks at a glance

| Task | Deliverable | Main technology |
|---|---|---|
| 1. Basic Network Sniffer | Python packet capture and protocol summary | Scapy |
| 2. Phishing Awareness | Training module, slides, interactive quiz | HTML / Markdown |
| 3. Secure Coding Review | Vulnerable example, corrected example, findings | Python, Bandit |
| 4. Network IDS | Suricata local rules and response playbook | Suricata |

## Quick start

Each task has its own README with setup and run instructions. Use a virtual environment for Python dependencies.

### Suggested evidence for internship submission

1. Add screenshots of the sniffer running against your own lab traffic.
2. Open `awareness_module.html` in a browser and capture the quiz result.
3. Run Bandit against the sample code and include the output in your report.
4. Run Suricata in a controlled lab, then include sanitized alert output.

Do not commit packet captures, real credentials, private IP inventories, personal data, or unredacted logs.

## Learning outcomes

- Identify common network protocols and packet fields.
- Recognize phishing indicators and social-engineering pressure tactics.
- Explain common coding weaknesses and practical remediations.
- Configure basic network IDS signatures and an incident-response workflow.

## Disclaimer

This repository is an educational demonstration, not a production security product or a substitute for a professional security assessment. Test only in an authorized environment.
