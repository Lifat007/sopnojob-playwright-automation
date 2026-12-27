from pages.base_page import BasePage


class ProfilePage(BasePage):
    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.name = page.locator("#profile-name")
        self.contact = page.locator("#profile-phone")
        self.answered = page.locator("#prof-total")
        self.accuracy = page.locator("#prof-acc")
        self.edit_button = page.locator(".profile-banner button")
        self.logout_button = page.locator(".logout-btn")

        self.edit_dialog = page.locator("#profile-edit-modal")
        self.name_input = page.locator("#pe-name")
        self.phone_input = page.locator("#pe-phone")
        self.ssc_year_input = page.locator("#pe-ssc-year")
        self.photo_input = page.locator("#avatar-file-input")
        self.save_button = page.locator("#pe-save-btn")
        self.edit_error = page.locator("#pe-error")

        self.exam_name = page.locator("#exam-deadline-type")
        self.exam_date = page.locator("#exam-deadline")
        self.exam_time = page.locator("#exam-deadline-time")
        self.exam_save = page.locator("#save-exam-deadline-btn")
        self.exam_summary = page.locator("#exam-deadline-subtitle")

    def set_exam(self, name: str, date: str, time: str = "") -> None:
        self.exam_name.fill(name)
        self.exam_date.fill(date)
        self.exam_time.fill(time)
        self.exam_save.click()
