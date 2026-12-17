import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from job_scout.logging import configure_logging
from job_scout.models import HealthResponse, SearchResponse
from job_scout.settings import settings
from job_scout.sources.fake import FakeSource

configure_logging(settings.log_level)
logger = logging.getLogger(__name__)

app = FastAPI(title="job-scout")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["GET"],
    allow_headers=["*"],
)
source = FakeSource()


@app.get("/health")
async def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/search")
async def search(q: str) -> SearchResponse:
    logger.info("search query=%s", q)
    jobs = await source.search(q)
    return SearchResponse(query=q, count=len(jobs), jobs=jobs)
