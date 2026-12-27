# Test plan

## Scope

Public pages and forms that can be tested without an account.

| Area | Technique | File |
|---|---|---|
| Login | Negative cases, mocked server errors, offline | `tests/test_login.py` |
| Registration | Equivalence classes for email, phone, password | `tests/test_register.py` |
| Password reset | Two-step flow with a mocked OTP | `tests/test_password_reset.py` |
| HTTP and accessibility | Anonymous API access, headers, labels, zoom | `tests/test_http_and_accessibility.py` |

## Out of scope

- Areas behind login (model tests, profile, videos): these need a test account.
- Payments, Google sign-in, real email and OTP delivery.
- Load and penetration testing.

## Known limits

- Form tests use mocked responses. They verify the front end, not the server.
- Texts come from the live site and can change.
