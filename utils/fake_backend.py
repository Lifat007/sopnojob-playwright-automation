"""In-memory replacement for the site's API, used by the tests that need a logged-in user.

Every /api/ call is answered here, so these tests need no account and change no real data.
"""

import json
from collections.abc import Callable
from typing import Any
from urllib.parse import urlsplit

from playwright.sync_api import Page, Request, Route

Body = dict[str, Any] | list[Any]
Reply = Body | Callable[[dict[str, Any]], Body]


class FakeBackend:
    def __init__(self, page: Page) -> None:
        self._replies: dict[tuple[str, str], tuple[int, Reply]] = {}
        self._writes: list[tuple[str, str, dict[str, Any]]] = []
        page.route("**/api/**", self._handle)

    def on(self, method: str, path: str, reply: Reply, status: int = 200) -> None:
        """Set the reply for one endpoint. The path may include a query string."""
        self._replies[(method, path)] = (status, reply)

    def writes(self, path: str) -> list[dict[str, Any]]:
        """Bodies of the POST and PATCH requests the page sent to an endpoint."""
        return [body for _, sent_path, body in self._writes if sent_path == path]

    @staticmethod
    def _body(request: Request) -> dict[str, Any]:
        if "multipart/form-data" in request.headers.get("content-type", ""):
            return {"file_upload": True}
        return request.post_data_json or {}

    def _handle(self, route: Route) -> None:
        request = route.request
        url = urlsplit(request.url)
        path = url.path.removeprefix("/api/")
        body = {}
        if request.method != "GET":
            body = self._body(request)
            self._writes.append((request.method, path, body))

        with_query = (request.method, f"{path}?{url.query}")
        status, reply = self._replies.get(
            with_query,
            self._replies.get((request.method, path), (404, {"detail": f"No fake for {path}"})),
        )
        payload = reply(body) if callable(reply) else reply
        route.fulfill(status=status, content_type="application/json", body=json.dumps(payload))
