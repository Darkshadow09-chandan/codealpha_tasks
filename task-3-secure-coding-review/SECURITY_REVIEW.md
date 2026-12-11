# Secure Coding Review Report

## Scope and method

- Language: Python
- Target: `vulnerable_app.py`, a small fictional login-related example
- Method: manual source inspection and Bandit static analysis
- Limitation: this is a focused educational review, not a full application penetration test.

## Findings

| ID | Finding | Risk | Evidence | Recommendation |
|---|---|---|---|---|
| SCR-01 | SQL injection | High | SQL query is built by concatenating `username` into the query string. | Use parameterized queries; validate input; use least-privileged database accounts. |
| SCR-02 | Hard-coded secret | High | `API_TOKEN` is stored directly in source code. | Load secrets from a secret manager or protected environment configuration; rotate exposed secrets. |
| SCR-03 | Sensitive debug output | Medium | Complete user object is printed. | Use structured logging and exclude passwords, tokens, session IDs, and sensitive personal data. |

Risk labels are qualitative for this training example and should be validated against the real application's exposure and controls.

## Remediation status

The companion `secure_app.py` demonstrates parameterized SQL, environment-based secret loading, and minimal logging. A production system should additionally use a vetted authentication framework, secure password hashing, access controls, secret rotation, and security tests.

## Validation

Run:

```bash
pip install -r requirements-dev.txt
bandit -r .
```

Bandit may report intentional issues in the vulnerable demonstration file. Review the output and distinguish those expected training findings from issues in the corrected example.

## Conclusion

The highest-priority fixes are to parameterize database queries and remove secrets from source control. Logging should also be minimized to prevent accidental disclosure.
