---
description: Scaffold a new JobSource adapter (module, fixture, test)
argument-hint: <name>
---

Scaffold a new `JobSource` adapter named `$1` (lowercase, e.g. `greenhouse`, `lever`).
This is PR-1-only scaffolding: stubs and a passing test, no real HTTP calls yet,
no business logic beyond the stub — the person using this command fills that in next.

Create exactly these three files, then run the backend's checks and report the result:

1. **`backend/src/job_scout/sources/$1.py`** — a class named `<Name>Source` (PascalCase
   of `$1`) implementing the `JobSource` protocol from `sources/base.py`: a `name`
   class attribute set to `"$1"`, and an `async def search(self, query: str) -> list[Job]`.
   Leave the body as a clear `NotImplementedError` stub with a one-line comment
   pointing at `docs/adr/` and the root `CLAUDE.md`'s scraping-etiquette section
   (rate limits, retries with backoff, timeouts, caching, robots.txt; prefer a public
   API over scraping) for when it's implemented for real.

2. **`backend/tests/fixtures/$1/sample_response.json`** — a minimal plausible sample
   of whatever this source's API or page would return for one query, for the real
   test to load once implemented. A short placeholder array of 1-2 fake entries is fine.

3. **`backend/tests/test_$1_source.py`** — one test that instantiates `<Name>Source`
   and asserts calling `search(...)` raises `NotImplementedError` (matching the stub).
   Replace this test with real fixture-based assertions once `search` is implemented —
   don't leave the "raises NotImplementedError" test behind at that point.

After creating the files, run `uv run ruff format .`, `uv run ruff check .`, and
`uv run pytest` from `backend/`, fixing anything that fails. Then tell the person what
was created and that `search` still needs a real implementation before this source is
usable.
