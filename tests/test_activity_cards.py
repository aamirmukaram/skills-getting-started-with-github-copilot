import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from app import activities, app


def test_activity_cards_render_participants_section():
    app_js_path = Path(__file__).resolve().parents[1] / "src/static/app.js"
    app_js = app_js_path.read_text(encoding="utf-8")

    assert "Participants:" in app_js
    assert "participants-list" in app_js
    assert "participant-remove-btn" in app_js


def test_backend_supports_unregistering_participant():
    activity_name = "Chess Club"
    email = activities[activity_name]["participants"][0]

    with TestClient(app) as client:
        response = client.delete(f"/activities/{activity_name}/participants/{email}")

    assert response.status_code == 200
    assert email not in activities[activity_name]["participants"]

    activities[activity_name]["participants"].append(email)


def test_signup_refreshes_activity_cards():
    app_js_path = Path(__file__).resolve().parents[1] / "src/static/app.js"
    app_js = app_js_path.read_text(encoding="utf-8")

    assert 'signupForm.reset();\n        await fetchActivities();' in app_js
