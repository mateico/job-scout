from pydantic import HttpUrl

from job_scout.models import Job


class FakeSource:
    """Deterministic in-memory JobSource, for the walking skeleton and tests."""

    name = "fake"

    async def search(self, query: str) -> list[Job]:
        return [
            Job(
                id=f"fake-{i}",
                title=f"{query.title()} Engineer {i}",
                company=f"Fake Co {i}",
                location="Remote",
                url=HttpUrl(f"https://example.com/jobs/fake-{i}"),
                description=f"A fake {query} job for the walking skeleton.",
                source=self.name,
            )
            for i in range(1, 4)
        ]
