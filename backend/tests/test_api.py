from fastapi.testclient import TestClient

from job_scout.api.app import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_search_returns_jobs_for_query() -> None:
    response = client.get("/search", params={"q": "android"})
    assert response.status_code == 200

    body = response.json()
    assert body["query"] == "android"
    assert body["count"] == len(body["jobs"]) > 0
    assert all(job["source"] == "fake" for job in body["jobs"])


def test_search_requires_query_param() -> None:
    response = client.get("/search")
    assert response.status_code == 422
