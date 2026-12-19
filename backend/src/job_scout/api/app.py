import logging
from collections.abc import Iterator

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from job_scout.logging import configure_logging
from job_scout.models import HealthResponse, Job, SearchResponse
from job_scout.settings import settings
from job_scout.sources.base import JobSource
from job_scout.sources.fake import FakeSource
from job_scout.sources.greenhouse import GreenhouseSource
from job_scout.storage.db import get_session
from job_scout.storage.repository import upsert_jobs

configure_logging(settings.log_level)
logger = logging.getLogger(__name__)

app = FastAPI(title="job-scout")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["GET"],
    allow_headers=["*"],
)

sources: list[JobSource] = [FakeSource()]
if settings.greenhouse_board_tokens:
    sources.append(GreenhouseSource(settings.greenhouse_board_tokens))


def get_db_session() -> Iterator[Session]:
    with get_session() as session:
        yield session


@app.get("/health")
async def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/search")
async def search(q: str, session: Session = Depends(get_db_session)) -> SearchResponse:
    logger.info("search query=%s", q)
    jobs: list[Job] = []
    for source in sources:
        jobs.extend(await source.search(q))
    upsert_jobs(session, jobs)
    return SearchResponse(query=q, count=len(jobs), jobs=jobs)
