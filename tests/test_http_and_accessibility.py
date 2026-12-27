import pytest


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.parametrize("path", ["/", "/privacy/", "/delete-account/"])
def test_public_page_returns_200(api, path):
    assert api.get(path).status == 200


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.parametrize("path", ["/api/auth/profile/", "/api/subjects/"])
def test_private_api_rejects_anonymous_user(api, path):
    response = api.get(path)
    assert response.status == 401
    assert "detail" in response.json()


@pytest.mark.api
@pytest.mark.regression
def test_unknown_page_returns_404(api):
    assert api.get("/does-not-exist-qa/").status == 404


@pytest.mark.api
@pytest.mark.regression
def test_security_headers(api):
    headers = api.get("/").headers
    assert headers["x-content-type-options"] == "nosniff"
    assert headers["x-frame-options"] == "SAMEORIGIN"
    assert "max-age" in headers["strict-transport-security"]


@pytest.mark.accessibility
@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-03: labels not linked to inputs")
def test_login_fields_have_linked_labels(auth):
    for field in (auth.login_id, auth.login_password):
        assert field.evaluate("el => el.labels.length") > 0


@pytest.mark.accessibility
@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-04: pinch zoom is disabled")
def test_page_can_be_zoomed(auth):
    content = auth.page.locator("meta[name='viewport']").get_attribute("content")
    assert "maximum-scale=1" not in content


@pytest.mark.api
@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="SPJ-11: placeholder Nagad number")
def test_payment_numbers_are_real(api):
    settings = api.get("/api/settings/").json()
    placeholders = [key for key in ("bkash_number", "nagad_number") if "X" in settings[key].upper()]
    assert placeholders == []
