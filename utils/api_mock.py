"""Mock one JSON endpoint and record the requests the page sends to it."""

import json
from typing import Any

from playwright.sync_api import Page, Route


class ApiMock:
    def __init__(self, page: Page, path: str, status: int, body: dict[str, Any]) -> None:
        self.requests: list[dict[str, Any]] = []
        self._status = status
        self._body = json.dumps(body)
        page.route(f"**{path}", self._handle)

    def _handle(self, route: Route) -> None:
        self.requests.append(route.request.post_data_json or {})
        route.fulfill(status=self._status, content_type="application/json", body=self._body)
