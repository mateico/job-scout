from job_scout.sources.fake import FakeSource


async def test_fake_source_returns_jobs_matching_the_query() -> None:
    source = FakeSource()

    jobs = await source.search("android")

    assert len(jobs) > 0
    assert all(job.source == "fake" for job in jobs)
    assert all("Android" in job.title for job in jobs)


async def test_fake_source_ids_are_unique() -> None:
    source = FakeSource()

    jobs = await source.search("python")

    assert len({job.id for job in jobs}) == len(jobs)
