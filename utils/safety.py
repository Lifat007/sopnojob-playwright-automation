"""Stops the suite from changing real data on the live site."""

import re

from playwright.sync_api import BrowserContext, Route

API_CALLS = re.compile(r"/api/")


def block_real_writes(context: BrowserContext) -> None:
    """Abort every API call that is not a read. Tests replace such calls with page.route()."""

    def handler(route: Route) -> None:
        if route.request.method in ("GET", "HEAD", "OPTIONS"):
            route.fallback()
        else:
            route.abort("blockedbyclient")

    context.route(API_CALLS, handler)
