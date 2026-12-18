from pydantic import HttpUrl
from sqlalchemy import select

from job_scout.models import Job
from job_scout.storage.db import Base, get_session, make_engine
from job_scout.storage.models import JobRecord
from job_scout.storage.repository import upsert_jobs


def _job(job_id: str, title: str = "Android Engineer") -> Job:
    return Job(
        id=job_id,
        title=title,
        company="Acme",
        location="Remote",
        url=HttpUrl(f"https://example.com/jobs/{job_id}"),
        description="A job.",
        source="greenhouse",
    )


def test_upsert_inserts_new_jobs():
    engine = make_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    with get_session(engine) as session:
        result = upsert_jobs(session, [_job("1"), _job("2")])

    assert result.inserted == 2
    assert result.updated == 0

    with get_session(engine) as session:
        rows = session.scalars(select(JobRecord)).all()
    assert len(rows) == 2


def test_upsert_dedupes_on_source_and_source_id():
    engine = make_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    with get_session(engine) as session:
        upsert_jobs(session, [_job("1")])

    with get_session(engine) as session:
        result = upsert_jobs(session, [_job("1", title="Senior Android Engineer")])

    assert result.inserted == 0
    assert result.updated == 1

    with get_session(engine) as session:
        rows = session.scalars(select(JobRecord)).all()
        assert len(rows) == 1
        assert rows[0].title == "Senior Android Engineer"
        assert rows[0].last_seen_at >= rows[0].first_seen_at


def test_upsert_preserves_first_seen_at_across_updates():
    engine = make_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    with get_session(engine) as session:
        upsert_jobs(session, [_job("1")])
    with get_session(engine) as session:
        first_record = session.scalar(select(JobRecord))
        assert first_record is not None
        first_seen_before = first_record.first_seen_at

    with get_session(engine) as session:
        upsert_jobs(session, [_job("1", title="Updated title")])
    with get_session(engine) as session:
        row = session.scalar(select(JobRecord))
        assert row is not None
        assert row.first_seen_at == first_seen_before
        assert row.title == "Updated title"
