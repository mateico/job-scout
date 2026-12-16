# backend

FastAPI service for job-scout.

## Layout

```
src/job_scout/
  api/app.py       FastAPI app: GET /health, GET /search?q=
  sources/base.py  JobSource protocol
  sources/fake.py  FakeSource, for the walking skeleton and tests
  models.py         Pydantic models (Job, SearchResponse, HealthResponse)
  settings.py       pydantic-settings, reads .env
  logging.py        structured (JSON) logging setup
```

## Commands

```bash
uv sync                                          # install deps
uv run uvicorn job_scout.api.app:app --reload    # run the dev server
uv run pytest                                    # tests
uv run ruff check . && uv run ruff format .      # lint + format
uv run pyright                                   # type check
```
