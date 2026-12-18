# Phase 2 – Manual Bug Hunt (completed)
| ID | File | Bug | Type | Reason / impact |
|---|---|---|---|---|
| M01 | shopping_cart.js | Loop uses i <= cart.length | Runtime | Reads past last array element; undefined.total causes crash |
| M02 | shopping_cart.js | Discount convention unclear | Logic | Passing 10 for 10% makes calculation invalid; use 0.10 |
| M03 | shopping_cart.js | Price not validated/normalized | Semantic | Invalid or negative values can enter cart |
| M04 | shopping_cart.js | Splice inside forEach | Logic | Removing adjacent matches can skip an item |
| M05 | data_pipeline.py | Mutable default list | Logic | State is shared between calls |
| M06 | data_pipeline.py | Regex only matches one digit | Logic | ABC-123 is not extracted fully |
| M07 | data_pipeline.py | Invalid amount silently becomes zero | Semantic | Hides corrupt input |
| M08 | authentication.sql | Plaintext passwords | Security | Credential disclosure |
| M09 | authentication.sql | SQL string concatenation | Security | SQL injection risk |
| M10 | authentication.sql | Password selected in result | Security | Sensitive data exposure |
