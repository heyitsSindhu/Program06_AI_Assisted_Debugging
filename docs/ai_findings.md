# Phase 3 – AI Findings
Prompt: Review the supplied code for runtime, logic, semantic, security and maintainability bugs. Give cause, impact, safe fix and a test for each finding.
| ID | AI finding | Verification |
|---|---|---|
| A01 | Off-by-one cart loop | Confirmed by tracing final iteration |
| A02 | Discount input needs a defined 0–1 rate | Confirmed with boundary values |
| A03 | Validate and convert price | Confirmed with invalid and numeric-string input |
| A04 | Array mutation during forEach | Confirmed with adjacent matching items |
| A05 | Mutable Python default argument | Confirmed by repeated calls |
| A06 | Regex should match complete code | Confirmed with ABC-123 |
| A07 | Invalid amount should raise an error | Confirmed with invalid text |
| A08 | Plaintext passwords are unsafe | Security review |
| A09 | SQL concatenation permits injection | Security review |
| A10 | Password must not be returned | Security review |
AI suggestions were checked against source code; AI output is advisory, not automatically trusted.
