"""Stops the suite from creating real data on the live site."""

import re

from playwright.sync_api import BrowserContext, Route

# Submitting any of these logs in, creates an account or sends a message.
WRITE_ENDPOINTS = re.compile(
    r"/api/auth/(login|register|forgot-password|reset-password|resend-verification)/"
)


def block_real_submissions(context: BrowserContext) -> None:
    """Abort real POSTs. A test that needs a response mocks it with page.route()."""

    def handler(route: Route) -> None:
        if route.request.method == "POST":
            route.abort("blockedbyclient")
        else:
            route.fallback()

    context.route(WRITE_ENDPOINTS, handler)
