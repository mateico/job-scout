# Agentic software factory: job searcher project

Dec 15, 2026 · @Mateo

## Goal

Build a small job searcher (Python backend, web frontend) as a vehicle for learning the agentic software factory pattern. The product matters less than the factory: once the rails work, the search target (Android developer today) is just configuration.

An agentic software factory is a setup where:

- **You** write specs, design guardrails and approve at checkpoints (plan, merge, production).
- **An orchestrator agent** plans the work and delegates to **subagents** (explorer, implementer, test writer, reviewer).
- **Tests, hooks and CI** decide whether the work is correct. An agent that can't verify itself is guessing.
- **Loops** with stop conditions: the agent fixes and retries until green, or hands off to you after a set number of attempts.

## Tools and IDE setup

Start from an empty folder, not a new file. Claude Code creates the files; the editor is where you read diffs, debug and run tests.

**Editor vs agent mode in VS Code:** use the **Claude Code extension** (or `claude` in the integrated terminal) as your agent. Don't mix in VS Code's built-in Copilot agent mode on the same project: two agents with different rules on one repo will fight each other's conventions. Use the plain editor for reading and small manual edits.

| Area           | Tool                                                                                    |
| -------------- | --------------------------------------------------------------------------------------- |
| Editor         | VS Code + Claude Code extension (PyCharm also works)                                    |
| Agent          | Claude Code, on the Max subscription                                                    |
| Python         | uv, FastAPI, Pydantic, pydantic-settings, httpx, selectolax / BeautifulSoup, Playwright |
| Python quality | pytest, ruff, pyright                                                                   |
| Frontend       | Next.js + TypeScript, ESLint, Vitest, Playwright                                        |
| Data           | SQLite + Alembic migrations (Postgres + pgvector later)                                 |
| LLM            | Anthropic API (Haiku for cheap calls), behind an `LLMClient` interface                  |
| Containers     | Docker files + compose, run locally with Podman                                         |
| CI/CD          | GitHub Actions, images published to GHCR                                                |

Useful VS Code extensions: Python, Pylance, Ruff, ESLint, Docker, GitHub Actions, Playwright Test.

## Architecture

_Diagram: One API fronts a pipeline of small, separately testable modules (job-scout architecture · frontend, API, 5 pipeline modules)_

Each module has one input and one output, so each is tested alone: sources against saved fixtures, ai/ with a fake LLM client, the API with FastAPI's TestClient, the frontend with Playwright. Changing the job you search for is a query change, not a code change.

## Claude Code features, in learning order

Add one feature per stage so you can see what each one changes.

1. **`/init` + `CLAUDE.md`:** architecture, commands (`uv run pytest`, `uv run ruff check`), conventions, "every change ships with tests", "never edit tests to make them pass". Short extra `CLAUDE.md` files in `backend/` and `frontend/`.
2. **Plan mode (Shift+Tab):** the agent proposes a design before writing code. Ask "why?" until you understand it, then approve.
3. **Permissions (`.claude/settings.json`):** allow `uv run`, `pnpm`, `git`; deny reading `.env`, `rm -rf`, force-push.
4. **Hooks:** after each edit, ruff format plus the tests for that module. This is your first automatic loop.
5. **Slash commands / skills:** e.g. `/new-source <name>` scaffolds an adapter, a fixture and a test.
6. **Subagents (`.claude/agents/`):** `test-writer` and a read-only `reviewer`; Haiku for exploration.
7. **MCP:** the Playwright MCP, so the agent can inspect a job site's structure.
8. **GitHub Action:** CI on every PR, later `@claude` on issues.
9. **Worktrees + parallel agents:** last, once the modules are stable.

## Phase 0: walking skeleton + factory rails

Build the factory before the product. **Done when:** `docker compose up` shows a page where a query returns (fake) jobs, every PR runs CI and can't merge unless green, and Claude can add a feature by following the rails.

One PR per step, so you practice the PR → CI → merge loop from day one:

- [x] **PR 1, repo and conventions:** monorepo (`backend/`, `frontend/`, `docs/adr/`, `docs/specs/`, `.github/`), protected `main`, branch per feature, Conventional Commits, PR template, `.env.example`, pre-commit.
- [x] **PR 2, backend skeleton:** uv + lockfile, FastAPI `/health` and `/search?q=`, `JobSource` interface + `FakeSource`, Pydantic models, settings, structured logging; tests with pytest, ruff, pyright.
- [x] **PR 3, frontend skeleton:** Next.js search box + results list, typed API client, ESLint, type check, Vitest, one Playwright end-to-end test.
- [x] **PR 4, Docker:** multi-stage Dockerfile per service, non-root user, healthcheck, `compose.yaml`.
- [x] **PR 5, CI/CD:** GitHub Actions jobs for backend (ruff → pyright → pytest + coverage), frontend (lint → typecheck → test → build), e2e (compose + Playwright) and docker build; push images to GHCR on version tags; Dependabot, secret scanning, required checks.
- [x] **PR 6, agent rails:** `CLAUDE.md` files, `.claude/settings.json` permissions, hooks, `/new-source` command, spec template.

## Senior concerns, costs and guardrails

**Engineering concerns to add as they come up:**

- **Scraping etiquette:** rate limits, retries with backoff, timeouts, caching, robots.txt. Prefer sources with public APIs (Greenhouse, Lever, Ashby job boards, job-board APIs). Don't scrape LinkedIn: it breaks their terms and risks your account. For people, generate search links you open yourself.
- **Data:** Alembic migrations from day one; Pydantic models at every boundary.
- **Releases:** semantic version tags, changelog, images tagged by version.
- **Reliability:** consistent API error format, health and readiness endpoints.
- **Decisions:** one short ADR per significant choice in `docs/adr/`, readable by you and the agents.

**Monthly budget to start ([prices as of Dec 2026](https://platform.claude.com/en/docs/about-claude/pricing)):**

| Item                                                | Cost (USD/month) |
| --------------------------------------------------- | ---------------- |
| Claude Max 5x (interactive agent work)              | 100              |
| API key for CI and the app's LLM calls, hard-capped | 20–50            |
| GitHub Actions (private repo, $12 included compute) | 0                |
| Hosting (Cloudflare free tier)                      | 0                |

API list prices per million tokens (input / output): Opus 5.5 $4 / $20, Sonnet 5.5 $2 / $10, Haiku 5.5 $0.10 / $0.50; Batch API halves both.

**Cost guardrails:** set a model per subagent (Haiku for cheap work), a turn limit on every loop (`--max-turns`), a spend limit on the API key, agents triggered on purpose (label or `@claude`, not every push), a fake LLM client in tests, and `/cost` to track sessions.

## How to start

1. Create the project folder and repo:

   ```bash
   mkdir job-scout && cd job-scout
   git init
   gh repo create job-scout --private --source=. --remote=origin
   code .
   ```

2. Check the tools are installed: `uv --version`, `node --version`, `pnpm --version`, `podman --version`, `claude --version`.
3. In VS Code, open the Claude Code panel (or run `claude` in the integrated terminal).
4. Switch to **plan mode** (Shift+Tab) and paste the first prompt below.
5. Review the plan, ask questions, approve, then review the diff before committing.
6. Open PR 1 on a branch, merge it, and repeat with PR 2.

**First prompt (PR 1 only):**

```markdown
We are building "job-scout": a job searcher with a Python (FastAPI) backend and a Next.js frontend, built as a learning project for an agentic software factory. I am an experienced Android/Kotlin developer, new to Python and backend.

This task is PR 1 only: repo and conventions. Do not write application code yet.

Create:

- Monorepo folders: backend/, frontend/, docs/adr/, docs/specs/, .github/
- A root README.md and a root CLAUDE.md describing the architecture (sources -> normalize -> ai -> storage -> api -> frontend), the conventions below and the planned commands
- Conventions: Conventional Commits, a branch per feature, every change ships with tests, never edit tests just to make them pass
- .gitignore for Python, Node and env files; .env.example
- .github/pull_request_template.md
- docs/adr/0001-monorepo-and-stack.md recording the stack choices
- docs/specs/TEMPLATE.md (goal, scope, acceptance criteria, test plan)

Plan first and explain each choice briefly so I can learn. Keep files short.
```

## Next phases

1. **Phase 1, first real source:** one adapter against a public job-board API, tested with saved fixtures; storage with SQLite + Alembic; dedupe.
2. **Phase 2, AI layer:** query expansion, embeddings for semantic matching, ranking against your profile, one-line summaries; all behind `LLMClient` with a fake client in tests.
3. **Phase 3, people module:** per-company search links and public team info, no profile scraping.
4. **Phase 4, more automation:** reviewer and test-writer subagents, `@claude` GitHub Action, scheduled searches.
5. **Phase 5, parallel agents:** worktrees, an orchestrator coordinating several tasks, deploys with manual approval for production.

Open question: which job sources to build first (LatAm boards, remote-first international, or specific company watchlists).
