import re

import pytest
from playwright.sync_api import expect

from test_data import backend_data as data
from utils.bangla import digits

SHOWN = re.compile(r"\bshow\b")
ACTIVE = re.compile(r"\bactive\b")


@pytest.mark.smoke
def test_home_shows_user_progress(app):
    expect(app.home_screen).to_be_visible()
    expect(app.user_name).to_have_text("QA Tester")
    expect(app.streak).to_contain_text(digits(3))
    expect(app.progress_percent).to_have_text(f"{digits(50)}%")
    expect(app.progress_total).to_contain_text(digits(120))


@pytest.mark.regression
def test_leaderboard_shows_only_top_three(app):
    expect(app.leaderboard).to_have_count(3)
    expect(app.leaderboard.first).to_contain_text("Player 1")


@pytest.mark.regression
@pytest.mark.parametrize("name", ["modeltest", "profile", "home"])
def test_bottom_menu_opens_screen(app, name):
    app.tab(name).click()
    expect(app.screen(name)).to_be_visible()
    expect(app.tab(name)).to_have_class(ACTIVE)


@pytest.mark.regression
def test_desktop_uses_sidebar(app):
    app.page.set_viewport_size({"width": 1366, "height": 768})
    app.open()
    expect(app.sidebar).to_be_visible()
    app.page.locator("#swnav-profile").click()
    expect(app.screen("profile")).to_be_visible()


@pytest.mark.regression
def test_browser_back_returns_to_previous_screen(app):
    app.tab("profile").click()
    expect(app.screen("profile")).to_be_visible()
    app.page.go_back()
    expect(app.home_screen).to_be_visible()


@pytest.mark.regression
def test_dark_theme_is_remembered(app):
    app.theme_button.click()
    expect(app.html).to_have_attribute("data-theme", "dark")
    app.open()
    expect(app.html).to_have_attribute("data-theme", "dark")


@pytest.mark.regression
def test_reading_a_notification_lowers_the_badge(app, backend):
    expect(app.notification_badge).to_have_text(digits(2))
    app.notification_button.click()
    expect(app.notifications).to_have_count(2)
    app.notifications.first.click()
    expect(app.notification_badge).to_have_text(digits(1))
    assert len(backend.writes("notifications/1/read/")) == 1


@pytest.mark.smoke
def test_premium_subject_is_locked_for_free_user(app):
    app.open_subject("Premium subject")
    expect(app.premium_dialog).to_have_class(SHOWN)
    expect(app.premium_message).to_have_text(data.PREMIUM_MESSAGE)
    expect(app.screen("chapters")).to_be_hidden()


@pytest.mark.regression
def test_premium_user_can_open_premium_subject(page, backend, request):
    backend.on("GET", "auth/profile/", {**data.USER, "is_premium": True})
    backend.on("GET", "subjects/2/chapters/", data.page_of([data.CHAPTER]))
    app = request.getfixturevalue("app")
    app.open_subject("Premium subject")
    expect(app.screen("chapters")).to_be_visible()


@pytest.mark.regression
def test_subject_error_is_shown(backend, request):
    backend.on("GET", "subjects/", {}, status=500)
    app = request.getfixturevalue("app")
    expect(app.subjects_error).to_be_visible()


@pytest.mark.smoke
def test_expired_session_returns_to_login(backend, request):
    backend.on("GET", "auth/profile/", {"detail": "expired"}, status=401)
    app = request.getfixturevalue("app")
    expect(app.auth_screen).to_be_visible()
    assert app.page.evaluate("localStorage.getItem('sj_token')") is None


@pytest.mark.smoke
def test_logout_ends_the_session(profile, app, backend):
    profile.logout_button.click()
    expect(app.auth_screen).to_be_visible()
    assert app.page.evaluate("localStorage.getItem('sj_token')") is None
    assert len(backend.writes("auth/logout/")) == 1
    app.open()
    expect(app.auth_screen).to_be_visible()


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-05: subjects tab opens home")
def test_subjects_tab_becomes_active(app):
    app.tab("subjects").click()
    expect(app.tab("subjects")).to_have_class(ACTIVE, timeout=2000)


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-10: reload opens home")
def test_reload_keeps_the_current_screen(app):
    app.tab("profile").click()
    expect(app.screen("profile")).to_be_visible()
    app.page.reload()
    expect(app.page.locator("#splash")).to_have_class("hide")
    expect(app.screen("profile")).to_be_visible(timeout=3000)
