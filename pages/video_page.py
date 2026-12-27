from pages.base_page import BasePage


class VideoPage(BasePage):
    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.subjects = page.locator("#video-subjects-grid .subject-card")
        self.chapters = page.locator("#video-chapters-list .chapter-item")
        self.videos = page.locator("#video-list .chapter-item")
        self.player_title = page.locator("#video-player-title")
        self.search_input = page.locator("#video-search-input")
        self.suggestions = page.locator("#video-search-suggestions")
