# backend

FastAPI service for job-scout.

## Layout

```
src/job_scout/
  api/app.py          FastAPI app: GET /health, GET /search?q=
  sources/base.py     JobSource protocol
  sources/fake.py     FakeSource, for the walking skeleton and tests
  sources/greenhouse.py  GreenhouseSource, over the public Greenhouse job-board API
  storage/db.py       SQLAlchemy engine, session, declarative Base
  storage/models.py   JobRecord ORM model (jobs table)
  storage/repository.py  upsert_jobs: dedupes on (source, source_id)
  models.py           Pydantic models (Job, SearchResponse, HealthResponse)
  settings.py         pydantic-settings, reads .env
  logging.py          structured (JSON) logging setup
alembic/              migrations (alembic upgrade head to create the DB)
```

## Commands

```bash
uv sync                                          # install deps
uv run alembic upgrade head                      # create/update the SQLite DB
uv run uvicorn job_scout.api.app:app --reload    # run the dev server
uv run pytest                                    # tests
uv run ruff check . && uv run ruff format .      # lint + format
uv run pyright                                   # type check
```
