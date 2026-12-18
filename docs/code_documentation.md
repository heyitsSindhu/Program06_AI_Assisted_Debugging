# Code Documentation
## Shopping cart (JavaScript)
Purpose: add/remove products and calculate totals. Inputs: name, price, positive integer quantity. Outputs: cart and numeric total. Validation rejects blank names, invalid/negative prices and invalid quantities. Run: `node fixed_code/shopping_cart_fixed.js`; test: `node tests/test_shopping_cart.js`.
## Data pipeline (Python)
Purpose: manage records and parse monetary values. Uses Decimal for accuracy; invalid amounts raise ValueError. Run tests: `python -m unittest discover -s tests -v`.
## Authentication SQL
Uses unique usernames and password-hash storage. Application must use parameterized queries, verify passwords with a trusted hashing library, and protect sessions. SQL is a schema/security example, not a complete authentication system.
