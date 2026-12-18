# backend

FastAPI service. See root [CLAUDE.md](../CLAUDE.md) for project-wide conventions.

## Commands

```bash
uv run pytest                                    # tests
uv run ruff check . && uv run ruff format .      # lint + format
uv run pyright                                   # type check
uv run uvicorn job_scout.api.app:app --reload    # dev server
uv run alembic upgrade head                      # create/update the SQLite DB
uv run alembic revision --autogenerate -m "..."  # new migration after a model change
```

## Conventions specific to this service

- A new job source implements the `JobSource` protocol (`src/job_scout/sources/base.py`):
  one `search(query) -> list[Job]` method, nothing else. Use `/new-source <name>` to
  scaffold one.
- A source that calls a real API (e.g. `sources/greenhouse.py`) takes an optional
  `httpx.AsyncClient` in its constructor so tests can inject one backed by
  `httpx.MockTransport` against a saved fixture under `tests/fixtures/<source>/` —
  no real network calls in the test suite.
- Pydantic models live in `models.py` and sit at every boundary (API responses,
  `JobSource` results) — don't pass raw dicts between modules.
- Config goes through `settings.py` (`pydantic-settings`, reads `.env`), never
  `os.environ` directly.
- Route handlers in `api/app.py` stay thin: validate input, call a pipeline module,
  return a Pydantic model. Business logic belongs in the module, not the route.
- Storage lives in `storage/` (SQLAlchemy + Alembic). `upsert_jobs` dedupes on
  `(source, source_id)` — a model change there needs a new migration
  (`alembic revision --autogenerate`), checked in alongside the code change.
- A hook runs `ruff format` and the test suite after every edit to a file under this
  directory (see root `.claude/settings.json`); a failing test is reported back, not
  silently skipped.
