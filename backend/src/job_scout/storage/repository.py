from dataclasses import dataclass
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from job_scout.models import Job
from job_scout.storage.models import JobRecord


@dataclass
class UpsertResult:
    inserted: int
    updated: int


def upsert_jobs(session: Session, jobs: list[Job]) -> UpsertResult:
    now = datetime.now(UTC)
    inserted = 0
    updated = 0

    for job in jobs:
        existing = session.scalar(
            select(JobRecord).where(
                JobRecord.source == job.source,
                JobRecord.source_id == job.id,
            )
        )
        if existing is None:
            session.add(
                JobRecord(
                    source=job.source,
                    source_id=job.id,
                    title=job.title,
                    company=job.company,
                    location=job.location,
                    url=str(job.url),
                    description=job.description,
                    first_seen_at=now,
                    last_seen_at=now,
                )
            )
            inserted += 1
        else:
            existing.title = job.title
            existing.company = job.company
            existing.location = job.location
            existing.url = str(job.url)
            existing.description = job.description
            existing.last_seen_at = now
            updated += 1

    return UpsertResult(inserted=inserted, updated=updated)
