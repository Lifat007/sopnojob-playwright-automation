import re

import pytest
from playwright.sync_api import expect

from test_data.data import STRONG_PASSWORD, VALID_EMAIL
from utils.api_mock import ApiMock

LOGIN_API = "/api/auth/login/"
# The letter ya-with-dot has two Unicode forms, so match only the text before it.
EMPTY_MESSAGE = "ফোন/Email ও"


@pytest.mark.smoke
def test_login_screen_loads(auth):
    expect(auth.page).to_have_title(re.compile("ShopnoJob"))
    expect(auth.auth_screen).to_be_visible()
    expect(auth.login_button).to_be_enabled()
    assert auth.logo.evaluate("img => img.complete && img.naturalWidth > 0")


@pytest.mark.smoke
@pytest.mark.parametrize(
    ("identifier", "password"),
    [("", ""), (VALID_EMAIL, ""), ("", STRONG_PASSWORD), ("   ", STRONG_PASSWORD)],
    ids=["both-empty", "no-password", "no-identifier", "spaces-only"],
)
def test_login_requires_both_fields(auth, identifier, password):
    mock = ApiMock(auth.page, LOGIN_API, 400, {})
    auth.login(identifier, password)
    expect(auth.login_error).to_contain_text(EMPTY_MESSAGE)
    assert mock.requests == [], "an incomplete form must not reach the server"


@pytest.mark.regression
def test_rejected_login_shows_server_message(auth):
    mock = ApiMock(auth.page, LOGIN_API, 400, {"detail": "Invalid credentials"})
    auth.login(f"  {VALID_EMAIL}  ", STRONG_PASSWORD)
    expect(auth.login_error).to_have_text("Invalid credentials")
    expect(auth.login_button).to_be_enabled()
    assert mock.requests[0]["identifier"] == VALID_EMAIL, "identifier should be trimmed"
    assert mock.requests[0]["platform"] == "web"


@pytest.mark.regression
def test_unverified_email_offers_new_link(auth):
    ApiMock(
        auth.page,
        LOGIN_API,
        400,
        {"error_code": ["email_not_verified"], "error": ["Email not verified."]},
    )
    auth.login(VALID_EMAIL, STRONG_PASSWORD)
    expect(auth.login_error).to_contain_text("Email not verified.")
    expect(auth.login_error.get_by_role("link", name="লিংক আবার পাঠান")).to_be_visible()


@pytest.mark.regression
def test_offline_login_shows_connection_error(auth):
    auth.page.route(f"**{LOGIN_API}", lambda route: route.abort())
    auth.login(VALID_EMAIL, STRONG_PASSWORD)
    expect(auth.login_error).to_have_text("সার্ভারে সংযোগ করা যাচ্ছে না।")


@pytest.mark.regression
def test_enter_key_submits_login(auth):
    auth.login_id.press("Enter")
    expect(auth.login_error).to_contain_text(EMPTY_MESSAGE)


@pytest.mark.regression
def test_password_visibility_toggle(auth):
    auth.login_password.fill(STRONG_PASSWORD)
    auth.password_toggle.click()
    expect(auth.login_password).to_have_attribute("type", "text")
    auth.password_toggle.click()
    expect(auth.login_password).to_have_attribute("type", "password")


@pytest.mark.regression
def test_browser_back_keeps_logged_out_user_on_login(auth):
    auth.page.evaluate("history.pushState(null, '', '#qa')")
    auth.page.go_back()
    # The app briefly opens home, gets a 401 from the API and returns to login.
    auth.page.wait_for_timeout(1000)
    expect(auth.home_screen).to_be_hidden()
    expect(auth.auth_screen).to_be_visible()
