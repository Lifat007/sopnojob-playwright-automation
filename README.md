# ShopnoJob Test Automation

[![UI tests](https://github.com/Lifat007/sopnojob-playwright-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/Lifat007/sopnojob-playwright-automation/actions/workflows/tests.yml)

UI and HTTP tests for [sopnojob.com](https://sopnojob.com/), written in **Python** with **Playwright** and **pytest**.

40 test cases, 4 of which document an open defect. See the [test plan](docs/TEST_PLAN.md) and the [bug report](docs/BUG_REPORT.md).

## What is tested

- Login: required fields, rejected login, unverified email, offline
- Registration rules for email, phone and password
- Two-step password reset
- Anonymous access to the private API, and security headers
- Accessibility: form labels and zoom

## Design

- **Page Object Model:** locators and actions live in `pages/`, assertions live in `tests/`.
- **Safe on production:** `utils/safety.py` blocks real submissions, so no test creates an account or an OTP message.
- **API mocking:** form tests mock the server response, then check both the message shown and the request the page sent.
- **Data-driven:** boundary values and invalid inputs use `pytest.mark.parametrize`.
- **Defects as strict `xfail`:** a known defect does not break the build, but the test fails as soon as the defect is fixed, as a reminder to update it.
- **Evidence on failure:** screenshot, Playwright trace and a self-contained HTML report.

```
pages/         page objects
tests/         tests
utils/         configuration, write guard and API mock
test_data/     test data
docs/          test plan and bug report
conftest.py    shared fixtures and report setup
```

## Setup

Requires Python 3.10 or newer.

```bash
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

## Run

```bash
pytest                          # everything
pytest -m smoke                 # critical checks only
pytest -m known_defect          # open defects only
pytest --headed --slowmo 500    # watch the browser
pytest --browser firefox        # after: playwright install firefox
```

The HTML report is saved in `reports/`. Open a failure trace with `playwright show-trace test-results/<test>/trace.zip`.

To test another environment, set `BASE_URL`.

## Continuous integration

GitHub Actions runs lint and all tests on every push, on pull requests and once a day. The report is attached to each run.
