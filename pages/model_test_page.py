from pages.base_page import BasePage


class ModelTestPage(BasePage):
    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.categories = page.locator("#mt-categories .chapter-item")
        self.count_input = page.locator("#mt-count-input")
        self.count_label = page.locator("#mt-count-label")
        self.all_questions_mode = page.locator("#mt-seq-restart")
        self.start_button = page.locator("#mt-start-btn")

        self.settings = page.locator("#mt-config")
        self.running = page.locator("#mt-running")
        self.timer = page.locator("#mt-timer")
        self.info = page.locator("#mt-test-info")
        self.questions = page.locator("#mt-question-list .profile-card")
        self.answered_marks = page.locator("#mt-jump-grid .answered")
        self.submit_button = page.locator("#mt-submit-btn")

        self.result_dialog = page.locator("#mt-result-modal")
        self.score = page.locator("#mt-result-pct")
        self.total = page.locator("#mt-res-total")
        self.correct = page.locator("#mt-res-correct")
        self.wrong = page.locator("#mt-res-wrong")
        self.review = page.locator("#mt-review-list .review-item")

    def choose(self, category: str) -> None:
        self.categories.filter(has_text=category).click()

    def start(self, category: str) -> None:
        self.choose(category)
        self.start_button.click()

    def answer(self, question_id: int, key: str) -> None:
        self.page.locator(f"#mtopts-{question_id} [data-key='{key}']").click()

    def submit(self, confirm: bool = True) -> None:
        self.page.once("dialog", lambda d: d.accept() if confirm else d.dismiss())
        self.submit_button.click()
