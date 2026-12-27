import re

import pytest
from playwright.sync_api import expect

from pages.exam_page import ExamPage
from pages.practice_page import PracticePage
from pages.video_page import VideoPage
from test_data import backend_data as data
from utils.config import BASE_URL


@pytest.fixture
def video(app):
    # YouTube is not under test, so its player is not loaded.
    app.page.route(re.compile(r"youtube\.com|ytimg\.com"), lambda route: route.abort())
    app.tab("videosubjects").click()
    return VideoPage(app.page, BASE_URL)


@pytest.fixture
def exams(app):
    app.home_screen.locator("#home-sec-examcategories button").click()
    return ExamPage(app.page, BASE_URL)


@pytest.mark.smoke
def test_open_video_from_subject(video, app):
    video.subjects.filter(has_text="Free subject").click()
    video.chapters.filter(has_text="Chapter one").click()
    video.videos.filter(has_text="Video one").click()
    expect(app.screen("videoplayer")).to_be_visible()
    expect(video.player_title).to_have_text("Video one")


@pytest.mark.regression
def test_video_search_shows_only_videos(video, backend):
    found = {**data.VIDEO, "subject_name": "Free subject", "chapter_title": "Chapter one"}
    backend.on("GET", "search/", {**data.SEARCH_RESULT, "videos": [found]})
    video.search_input.fill("one")
    expect(video.suggestions.locator(".profile-item")).to_have_count(1)
    expect(video.suggestions).to_contain_text("Video one")


@pytest.mark.regression
def test_video_search_without_results_shows_message(video, backend):
    backend.on("GET", "search/", data.EMPTY_SEARCH)
    video.search_input.fill("none")
    expect(video.suggestions).to_be_visible()
    expect(video.suggestions.locator(".profile-item")).to_have_count(0)


@pytest.mark.smoke
def test_open_exam_questions(exams, app):
    exams.categories.filter(has_text="Exam category").click()
    exams.batches.filter(has_text="Batch one").click()
    exams.subjects.filter(has_text="Exam subject").click()
    expect(app.screen("quiz")).to_be_visible()
    expect(PracticePage(app.page, BASE_URL).questions).to_have_count(2)


@pytest.mark.regression
def test_exam_category_without_batches_shows_message(exams, backend):
    backend.on("GET", "exam-categories/5/batches/", data.page_of([]))
    exams.categories.first.click()
    expect(exams.empty_batches).to_be_visible()
