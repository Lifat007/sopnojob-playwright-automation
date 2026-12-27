import pytest
from playwright.sync_api import expect

from test_data import backend_data as data


@pytest.mark.smoke
def test_search_groups_results(search, backend):
    backend.on("GET", "search/", data.SEARCH_RESULT)
    search.input.fill("chapter")
    expect(search.results).to_have_count(2)
    expect(search.empty_state).to_be_hidden()


@pytest.mark.regression
def test_search_result_opens_chapter(search, app, backend):
    backend.on("GET", "search/", data.SEARCH_RESULT)
    search.input.fill("chapter")
    search.results.filter(has_text="Chapter one").click()
    expect(app.screen("content")).to_be_visible()
    expect(app.page.locator("#content-title")).to_have_text("Chapter one")


@pytest.mark.regression
def test_search_without_results_shows_message(search, backend):
    backend.on("GET", "search/", data.EMPTY_SEARCH)
    before = search.empty_state.inner_text()
    search.input.fill("none")
    expect(search.empty_state).not_to_have_text(before, use_inner_text=True)
    expect(search.results).to_have_count(0)


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-09: failed search is silent")
def test_failed_search_shows_a_message(search, app, backend):
    backend.on("GET", "search/", data.SEARCH_RESULT)
    search.input.fill("chapter")
    expect(search.results).to_have_count(2)
    backend.on("GET", "search/", {}, status=500)
    search.input.fill("chapters")
    expect(search.results).to_have_count(0)
    expect(search.empty_state.or_(app.toast).first).to_be_visible(timeout=2000)
