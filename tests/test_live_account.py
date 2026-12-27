"""Read-only checks with a real test account. Skipped unless its login is in the environment.

Run with: pytest -m live --tracing=off --screenshot=off
Traces and screenshots stay off because they can contain the login.
"""

import os

import pytest
from playwright.sync_api import Page, expect

from pages.app_page import AppPage
from pages.auth_page import AuthPage
from utils.config import BASE_URL

USER = os.getenv("SOPNOJOB_USER", "")
PASSWORD = os.getenv("SOPNOJOB_PASSWORD", "")

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not (USER and PASSWORD), reason="no test account configured"),
]


@pytest.fixture
def live_app(page: Page):
    # Login and logout are the only real writes allowed past the guard.
    for name in ("login", "logout"):
        page.route(f"**/api/auth/{name}/", lambda route: route.continue_())
    # One fixed device id, so runs do not fill the account's device list.
    page.add_init_script("localStorage.setItem('sj_device_id', 'qa-automation')")
    auth = AuthPage(page, BASE_URL)
    auth.open()
    auth.login(USER, PASSWORD)
    app = AppPage(page, BASE_URL)
    expect(app.home_screen).to_be_visible()
    return app


def test_real_user_sees_subjects(live_app):
    expect(live_app.subjects.first).to_be_visible()


def test_real_user_can_log_out(live_app):
    live_app.page.set_viewport_size({"width": 390, "height": 844})
    live_app.tab("profile").click()
    live_app.page.locator(".logout-btn").click()
    expect(live_app.auth_screen).to_be_visible()
