from pages.base_page import BasePage


class SearchPage(BasePage):
    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.input = page.locator("#search-input")
        self.results = page.locator("#search-results .profile-item")
        self.empty_state = page.locator("#search-empty")
