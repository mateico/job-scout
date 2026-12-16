from typing import Protocol

from job_scout.models import Job


class JobSource(Protocol):
    """A source of job listings. One input (a query), one output (jobs)."""

    name: str

    async def search(self, query: str) -> list[Job]: ...
