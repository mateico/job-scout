# job-scout

Job searcher: Python/FastAPI backend, Next.js frontend. Built as a learning vehicle
for the agentic software factory pattern — see [docs/ROADMAP.md](docs/ROADMAP.md).

## Architecture

```
sources -> normalize -> ai -> storage -> api -> frontend
```

Pipeline modules in `backend/`, each with one input and one output so each is
testable alone. `frontend/` is a thin client over the API. No module calls another
pipeline stage directly except through its declared interface (e.g. `JobSource`).

## Commands

Not wired up yet (land in PR 2/3). Planned:

- Backend: `uv run pytest`, `uv run ruff check`, `uv run ruff format`, `uv run pyright`
- Frontend: `pnpm lint`, `pnpm typecheck`, `pnpm test`, `pnpm build`
- Pre-commit: `uvx pre-commit run --all-files` (or `uvx pre-commit install` once, to
  run automatically on `git commit`)

## Conventions

- **Conventional Commits** for every commit message (`feat:`, `fix:`, `docs:`,
  `chore:`, `test:`, `ci:`, ...).
- **Branch per feature**, merged via PR; `main` is protected and only takes merges
  that pass CI.
- **Every change ships with tests.** A PR that adds behavior without a test isn't
  done.
- **Never edit a test just to make it pass.** If a test fails, fix the code, or if
  the test itself is wrong, say so and explain why before changing it.
- **One spec per non-trivial change**, from `docs/specs/TEMPLATE.md`, when the work
  isn't a one-line fix.
- **One ADR per significant decision** in `docs/adr/`, short and readable by a human.
- Keep new files short; prefer a few obvious modules over one large one.

## Scraping etiquette (once sources exist)

Respect rate limits and `robots.txt`, retry with backoff, cache responses, prefer
sources with a public API (Greenhouse, Lever, Ashby) over scraping. Never scrape
LinkedIn.
