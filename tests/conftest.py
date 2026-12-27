import pytest

from pages.app_page import AppPage
from pages.auth_page import AuthPage
from pages.model_test_page import ModelTestPage
from pages.practice_page import PracticePage
from pages.profile_page import ProfilePage
from pages.search_page import SearchPage
from test_data import backend_data as data
from utils.config import BASE_URL
from utils.fake_backend import FakeBackend

MOBILE = {"width": 390, "height": 844}

# Runs before the site's own scripts. The session flag keeps a logged-out user logged out.
FAKE_LOGIN = """
if (!sessionStorage.getItem('qa_login')) {
  sessionStorage.setItem('qa_login', '1');
  localStorage.setItem('sj_token', 'fake-token');
}
"""


@pytest.fixture
def auth(page):
    auth_page = AuthPage(page, BASE_URL)
    auth_page.open()
    return auth_page


@pytest.fixture(scope="session")
def api(playwright):
    context = playwright.request.new_context(base_url=BASE_URL)
    yield context
    context.dispose()


@pytest.fixture
def backend(page):
    """Fake API with a normal free user. Tests change single replies before opening the app."""
    fake = FakeBackend(page)
    fake.on("GET", "auth/profile/", data.USER)
    fake.on("PATCH", "auth/profile/", lambda body: {**data.USER, **body})
    fake.on("POST", "auth/logout/", {})
    fake.on("GET", "auth/readiness/", {})
    fake.on("POST", "auth/record-answer/", {})
    fake.on("GET", "settings/", {"premium_lock_message": data.PREMIUM_MESSAGE})
    fake.on("GET", "subjects/", data.page_of([data.FREE_SUBJECT, data.PREMIUM_SUBJECT]))
    fake.on("GET", "subjects/1/chapters/", data.page_of([data.CHAPTER]))
    fake.on("GET", "chapters/11/", data.CHAPTER)
    questions = [data.practice_question(number) for number in range(1, 13)]
    url = "chapters/11/questions/"
    fake.on("GET", f"{url}?page=1&page_size=10", data.page_of(questions[:10], count=12))
    fake.on("GET", f"{url}?page=2&page_size=10", data.page_of(questions[10:], count=12))
    for question in questions:
        answer = {"correct_option": "A", "explanation": "Because A is right"}
        fake.on("GET", f"questions/{question['id']}/answer/", answer)
    fake.on("GET", "chapters/11/videos/", data.page_of([data.VIDEO]))
    fake.on("GET", "exam-categories/", data.page_of([data.EXAM_CATEGORY]))
    fake.on("GET", "exam-categories/5/batches/", data.page_of([data.EXAM_BATCH]))
    fake.on("GET", "exam-batches/6/subjects/", data.page_of([data.EXAM_SUBJECT]))
    exam_questions = data.page_of([data.practice_question(1), data.practice_question(2)])
    fake.on("GET", "exam-batch-subjects/7/questions/", exam_questions)
    fake.on("GET", "notifications/", data.page_of(data.NOTIFICATIONS))
    for item in data.NOTIFICATIONS:
        fake.on("POST", f"notifications/{item['id']}/read/", {})
    fake.on("GET", "job-circulars/", data.page_of([]))
    fake.on("GET", "model-tests/leaderboard/", {"results": data.LEADERBOARD})
    fake.on("GET", "model-tests/categories/", data.page_of(data.CATEGORIES))
    fake.on("POST", "model-tests/start/", data.MODEL_TEST)
    fake.on("POST", "model-tests/77/submit/", data.MODEL_TEST_RESULT)
    return fake


@pytest.fixture
def app(page, backend):
    """The app on a phone-sized screen, opened by a logged-in user."""
    page.set_viewport_size(MOBILE)
    page.add_init_script(FAKE_LOGIN)
    app_page = AppPage(page, BASE_URL)
    app_page.open()
    return app_page


@pytest.fixture
def practice(app):
    app.open_subject("Free subject")
    return PracticePage(app.page, BASE_URL)


@pytest.fixture
def model_test(app):
    app.tab("modeltest").click()
    return ModelTestPage(app.page, BASE_URL)


@pytest.fixture
def profile(app):
    app.tab("profile").click()
    return ProfilePage(app.page, BASE_URL)


@pytest.fixture
def search(app):
    app.search_button.click()
    return SearchPage(app.page, BASE_URL)
