# Task 4 — Network Intrusion Detection System

This task uses Suricata as a network-based IDS. The included local rules demonstrate alerting on selected DNS and HTTP patterns. They are starter examples, not a complete detection policy.

## Setup overview

1. Install Suricata using the official instructions for your operating system.
2. Identify the interface and HOME_NET for your own lab.
3. Add the rules from `local.rules` to the Suricata rules directory.
4. Ensure the configuration loads `local.rules` and configure `HOME_NET`.
5. Validate configuration and run in IDS mode.

Example commands (paths vary by OS/package):

```bash
sudo suricata -T -c /etc/suricata/suricata.yaml
sudo suricata -i eth0 -c /etc/suricata/suricata.yaml
```

Review `fast.log` and `eve.json` in the configured log directory. Use `suricata.yaml.example` as a reference only; merge the relevant settings into your installed configuration rather than replacing the full vendor configuration.

## Safe testing

Generate ordinary DNS/HTTP activity from a lab client you control. Do not test against third-party networks. Validate rules against sample PCAPs or an isolated lab before relying on alerts.

## Response

See `response_playbook.md` for triage, containment, evidence preservation, recovery, and lessons learned. This project is IDS-only: it does not automatically block traffic.
