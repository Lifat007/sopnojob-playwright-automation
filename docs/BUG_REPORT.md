# Bug report

Observed on 26 December 2026 on the live site. Severity is the tester's proposal. Every defect has an automated test marked `known_defect`.

| ID | Defect | Severity |
|---|---|---|
| SPJ-01 | Enter key does nothing visible on the forgot-password form | Medium |
| SPJ-02 | Password reset page accepts a weaker password than registration | Medium |
| SPJ-03 | Form labels are not linked to their inputs | Low |
| SPJ-04 | Pinch zoom is disabled | Low |

## SPJ-01: Enter key does nothing visible on the forgot-password form

1. Click "ভুলে গেছেন পাসওয়ার্ড?".
2. Type an email and press Enter.

**Expected:** an OTP is requested. **Actual:** nothing visible happens and no request is sent.
**Likely cause:** the global Enter handler runs the hidden login form.

## SPJ-02: Password reset page accepts a weaker password than registration

1. Request an OTP and reach the second step (the test mocks this response).
2. Enter a 6-digit OTP and the new password `abcdef`.

**Expected:** the registration rule applies (8 characters, upper and lower case, digit, special character).
**Actual:** the page only requires 6 characters and sends the request. The server's own rule was not tested.

## SPJ-03: Form labels are not linked to their inputs

The labels have no `for` attribute, so screen readers do not announce them and clicking one does not focus the field. (WCAG 1.3.1)

## SPJ-04: Pinch zoom is disabled

The viewport tag contains `maximum-scale=1.0`. (WCAG 1.4.4)
