import re

import pytest
from playwright.sync_api import expect

from utils.bangla import digits

START = "model-tests/start/"
SUBMIT = "model-tests/77/submit/"
SHOWN = re.compile(r"\bshow\b")


@pytest.mark.smoke
def test_test_needs_a_category(model_test, app, backend):
    expect(model_test.categories).to_have_count(2)
    model_test.start_button.click()
    expect(app.toast.last).to_be_visible()
    assert backend.writes(START) == []


@pytest.mark.regression
def test_category_without_questions_is_not_offered(model_test):
    expect(model_test.categories).to_have_count(2)
    expect(model_test.categories.filter(has_text="Empty category")).to_have_count(0)


@pytest.mark.regression
@pytest.mark.parametrize(
    ("category", "count"), [("Large category", 30), ("Small category", 5)], ids=["default", "max"]
)
def test_default_number_of_questions(model_test, category, count):
    model_test.choose(category)
    expect(model_test.count_input).to_have_value(str(count))
    expect(model_test.count_label).to_contain_text(digits(count))


@pytest.mark.regression
def test_start_sends_the_chosen_settings(model_test, backend):
    model_test.choose("Large category")
    model_test.count_input.fill("12")
    model_test.all_questions_mode.check()
    model_test.start_button.click()
    expect(model_test.running).to_be_visible()
    assert backend.writes(START) == [{"subject_ids": [1], "count": 12, "mode": "random"}]


@pytest.mark.smoke
def test_complete_model_test(model_test, backend):
    model_test.start("Small category")
    expect(model_test.questions).to_have_count(3)
    model_test.answer(201, "A")
    model_test.answer(202, "B")
    expect(model_test.answered_marks).to_have_count(2)
    expect(model_test.info).to_contain_text(f"{digits(2)}/{digits(3)}")
    model_test.submit()

    expect(model_test.result_dialog).to_have_class(SHOWN)
    expect(model_test.score).to_have_text("33%")
    expect(model_test.total).to_have_text(digits(3))
    expect(model_test.correct).to_have_text(digits(1))
    expect(model_test.wrong).to_have_text(digits(2))
    expect(model_test.review).to_have_count(2)
    assert backend.writes(SUBMIT) == [{"answers": {"201": "A", "202": "B"}}]


@pytest.mark.regression
def test_cancelled_submit_keeps_the_test_open(model_test, backend):
    model_test.start("Small category")
    model_test.answer(201, "A")
    model_test.submit(confirm=False)
    expect(model_test.questions).to_have_count(3)
    expect(model_test.result_dialog).not_to_have_class(SHOWN)
    assert backend.writes(SUBMIT) == []


@pytest.mark.regression
def test_test_is_submitted_when_time_runs_out(page, request, backend):
    """Three questions give 108 seconds. The browser clock is moved instead of waiting."""
    page.clock.install()
    model_test = request.getfixturevalue("model_test")
    model_test.start("Small category")
    expect(model_test.timer).to_contain_text(f"{digits(1)}:")
    model_test.answer(201, "A")
    page.clock.run_for(110_000)
    expect(model_test.result_dialog).to_have_class(SHOWN)
    assert backend.writes(SUBMIT) == [{"answers": {"201": "A"}}]


@pytest.mark.regression
def test_start_error_is_shown(model_test, app, backend):
    backend.on("POST", START, {"error": "No questions left"}, status=400)
    model_test.start("Small category")
    expect(app.toast.last).to_have_text("No questions left")
    expect(model_test.settings).to_be_visible()


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-06: input keeps invalid count")
def test_question_count_is_limited_to_available_questions(model_test):
    model_test.choose("Small category")
    model_test.count_input.fill("999")
    expect(model_test.count_label).to_contain_text(digits(5))
    expect(model_test.count_input).to_have_value("5", timeout=2000)
