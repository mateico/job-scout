# ADR 0001: Monorepo layout and stack

## Status

Accepted

## Context

job-scout is a learning vehicle for the agentic software factory pattern (see
[ROADMAP.md](../ROADMAP.md)): a Python backend behind one API, a pipeline of
small testable modules (sources → normalize → ai → storage → api), and a
Next.js frontend. We need a repo layout and stack that keep the pipeline
modules independently testable and let an agent work on one part without
touching unrelated code.

## Decision

- **Monorepo**, not separate repos: `backend/`, `frontend/`, `docs/adr/`,
  `docs/specs/`, `.github/`. One PR can touch backend, frontend and CI
  together when a feature needs it, and CI runs from a single checkout.
- **Backend:** Python with `uv` for dependency management, FastAPI for the
  API, Pydantic/`pydantic-settings` for models and config, `httpx` for
  outbound calls, `selectolax`/BeautifulSoup and Playwright for scraping
  sources that lack an API. Quality gates: pytest, ruff, pyright.
- **Frontend:** Next.js + TypeScript, ESLint, Vitest, Playwright for one
  end-to-end test.
- **Data:** SQLite with Alembic migrations from day one, so the migration
  habit exists before there's real data to lose. Postgres + pgvector later,
  once semantic search needs it.
- **Containers:** a Dockerfile per service, run locally with Podman, orchestrated
  with `compose.yaml`.
- **CI/CD:** GitHub Actions per PR (lint → typecheck → test → build per
  service, plus a compose + Playwright e2e job); images published to GHCR on
  version tags.

## Consequences

- One CI pipeline must know about two languages; the jobs are kept separate
  per service so a backend-only PR doesn't wait on frontend tooling.
- Pydantic models at every boundary (API in/out, `JobSource` results) catch
  shape drift before it reaches the frontend or storage.
- SQLite is fine for a single-user learning project; moving to Postgres is a
  storage-module change, not a pipeline rewrite, because the pipeline talks
  to storage through one interface.
