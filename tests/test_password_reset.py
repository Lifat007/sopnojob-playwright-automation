import pytest
from playwright.sync_api import expect

from test_data.data import STRONG_PASSWORD, VALID_EMAIL
from utils.api_mock import ApiMock

FORGOT_API = "/api/auth/forgot-password/"
RESET_API = "/api/auth/reset-password/"


@pytest.mark.regression
def test_forgot_password_requires_identifier(auth):
    auth.request_otp("")
    expect(auth.forgot_error).to_have_text("ফোন নম্বর অথবা Email দিন")


@pytest.mark.regression
def test_return_to_login(auth):
    auth.open_forgot_password()
    expect(auth.forgot_box).to_be_visible()
    auth.back_to_login.click()
    expect(auth.login_id).to_be_visible()
    expect(auth.forgot_box).to_be_hidden()


@pytest.mark.smoke
def test_otp_request_opens_second_step(auth):
    mock = ApiMock(auth.page, FORGOT_API, 200, {"message": "sent"})
    auth.request_otp(VALID_EMAIL)
    expect(auth.otp).to_be_visible()
    assert mock.requests == [{"identifier": VALID_EMAIL}]


@pytest.mark.regression
def test_short_otp_is_rejected(auth):
    ApiMock(auth.page, FORGOT_API, 200, {"message": "sent"})
    reset = ApiMock(auth.page, RESET_API, 400, {})
    auth.request_otp(VALID_EMAIL)
    auth.otp.fill("12345")
    auth.new_password.fill(STRONG_PASSWORD)
    auth.reset_button.click()
    expect(auth.forgot_error).to_contain_text("৬ সংখ্যার OTP")
    assert reset.requests == []


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-01: Enter runs the login form")
def test_enter_key_requests_otp(auth):
    ApiMock(auth.page, FORGOT_API, 200, {"message": "sent"})
    auth.open_forgot_password()
    auth.forgot_id.fill(VALID_EMAIL)
    auth.forgot_id.press("Enter")
    expect(auth.otp).to_be_visible(timeout=3000)


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-02: reset policy is weaker")
def test_reset_uses_same_password_policy_as_registration(auth):
    ApiMock(auth.page, FORGOT_API, 200, {"message": "sent"})
    reset = ApiMock(auth.page, RESET_API, 400, {"error": "mock"})
    auth.request_otp(VALID_EMAIL)
    auth.otp.fill("123456")
    auth.new_password.fill("abcdef")
    auth.reset_button.click()
    expect(auth.forgot_error).to_be_visible()
    assert reset.requests == [], "a weak password was sent to the server"
