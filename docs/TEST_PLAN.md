# Test plan

## Scope

Public pages and forms, and the main flows of a logged-in user.

| Area | Technique | File |
|---|---|---|
| Login | Negative cases, mocked server errors, offline | `tests/test_login.py` |
| Registration | Equivalence classes for email, phone, password | `tests/test_register.py` |
| Password reset | Two-step flow with a mocked OTP | `tests/test_password_reset.py` |
| HTTP and accessibility | Anonymous API access, headers, labels, zoom | `tests/test_http_and_accessibility.py` |
| Home, menus, session | Navigation, free and premium user, expired session, logout | `tests/test_home_and_navigation.py` |
| MCQ practice | Grading, paging, resume, request content | `tests/test_practice.py` |
| Model test | Settings, submit and cancel, time limit with a fake clock | `tests/test_model_test.py` |
| Profile and exam reminder | Edit, rejected data, required fields | `tests/test_profile.py` |
| Search | Results, no results, server error | `tests/test_search.py` |
| Real account | Read-only smoke check, run only when a test account is configured | `tests/test_live_account.py` |

## Out of scope

- Videos, exam batches, ready-made model tests and photo upload.
- Payments, Google sign-in, real email and OTP delivery.
- Load and penetration testing.

## Known limits

- Form tests and logged-in tests use simulated replies. They verify the front end, not the server.
- Texts come from the live site and can change.
