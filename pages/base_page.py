from playwright.sync_api import Locator, Page, Response


class BasePage:
    """Behaviour shared by every page object."""

    path = "/"

    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url

    def open(self, path: str | None = None) -> Response | None:
        target = self.path if path is None else path
        return self.page.goto(f"{self.base_url}{target}", wait_until="domcontentloaded")

    @staticmethod
    def is_valid(field: Locator) -> bool:
        """Result of the browser's built-in HTML5 validation for one field."""
        return field.evaluate("el => el.checkValidity()")
