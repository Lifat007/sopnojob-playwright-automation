import re

import pytest
from playwright.sync_api import expect

from utils.bangla import digits


@pytest.mark.smoke
def test_open_chapter_content(practice):
    practice.chapters.filter(has_text="Chapter one").click()
    expect(practice.chapter_title).to_have_text("Chapter one")
    expect(practice.summary).to_have_text("Chapter summary")
    practice.written_tab.click()
    expect(practice.written_empty).to_be_visible()


@pytest.mark.regression
def test_practice_needs_at_least_one_answer(practice, app, backend):
    practice.start("Chapter one")
    practice.submit_button.click()
    expect(app.toast.last).to_be_visible()
    expect(practice.submit_button).to_be_visible()
    assert backend.writes("auth/record-answer/") == []


@pytest.mark.smoke
def test_practice_is_graded_and_recorded(practice, backend):
    practice.start("Chapter one")
    practice.option(0, "A").click()
    practice.option(1, "B").click()
    expect(practice.answered_count).to_contain_text(digits(2))
    practice.submit_button.click()

    expect(practice.option(0, "A")).to_have_class(re.compile("correct"))
    expect(practice.option(1, "A")).to_have_class(re.compile("correct"))
    expect(practice.option(1, "B")).to_have_class(re.compile("wrong"))

    practice.result_button.click()
    expect(practice.score).to_have_text("50%")
    expect(practice.correct_count).to_have_text(digits(1))
    expect(practice.wrong_count).to_have_text(digits(1))
    expect(practice.review).to_have_count(2)
    assert backend.writes("auth/record-answer/") == [
        {
            "total": 2,
            "correct": 1,
            "attempts": [
                {"question_id": 101, "selected_key": "A", "is_correct": True},
                {"question_id": 102, "selected_key": "B", "is_correct": False},
            ],
        }
    ]


@pytest.mark.regression
def test_answer_can_be_changed_before_submit(practice):
    practice.start("Chapter one")
    practice.option(0, "B").click()
    practice.option(0, "C").click()
    expect(practice.option(0, "C")).to_have_class(re.compile("selected"))
    expect(practice.option(0, "B")).not_to_have_class(re.compile("selected"))


@pytest.mark.regression
def test_questions_are_split_into_pages_of_ten(practice):
    practice.start("Chapter one")
    expect(practice.questions).to_have_count(10)
    expect(practice.previous_button).to_be_hidden()
    practice.next_button.click()
    expect(practice.questions).to_have_count(2)
    expect(practice.questions.first).to_contain_text("Practice question 11")
    expect(practice.next_button).to_be_hidden()
    practice.previous_button.click()
    expect(practice.questions).to_have_count(10)


@pytest.mark.regression
def test_unfinished_practice_can_be_resumed(practice, app):
    practice.start("Chapter one")
    practice.option(0, "A").click()
    app.open()
    app.open_subject("Free subject")
    practice.start("Chapter one")
    expect(practice.resume_dialog).to_have_class(re.compile(r"\bshow\b"))
