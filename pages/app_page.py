from playwright.sync_api import expect

from pages.base_page import BasePage


class AppPage(BasePage):
    """Everything around the content of the logged-in app: header, menus, home and dialogs."""

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.auth_screen = page.locator("#page-auth")
        self.home_screen = page.locator("#page-home")
        self.html = page.locator("html")
        self.toast = page.locator("#toast .toast-item")

        self.header_title = page.locator("#header-title")
        self.theme_button = page.locator("#theme-toggle-btn")
        self.notification_button = page.locator("#notif-btn")
        self.notification_badge = page.locator("#notif-badge")
        self.notifications = page.locator("#notif-list .notif-row")
        self.search_button = page.locator("#header button[title='Search']")
        self.sidebar = page.locator("#sidebar-wide")

        self.user_name = page.locator("#home-userName")
        self.streak = page.locator("#home-streak")
        self.progress_percent = page.locator("#home-progress-pct")
        self.progress_total = page.locator("#home-progress-total")
        self.leaderboard = page.locator("#home-leaderboard-list .profile-item")
        self.subjects = page.locator("#subjects-grid .subject-card")
        self.subjects_error = page.locator("#subjects-grid .empty-state")

        self.premium_dialog = page.locator("#premium-lock-modal")
        self.premium_message = page.locator("#premium-lock-msg")

    def open(self, path=None):
        response = super().open(path)
        expect(self.page.locator("#splash")).to_have_class("hide")
        return response

    def tab(self, name: str):
        """A bottom menu tab: home, subjects, modeltest, modeltestsets, videosubjects, profile."""
        return self.page.locator(f"#nav-{name}")

    def screen(self, name: str):
        return self.page.locator(f"#page-{name}")

    def open_subject(self, name: str) -> None:
        self.subjects.filter(has_text=name).click()
