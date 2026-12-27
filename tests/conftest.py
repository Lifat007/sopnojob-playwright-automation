import pytest

from pages.auth_page import AuthPage
from utils.config import BASE_URL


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
