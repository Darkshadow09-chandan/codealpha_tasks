# Task 3 — Secure Coding Review

This review uses a small fictional Python login example. The vulnerable version is intentionally unsafe for static review only; the secure version demonstrates safer patterns. Neither file implements a real authentication service.

## Run the static analyzer

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
bandit -r .
```

Review `SECURITY_REVIEW.md` for findings, impact, and remediation.

## Important

The vulnerable sample is not intended to be deployed. It uses a hard-coded demonstration secret and unsafe SQL construction to make review findings visible. Do not use real credentials or production data.
