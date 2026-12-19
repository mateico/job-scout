import html
from typing import Any

import httpx
from selectolax.lexbor import LexborHTMLParser

from job_scout.models import Job

BASE_URL = "https://boards-api.greenhouse.io/v1/boards"


def _to_job(posting: dict[str, Any]) -> Job:
    location = posting.get("location") or {}
    content = posting.get("content")
    description = (
        LexborHTMLParser(html.unescape(content)).text(separator=" ").strip() if content else None
    )

    return Job(
        id=str(posting["id"]),
        title=posting["title"],
        company=posting["company_name"],
        location=location.get("name"),
        url=posting["absolute_url"],
        description=description,
        source="greenhouse",
    )


class GreenhouseSource:
    """JobSource over Greenhouse's public job-board API, one board token per company."""

    name = "greenhouse"

    def __init__(self, board_tokens: list[str], client: httpx.AsyncClient | None = None) -> None:
        self._board_tokens = board_tokens
        self._client = client

    async def search(self, query: str) -> list[Job]:
        client = self._client
        owns_client = client is None
        if owns_client:
            client = httpx.AsyncClient(timeout=10.0)

        try:
            jobs: list[Job] = []
            for token in self._board_tokens:
                response = await client.get(f"{BASE_URL}/{token}/jobs", params={"content": "true"})
                response.raise_for_status()
                postings = response.json()["jobs"]
                jobs.extend(
                    _to_job(posting)
                    for posting in postings
                    if query.lower() in posting["title"].lower()
                )
            return jobs
        finally:
            if owns_client:
                await client.aclose()
