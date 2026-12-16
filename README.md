# job-scout

A small job searcher (Python/FastAPI backend, Next.js frontend) built as a learning
vehicle for the agentic software factory pattern. The product matters less than the
factory: once the rails (CI, tests, agent conventions) work, the search target is
just configuration. See [docs/ROADMAP.md](docs/ROADMAP.md) for the full plan.

## Architecture

```
sources -> normalize -> ai -> storage -> api -> frontend
```

Each stage is a small module with one input and one output, so each is testable in
isolation: sources against saved fixtures, `ai/` with a fake LLM client, the API with
FastAPI's `TestClient`, the frontend with Playwright.

## Layout

- `backend/` — FastAPI service (pipeline modules, API).
- `frontend/` — Next.js app.
- `docs/adr/` — one ADR per significant decision.
- `docs/specs/` — spec template and specs for non-trivial changes.
- `.github/` — PR template, CI workflows (added in PR 5).

## Status

Phase 0 (walking skeleton + factory rails) is in progress. Nothing runs yet; see the
roadmap's PR list for what each PR adds.

## Conventions

See [CLAUDE.md](CLAUDE.md).
