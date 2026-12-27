import pytest
from playwright.sync_api import expect

from utils.bangla import digits

PROFILE = "auth/profile/"


@pytest.mark.smoke
def test_profile_shows_account_data(profile):
    expect(profile.name).to_have_text("QA Tester")
    expect(profile.contact).to_contain_text("01712345678")
    expect(profile.answered).to_have_text(digits(120))
    expect(profile.accuracy).to_have_text("50%")


@pytest.mark.regression
def test_edit_profile_sends_new_name(profile, app, backend):
    profile.edit_button.click()
    expect(profile.name_input).to_have_value("QA Tester")
    profile.name_input.fill("  New Name  ")
    profile.save_button.click()
    expect(profile.edit_dialog).to_be_hidden()
    expect(app.toast.last).to_be_visible()
    [sent] = backend.writes(PROFILE)
    assert sent["full_name"] == "New Name"
    assert sent["phone"] == "01712345678"


@pytest.mark.regression
def test_rejected_profile_keeps_the_dialog_open(profile, backend):
    backend.on("PATCH", PROFILE, {"detail": "Phone is taken"}, status=400)
    profile.edit_button.click()
    profile.save_button.click()
    expect(profile.edit_error).to_contain_text("Phone is taken")
    expect(profile.edit_dialog).to_be_visible()


@pytest.mark.regression
def test_exam_reminder_is_saved(profile, backend):
    profile.page.context.grant_permissions(["notifications"])
    profile.set_exam("BCS", "2099-01-15", "10:30")
    expect(profile.exam_summary).to_contain_text("BCS")
    assert backend.writes(PROFILE) == [
        {
            "exam_deadline_type": "BCS",
            "exam_deadline_date": "2099-01-15",
            "exam_deadline_time": "10:30:00",
        }
    ]


@pytest.mark.regression
@pytest.mark.parametrize(("name", "date"), [("BCS", ""), ("", "2099-01-15")])
def test_exam_reminder_needs_name_and_date(profile, app, backend, name, date):
    profile.set_exam(name, date)
    expect(app.toast.last).to_be_visible()
    assert backend.writes(PROFILE) == []


@pytest.mark.regression
def test_photo_is_uploaded(profile, app, backend):
    photo = {"name": "photo.png", "mimeType": "image/png", "buffer": b"small file"}
    profile.photo_input.set_input_files(photo)
    expect(app.toast.last).to_contain_text("✅")
    assert backend.writes(PROFILE) == [{"file_upload": True}]


@pytest.mark.regression
def test_photo_over_5_mb_is_not_sent(profile, app, backend):
    size = 5 * 1024 * 1024 + 1
    photo = {"name": "big.png", "mimeType": "image/png", "buffer": b"0" * size}
    profile.photo_input.set_input_files(photo)
    expect(app.toast.last).to_be_visible()
    assert backend.writes(PROFILE) == []


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-07: phone is not checked")
def test_profile_rejects_invalid_phone(profile, app, backend):
    profile.edit_button.click()
    profile.phone_input.fill("abc")
    profile.save_button.click()
    expect(profile.edit_error.or_(app.toast).first).to_be_visible()
    assert backend.writes(PROFILE) == [], "an invalid phone number was sent to the server"


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-08: past date is accepted")
def test_exam_reminder_rejects_past_date(profile, app, backend):
    profile.page.context.grant_permissions(["notifications"])
    profile.set_exam("BCS", "2020-01-01")
    expect(app.toast.last).to_be_visible()
    assert backend.writes(PROFILE) == [], "a past date was sent to the server"


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-12: year is not checked")
def test_profile_rejects_impossible_year(profile, app, backend):
    profile.edit_button.click()
    profile.ssc_year_input.fill("3050")
    profile.save_button.click()
    expect(profile.edit_error.or_(app.toast).first).to_be_visible()
    assert backend.writes(PROFILE) == [], "the field allows 1990 to 2030, but 3050 was sent"
