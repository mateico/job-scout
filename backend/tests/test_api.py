import tempfile
from pathlib import Path

from fastapi.testclient import TestClient
from sqlalchemy import select

from job_scout.api import app as app_module
from job_scout.sources.fake import FakeSource
from job_scout.storage.db import Base, get_session, make_engine
from job_scout.storage.models import JobRecord

# Deterministic regardless of the developer's local .env: real sources and the
# real DB file are never touched by this test suite.
app_module.sources = [FakeSource()]

_tmp_dir = tempfile.TemporaryDirectory()
_test_engine = make_engine(f"sqlite:///{Path(_tmp_dir.name) / 'test.db'}")
Base.metadata.create_all(_test_engine)


def _override_get_db_session():
    with get_session(_test_engine) as session:
        yield session


app_module.app.dependency_overrides[app_module.get_db_session] = _override_get_db_session

client = TestClient(app_module.app)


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


def test_search_allows_cors_from_configured_frontend_origin() -> None:
    response = client.get(
        "/search",
        params={"q": "android"},
        headers={"Origin": "http://localhost:3000"},
    )
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"


def test_search_persists_jobs_in_storage() -> None:
    response = client.get("/search", params={"q": "android"})
    jobs = response.json()["jobs"]

    with get_session(_test_engine) as session:
        stored_ids = {row.source_id for row in session.scalars(select(JobRecord)).all()}

    assert {job["id"] for job in jobs} <= stored_ids
