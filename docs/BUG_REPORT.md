# Bug report

Observed on 26 and 27 December 2026 on the live site. Severity is the tester's proposal. Every defect has an automated test marked `known_defect`.

| ID | Defect | Severity |
|---|---|---|
| SPJ-01 | Enter key does nothing visible on the forgot-password form | Medium |
| SPJ-02 | Password reset page accepts a weaker password than registration | Medium |
| SPJ-03 | Form labels are not linked to their inputs | Low |
| SPJ-04 | Pinch zoom is disabled | Low |
| SPJ-05 | "Subjects" tab in the bottom menu opens the home screen | Low |
| SPJ-06 | Model test question count shows a number above the maximum | Low |
| SPJ-07 | Profile form sends an invalid phone number | Medium |
| SPJ-08 | Exam reminder accepts a past date | Low |
| SPJ-09 | Failed search shows an empty page without a message | Medium |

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

SPJ-05 to SPJ-09 need a logged-in user. For SPJ-07 to SPJ-09 the server reply was simulated, so the server's own checks were not tested.

## SPJ-05: "Subjects" tab in the bottom menu opens the home screen

1. Log in on a phone-sized screen.
2. Tap the second tab, "Subjects".

**Expected:** the subject list opens and the tab is highlighted. **Actual:** the top of the home screen opens and the Home tab is highlighted.

## SPJ-06: Model test question count shows a number above the maximum

1. Open the model test screen and choose a category.
2. Type `99999` as the number of questions.

**Expected:** the field changes to the maximum. **Actual:** the label and slider use the maximum, but the field still shows `99999`.

## SPJ-07: Profile form sends an invalid phone number

1. Open Profile and edit the profile.
2. Enter `abc` as the phone number and save.

**Expected:** an error, as on the registration form. **Actual:** the page sends `abc` to the server without a check.

## SPJ-08: Exam reminder accepts a past date

1. Open Profile, enter an exam name and the date 1 January 2020, and save.

**Expected:** an error. **Actual:** the page sends the past date to the server.

## SPJ-09: Failed search shows an empty page without a message

1. Open search and type a word while the server answers with an error (simulated 500).

**Expected:** an error message. **Actual:** the results disappear and the page stays empty.
