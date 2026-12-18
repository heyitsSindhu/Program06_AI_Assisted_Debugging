# Manual vs AI Comparison
| Area | Manual | AI | Conclusion |
|---|---|---|---|
| Off-by-one loop | Found | Found | Both identify clear runtime defect |
| Mutable default | Found | Found | Repeated-call test confirms it |
| Regex truncation | Found | Found | Test input exposes defect |
| SQL injection | Found | Found | Parameterized queries are required |
Summary: 10 manual findings; 10 AI findings; 10 verified findings; 0 false positives in this worked example. AI speeds up review, but human verification and tests remain essential.
