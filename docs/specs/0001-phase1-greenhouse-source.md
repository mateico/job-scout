# Spec: Phase 1 — Greenhouse source, storage, dedupe

## Goal

Replace the walking skeleton's `FakeSource` with a real job source (Greenhouse's
public job-board API) and persist what it finds, so repeated searches accumulate a
deduped set of real postings instead of re-fetching and discarding them.

## Scope

- In scope:
  - A storage layer: SQLite + Alembic migrations, a `jobs` table, an upsert
    operation that dedupes on `(source, id)`.
  - A `GreenhouseSource` adapter implementing the existing `JobSource` protocol,
    tested against saved JSON fixtures (no live network calls in tests).
  - Wiring: `/search` fetches from configured source(s), upserts results into
    storage, and returns them.
- Out of scope (later phases):
  - Ranking, embeddings, summaries (Phase 2).
  - Reading search results back from storage instead of live source calls.
  - Any source other than Greenhouse.
  - Scheduled/background fetching.

## Design notes

- Storage uses SQLAlchemy (sync) + Alembic, matching `settings.database_url`.
  `jobs` table: autoincrement `id` PK, unique constraint on `(source, source_id)`,
  plus `title`, `company`, `location`, `url`, `description`, `first_seen_at`,
  `last_seen_at`. `source_id` is the existing `Job.id` field from the pipeline
  model (e.g. a Greenhouse posting ID); it's renamed only at the storage boundary
  to avoid clashing with the DB row's own `id`.
- Upsert: new `(source, source_id)` → insert with `first_seen_at = last_seen_at =
  now`. Existing → update mutable fields and `last_seen_at`; `first_seen_at`
  untouched. This is the dedupe.
- `GreenhouseSource` takes a list of configured board tokens (company slugs) via
  settings, fetches `https://boards-api.greenhouse.io/v1/boards/{token}/jobs`,
  maps each posting into the shared `Job` model.
- Fixtures are real (sanitized) Greenhouse API responses saved under
  `backend/tests/fixtures/greenhouse/`, loaded by tests via `httpx.MockTransport` or
  a recorded-response fixture — no real HTTP in the test suite.

## Acceptance criteria

- [x] `jobs` table created via an Alembic migration (`alembic upgrade head` works
      from a fresh DB).
- [x] Upserting the same `(source, source_id)` twice results in one row, with
      `last_seen_at` advanced and `first_seen_at` unchanged.
- [x] Upserting a new `(source, source_id)` inserts a new row.
- [x] `GreenhouseSource.search(query)` returns `Job` objects parsed from a saved
      fixture, filtered by `query` against title (case-insensitive substring).
- [x] `/search` persists fetched jobs via the storage layer as a side effect and
      still returns them in the response (shape unchanged from the client's
      point of view).
- [x] All existing tests, lint, and type checks stay green; new modules covered
      by their own tests.

## Test plan

- Unit tests:
  - `backend/tests/test_storage.py`: insert/upsert/dedupe behavior against an
    in-memory SQLite DB.
  - `backend/tests/test_greenhouse_source.py`: fixture-driven parsing and
    filtering, no network.
  - A smoke test that `alembic upgrade head` runs cleanly from an empty DB.
- Integration / e2e tests: none new; existing `/search` tests extended to assert
  persistence as a side effect (query storage directly after calling the
  endpoint).
- Manual verification: `uv run alembic upgrade head`, then hit `/search?q=...`
  against a real configured Greenhouse board token and confirm rows appear in
  `data/job_scout.db`.
