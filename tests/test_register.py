import pytest
from playwright.sync_api import expect

from test_data.data import STRONG_PASSWORD, VALID_EMAIL, VALID_PHONE
from utils.api_mock import ApiMock

REGISTER_API = "/api/auth/register/"


@pytest.mark.smoke
def test_switch_between_login_and_register(auth):
    auth.register_tab.click()
    expect(auth.register_box).to_be_visible()
    expect(auth.login_id).to_be_hidden()
    auth.login_tab.click()
    expect(auth.login_id).to_be_visible()
    expect(auth.register_box).to_be_hidden()


@pytest.mark.regression
@pytest.mark.parametrize(
    ("email", "phone", "password", "message"),
    [
        pytest.param("", "", STRONG_PASSWORD, "real email address", id="email-empty"),
        pytest.param("plain", "", STRONG_PASSWORD, "সঠিক Email", id="email-no-at"),
        pytest.param("a@b.c", "", STRONG_PASSWORD, "সঠিক Email", id="email-short-tld"),
        pytest.param(VALID_EMAIL, "01212345678", STRONG_PASSWORD, "ফোন নম্বর", id="phone-prefix"),
        pytest.param(VALID_EMAIL, "0171234567", STRONG_PASSWORD, "ফোন নম্বর", id="phone-10-digits"),
        pytest.param(
            VALID_EMAIL, "017123456789", STRONG_PASSWORD, "ফোন নম্বর", id="phone-12-digits"
        ),
        pytest.param(VALID_EMAIL, "", "Abcde1!", "৮ অক্ষর", id="password-7-chars"),
        pytest.param(VALID_EMAIL, "", "abcdef1!", "৮ অক্ষর", id="password-no-upper"),
        pytest.param(VALID_EMAIL, "", "ABCDEF1!", "৮ অক্ষর", id="password-no-lower"),
        pytest.param(VALID_EMAIL, "", "Abcdefg!", "৮ অক্ষর", id="password-no-digit"),
        pytest.param(VALID_EMAIL, "", "Abcdefg1", "৮ অক্ষর", id="password-no-special"),
    ],
)
def test_invalid_registration_is_rejected(auth, email, phone, password, message):
    mock = ApiMock(auth.page, REGISTER_API, 201, {})
    auth.register(email, phone, password)
    expect(auth.register_error).to_contain_text(message)
    assert mock.requests == [], "invalid data must not reach the server"


@pytest.mark.regression
@pytest.mark.parametrize("phone", [VALID_PHONE, ""], ids=["with-phone", "phone-optional"])
def test_valid_registration_asks_for_email_verification(auth, phone):
    mock = ApiMock(auth.page, REGISTER_API, 201, {})
    auth.register(VALID_EMAIL, phone, STRONG_PASSWORD)
    expect(auth.verify_box).to_be_visible()
    expect(auth.verify_email).to_have_text(VALID_EMAIL)
    expected = {"email": VALID_EMAIL, "password": STRONG_PASSWORD}
    if phone:
        expected["phone"] = phone
    assert mock.requests == [expected]
