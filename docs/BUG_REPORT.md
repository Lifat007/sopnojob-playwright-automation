# Bug report

Observed on 26 and 27 December 2026 on the live site. Severity is the tester's proposal. Every defect except SPJ-13 has an automated test marked `known_defect`.

| ID | Defect | Severity |
|---|---|---|
| SPJ-01 | Enter key does nothing visible on the forgot-password form | Medium |
| SPJ-02 | Password reset page accepts a weaker password than registration | Medium |
| SPJ-03 | Form labels are not linked to their inputs | Low |
| SPJ-04 | Pinch zoom is disabled | Low |
| SPJ-05 | "Subjects" tab in the bottom menu opens the home screen | Low |
| SPJ-06 | Model test question count shows a number above the maximum | Low |
| SPJ-07 | Profile accepts an invalid phone number | Medium |
| SPJ-08 | Exam reminder accepts a past date | Low |
| SPJ-09 | Failed search shows an empty page without a message | Medium |
| SPJ-10 | Reloading any screen opens the home screen | Medium |
| SPJ-11 | Payment box shows a placeholder Nagad number | High |
| SPJ-12 | Profile accepts impossible education years | Medium |
| SPJ-13 | Wrong-answer review has no explanations | Low |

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

SPJ-05 to SPJ-13 were checked with a real test account, except SPJ-09, where the server error was simulated.

## SPJ-05: "Subjects" tab in the bottom menu opens the home screen

1. Log in on a phone-sized screen.
2. Tap the second tab, "Subjects".

**Expected:** the subject list opens and the tab is highlighted. **Actual:** the top of the home screen opens and the Home tab is highlighted.

## SPJ-06: Model test question count shows a number above the maximum

1. Open the model test screen and choose a category.
2. Type `99999` as the number of questions.

**Expected:** the field changes to the maximum. **Actual:** the label and slider use the maximum, but the field still shows `99999`.

## SPJ-07: Profile accepts an invalid phone number

1. Open Profile and edit the profile.
2. Enter `abc` as the phone number and save.

**Expected:** an error, as on the registration form. **Actual:** the page sends `abc` and the server saves it (status 200). `0123` is saved too.

## SPJ-08: Exam reminder accepts a past date

1. Open Profile, enter an exam name and the date 1 January 2020, and save.

**Expected:** an error. **Actual:** the server saves the past date (status 200).

## SPJ-09: Failed search shows an empty page without a message

1. Open search and type a word while the server answers with an error (simulated 500).

**Expected:** an error message. **Actual:** the results disappear and the page stays empty.

## SPJ-10: Reloading any screen opens the home screen

1. Log in and open Profile. The address ends with `#profile`.
2. Reload the page, or open `https://sopnojob.com/#profile` directly.

**Expected:** Profile opens. **Actual:** the home screen opens, while the address still ends with `#profile`.

## SPJ-11: Payment box shows a placeholder Nagad number

1. Open Profile and tap the premium button.

**Expected:** a real Nagad number. **Actual:** the box shows `01XXXXXXXXX`, so a user cannot pay with Nagad.

## SPJ-12: Profile accepts impossible education years

1. Edit the profile, enter `3050` as the SSC year and save.

**Expected:** an error, because the field allows 1990 to 2030. **Actual:** the year is saved. The server also saves `1` and `99999`; it only rejects negative years.

## SPJ-13: Wrong-answer review has no explanations

1. Finish a model test with wrong answers and open the wrong-answer review.

**Expected:** an explanation for each question, as the screen supports. **Actual:** none of the 97 reviewed questions had one. The three practice questions that were checked had none either.
