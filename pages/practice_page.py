from pages.base_page import BasePage


class PracticePage(BasePage):
    """Chapter list, chapter content and MCQ practice."""

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.chapters = page.locator("#chapter-list .chapter-item")
        self.chapter_title = page.locator("#content-title")
        self.summary = page.locator("#content-text")
        self.written_tab = page.locator("#content-tab-btn-written")
        self.written_empty = page.locator("#written-empty")
        self.start_button = page.locator("#start-quiz-btn")

        self.questions = page.locator("#quiz-question-list .profile-card")
        self.answered_count = page.locator("#quiz-count")
        self.next_button = page.locator("#quiz-next-btn")
        self.previous_button = page.locator("#quiz-prev-btn")
        self.submit_button = page.locator("#quiz-submit-btn")
        self.result_button = page.locator("#quiz-view-result-btn")
        self.resume_dialog = page.locator("#mcq-resume-modal")

        self.score = page.locator("#result-pct")
        self.correct_count = page.locator("#res-correct")
        self.wrong_count = page.locator("#res-wrong")
        self.review = page.locator("#review-list .review-item")

    def start(self, chapter: str) -> None:
        self.chapters.filter(has_text=chapter).click()
        self.start_button.click()

    def option(self, question: int, letter: str):
        """Option of the nth question on the current page, counted from 0."""
        return self.page.locator(f"#quizopt-{question}-{letter}")
