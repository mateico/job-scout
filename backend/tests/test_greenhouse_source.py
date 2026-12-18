import json
from pathlib import Path

import httpx

from job_scout.sources.greenhouse import GreenhouseSource

FIXTURE = json.loads(
    (Path(__file__).parent / "fixtures" / "greenhouse" / "sample_response.json").read_text()
)


def _client_for_fixture() -> httpx.AsyncClient:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/v1/boards/acme/jobs"
        return httpx.Response(200, json=FIXTURE)

    return httpx.AsyncClient(transport=httpx.MockTransport(handler))


async def test_search_filters_by_title_case_insensitive():
    source = GreenhouseSource(board_tokens=["acme"], client=_client_for_fixture())

    jobs = await source.search("android")

    assert {job.title for job in jobs} == {
        "Senior Android Engineer",
        "Android Developer, Payments",
    }


async def test_search_maps_fields_from_posting():
    source = GreenhouseSource(board_tokens=["acme"], client=_client_for_fixture())

    jobs = await source.search("Senior Android Engineer")

    assert len(jobs) == 1
    job = jobs[0]
    assert job.id == "1111111"
    assert job.company == "Acme Corp"
    assert job.location == "Remote - Latin America"
    assert str(job.url) == "https://job-boards.greenhouse.io/acme/jobs/1111111?gh_jid=1111111"
    assert job.source == "greenhouse"
    assert job.description is not None
    assert "<" not in job.description
    assert "Senior Android Engineer" in job.description


async def test_search_with_no_matches_returns_empty_list():
    source = GreenhouseSource(board_tokens=["acme"], client=_client_for_fixture())

    jobs = await source.search("nonexistent role")

    assert jobs == []


async def test_search_queries_every_configured_board_token():
    tokens_seen: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        token = request.url.path.split("/")[3]
        tokens_seen.append(token)
        return httpx.Response(200, json={"jobs": [], "meta": {"total": 0}})

    client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    source = GreenhouseSource(board_tokens=["acme", "widgetco"], client=client)

    await source.search("android")

    assert tokens_seen == ["acme", "widgetco"]
