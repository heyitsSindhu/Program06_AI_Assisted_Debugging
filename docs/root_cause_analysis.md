# Root Cause Analysis
| Bug | Root cause | Correction |
|---|---|---|
| Cart crash | Inclusive loop boundary | Use reduce / valid array bounds |
| Discount | Unclear rate convention | Validate rate from 0 to 1 |
| Price | Unvalidated input | Convert to number and validate |
| Removal | Mutating during iteration | Find index then remove |
| Shared list | Mutable default | Use None and create fresh list |
| Regex | Incomplete pattern | Match complete 3-digit code |
| Invalid amount | Broad exception hidden as zero | Raise ValueError; use Decimal |
| Password storage | Plaintext credential | Store secure password hash |
| SQL injection | Concatenated user input | Parameterized query |
| Password exposure | Selecting secret field | Return only required non-secret columns |
