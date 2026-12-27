"""Replies for the fake backend. The fields match the real API; all values are invented."""

USER = {
    "id": 1,
    "username": "qa",
    "full_name": "QA Tester",
    "phone": "01712345678",
    "email": "qa.automation@example.com",
    "photo_url": "",
    "avatar_url": "",
    "is_premium": False,
    "streak_count": 3,
    "total_questions": 120,
    "correct_answers": 60,
    "accuracy": 50.0,
    "ssc_institution": "",
    "ssc_year": None,
    "hsc_institution": "",
    "hsc_year": None,
    "bsc_institution": "",
    "bsc_subject": "",
    "bsc_year": None,
    "exam_deadline_type": "",
    "exam_deadline_date": None,
    "exam_deadline_time": None,
}

PREMIUM_MESSAGE = "Premium only (test message)"

FREE_SUBJECT = {
    "id": 1,
    "name": "Free subject",
    "emoji": "📘",
    "color_hex": "#62dd00",
    "is_free": True,
    "total_chapters": 1,
    "total_mcq": 12,
    "total_videos": 1,
}
PREMIUM_SUBJECT = {**FREE_SUBJECT, "id": 2, "name": "Premium subject", "is_free": False}

CHAPTER = {
    "id": 11,
    "subject": 1,
    "title": "Chapter one",
    "is_free": True,
    "mcq_count": 12,
    "total_videos": 1,
    "content": "<p>Chapter summary</p>",
    "written_content": "",
    "content_image_url": None,
}


def page_of(items: list, count: int | None = None) -> dict:
    return {"count": count or len(items), "next": None, "previous": None, "results": items}


def practice_question(number: int) -> dict:
    return {
        "id": 100 + number,
        "question_text": f"Practice question {number}",
        "option_a": "Right",
        "option_b": "Wrong one",
        "option_c": "Wrong two",
        "option_d": "Wrong three",
        "is_free": True,
    }


NOTIFICATIONS = [
    {"id": 1, "title": "First", "message": "One", "created_at": "2026-01-01T10:00:00Z"},
    {"id": 2, "title": "Second", "message": "Two", "created_at": "2026-01-02T10:00:00Z"},
]

LEADERBOARD = [
    {"rank": n, "name": f"Player {n}", "total_questions": 10, "correct_answers": 9, "accuracy": 90}
    for n in range(1, 6)
]

CATEGORIES = [
    {"id": 1, "name": "Large category", "emoji": "📘", "total_mcq": 40},
    {"id": 2, "name": "Small category", "emoji": "📗", "total_mcq": 5},
    {"id": 3, "name": "Empty category", "emoji": "📕", "total_mcq": 0},
]

MODEL_TEST = {
    "id": 77,
    "subject_name": "Small category",
    "questions": [
        {
            "id": number,
            "question_text": f"Model question {number}",
            "options": [{"key": key, "text": f"Option {key}"} for key in "ABCD"],
        }
        for number in (201, 202, 203)
    ],
}

MODEL_TEST_RESULT = {
    "score_percent": 33.3,
    "total_questions": 3,
    "correct_answers": 1,
    "wrong_answers": 2,
    "review": [
        {
            "question_text": "Model question 201",
            "is_correct": True,
            "correct_key": "A",
            "correct_text": "Option A",
        },
        {
            "question_text": "Model question 202",
            "is_correct": False,
            "selected_key": "B",
            "selected_text": "Option B",
            "correct_key": "C",
            "correct_text": "Option C",
        },
    ],
}

SEARCH_RESULT = {
    "query": "chapter",
    "subjects": [{"id": 1, "name": "Free subject", "emoji": "📘"}],
    "chapters": [
        {"id": 11, "title": "Chapter one", "subject_id": 1, "subject_name": "Free subject"}
    ],
    "questions": [],
    "videos": [],
}
EMPTY_SEARCH = {"query": "none", "subjects": [], "chapters": [], "questions": [], "videos": []}

VIDEO = {"id": 31, "title": "Video one", "youtube_id": "abcdefghijk", "thumbnail_url": ""}

EXAM_CATEGORY = {"id": 5, "name": "Exam category", "emoji": "📘", "total_batches": 1}
EXAM_BATCH = {"id": 6, "name": "Batch one", "total_subjects": 1, "total_mcq": 2}
EXAM_SUBJECT = {"id": 7, "name": "Exam subject", "mcq_count": 2}
