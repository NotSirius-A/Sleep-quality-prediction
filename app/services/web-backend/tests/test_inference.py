from pathlib import Path

import pytest

from flask_app import create_app
from flask_app.api import inference
from flask_app.config import TestConfig

MODEL_PATH = str(Path(__file__).resolve().parents[1] / "ML_models" / "sleep_fatigue_pipeline.skops")

VALID = {
    "bedtime_phone_minutes": 20,
    "blue_light_filter_active": 1,
    "caffeine_post_5pm_mg": 30,
    "physical_activity_min": 20,
    "primary_bedtime_app": "YouTube",
    "chronotype": "Intermediate",
}


@pytest.fixture
def client():
    inference._pipeline = None
    app = create_app(TestConfig)
    app.config["MODEL_PATH"] = MODEL_PATH
    with app.test_client() as c:
        yield c


def test_predict_ok(client):
    resp = client.post("/api/predict", json=VALID)
    assert resp.status_code == 200
    score = resp.get_json()["next_day_fatigue_score"]
    assert 1.0 <= score <= 10.0


def test_predict_deterministic(client):
    first = client.post("/api/predict", json=VALID).get_json()
    second = client.post("/api/predict", json=VALID).get_json()
    assert first == second


def test_predict_not_json(client):
    resp = client.post("/api/predict", data="nope", content_type="text/plain")
    assert resp.status_code == 400
    assert "JSON" in resp.get_json()["error"]


def test_predict_missing_fields(client):
    payload = dict(VALID)
    del payload["chronotype"]
    resp = client.post("/api/predict", json=payload)
    assert resp.status_code == 400
    assert "chronotype" in resp.get_json()["error"]


def test_predict_wrong_type(client):
    resp = client.post("/api/predict", json={**VALID, "bedtime_phone_minutes": "20"})
    assert resp.status_code == 400
    assert "bedtime_phone_minutes" in resp.get_json()["error"]


def test_predict_bool_rejected(client):
    resp = client.post("/api/predict", json={**VALID, "blue_light_filter_active": True})
    assert resp.status_code == 400


def test_predict_out_of_range(client):
    resp = client.post("/api/predict", json={**VALID, "blue_light_filter_active": 5})
    assert resp.status_code == 400
    assert "between" in resp.get_json()["error"]


def test_predict_invalid_category(client):
    resp = client.post("/api/predict", json={**VALID, "chronotype": "Owl"})
    assert resp.status_code == 400
    assert "one of" in resp.get_json()["error"]


def test_predict_model_failure(client, monkeypatch):
    class Boom:
        def predict(self, data):
            raise RuntimeError("boom")

    monkeypatch.setattr(inference, "_pipeline", Boom())
    resp = client.post("/api/predict", json=VALID)
    assert resp.status_code == 500
    assert resp.get_json()["error"] == "Prediction failed"
