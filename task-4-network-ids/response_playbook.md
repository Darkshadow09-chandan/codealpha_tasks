# IDS Alert Response Playbook

## 1. Validate and triage
- Record alert signature, timestamp, sensor, source/destination IPs, ports, and protocol.
- Check whether the alert is a known lab test or expected business activity.
- Correlate with DNS, firewall, endpoint, and authentication logs.
- Determine scope and confidence; an IDS alert is not proof of compromise.

## 2. Contain (authorized operations only)
- Escalate according to the organization's incident process.
- If a host is confirmed compromised, coordinate isolation with the network/endpoint owner.
- Do not automatically block traffic based only on a low-confidence signature.

## 3. Preserve evidence
- Export relevant alert records and time-bounded logs.
- Preserve hashes and timestamps where appropriate.
- Restrict access to evidence and avoid collecting unrelated personal data.

## 4. Eradicate and recover
- Remove the confirmed cause, patch affected systems, rotate exposed credentials, and restore from trusted sources as directed by the incident lead.
- Monitor for recurrence and validate normal service.

## 5. Lessons learned
- Tune signatures to reduce false positives.
- Document the timeline, decisions, impact, and corrective actions.
- Update detection rules and runbooks after review.

## Response matrix

| Severity | Example handling |
|---|---|
| Informational | Record and trend; no disruptive action. |
| Medium | Analyst review and log correlation. |
| High / confirmed | Escalate promptly; coordinate containment and evidence preservation. |

This playbook is a training template. Follow your organization's approved incident-response and legal procedures.
