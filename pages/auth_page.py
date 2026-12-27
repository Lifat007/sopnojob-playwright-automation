from playwright.sync_api import expect

from pages.base_page import BasePage


class AuthPage(BasePage):
    """Login, registration and password reset share one single-page screen."""

    path = "/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.splash = page.locator("#splash")
        self.auth_screen = page.locator("#page-auth")
        self.home_screen = page.locator("#page-home")
        self.logo = page.locator(".auth-brand img")

        self.login_tab = page.locator(".auth-tab", has_text="লগইন")
        self.register_tab = page.locator(".auth-tab", has_text="নিবন্ধন")

        self.login_id = page.locator("#login-id")
        self.login_password = page.locator("#login-pw")
        self.login_button = page.locator("#login-btn")
        self.login_error = page.locator("#login-err")
        self.password_toggle = page.locator("#auth-login .password-toggle")
        self.forgot_link = page.locator("#auth-login a", has_text="ভুলে গেছেন")

        self.register_box = page.locator("#auth-register")
        self.register_email = page.locator("#reg-email")
        self.register_phone = page.locator("#reg-phone")
        self.register_password = page.locator("#reg-pw")
        self.register_button = page.locator("#reg-btn")
        self.register_error = page.locator("#register-err")
        self.verify_box = page.locator("#auth-verify-sent")
        self.verify_email = page.locator("#verify-sent-email")

        self.forgot_box = page.locator("#auth-forgot")
        self.forgot_id = page.locator("#forgot-id")
        self.forgot_send = page.locator("#forgot-send-btn")
        self.forgot_error = page.locator("#forgot-err")
        self.back_to_login = self.forgot_box.locator("a", has_text="লগইনে ফিরে যান")
        self.otp = page.locator("#forgot-otp")
        self.new_password = page.locator("#forgot-new-pw")
        self.reset_button = page.locator("#forgot-reset-btn")

    def open(self, path=None):
        response = super().open(path)
        # The splash overlay intercepts clicks until the app has started.
        expect(self.splash).to_have_class("hide")
        return response

    def login(self, identifier: str, password: str) -> None:
        self.login_id.fill(identifier)
        self.login_password.fill(password)
        self.login_button.click()

    def register(self, email: str, phone: str, password: str) -> None:
        self.register_tab.click()
        self.register_email.fill(email)
        self.register_phone.fill(phone)
        self.register_password.fill(password)
        self.register_button.click()

    def open_forgot_password(self) -> None:
        self.forgot_link.click()

    def request_otp(self, identifier: str) -> None:
        self.open_forgot_password()
        self.forgot_id.fill(identifier)
        self.forgot_send.click()
