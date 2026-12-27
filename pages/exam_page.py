from pages.base_page import BasePage


class ExamPage(BasePage):
    """Job Solution: exam category, batch and subject."""

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.categories = page.locator("#examcategories-list .subject-card")
        self.batches = page.locator("#exambatches-list .chapter-item")
        self.empty_batches = page.locator("#exambatches-empty")
        self.subjects = page.locator("#exambatchsubjects-list .chapter-item")
