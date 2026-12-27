from datetime import datetime
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from utils.config import DEFAULT_TIMEOUT_MS
from utils.safety import block_real_submissions

expect.set_options(timeout=DEFAULT_TIMEOUT_MS)


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1366, "height": 768}, "locale": "en-US"}


@pytest.fixture(autouse=True)
def _safe_page(request):
    """Apply timeouts and the write guard to every test that uses a browser page."""
    if "page" in request.fixturenames:
        page: Page = request.getfixturevalue("page")
        page.set_default_timeout(DEFAULT_TIMEOUT_MS)
        block_real_submissions(page.context)


def pytest_configure(config):
    """Write an HTML report by default."""
    if not config.getoption("htmlpath", None):
        Path("reports").mkdir(exist_ok=True)
        config.option.htmlpath = f"reports/report_{datetime.now():%Y%m%d_%H%M%S}.html"
        config.option.self_contained_html = True
