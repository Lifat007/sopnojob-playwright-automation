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
| Profile and exam reminder | Edit, rejected data, required fields, photo upload | `tests/test_profile.py` |
| Videos and Job Solution | Navigation, video search, empty category | `tests/test_video_and_exams.py` |
| Search | Results, no results, server error | `tests/test_search.py` |
| Real account | Read-only smoke check, run only when a test account is configured | `tests/test_live_account.py` |

## Out of scope

- Ready-made model tests and premium accounts.
- Payments, Google sign-in, real email and OTP delivery.
- Load and penetration testing.

## Known limits

- Form tests and logged-in tests use simulated replies. They verify the front end, not the server.
- Texts come from the live site and can change.

## Manual check with a real account

Done on 27 and 28 December 2026 with a dedicated test account. Changed profile data was restored afterwards.

| Area | Result |
|---|---|
| Counts of subjects, chapters, questions and videos in six free subjects | Match the content |
| MCQ practice, three answers | Score and totals correct |
| Model test, five questions, two skipped | Score, review and totals correct, second submit rejected |
| Photo upload | PNG accepted, text file and fake PNG rejected, over 5 MB blocked |
| Video | Plays |
| Logout | Session ends, private API answers 401 |
| Password reset | OTP email arrived at once, login with the new password works |
| Profile validation | See SPJ-07, SPJ-08 and SPJ-12 |
