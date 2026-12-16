# frontend

Next.js app for job-scout: a search box and a results list, talking to the backend
over a typed API client.

## Layout

```
src/app/page.tsx           Home page: wires SearchBox + JobList to the API client
src/components/SearchBox.tsx
src/components/JobList.tsx
src/lib/api.ts              Typed fetch client (searchJobs, checkHealth)
src/lib/types.ts            Types matching the backend's Pydantic models
e2e/home.spec.ts            Playwright end-to-end test (mocks the API)
```

Set `NEXT_PUBLIC_API_BASE_URL` (see root `.env.example`) to point at the backend;
defaults to `http://localhost:8000`.

## Commands

```bash
pnpm install
pnpm dev                 # dev server, http://localhost:3000
pnpm lint
pnpm typecheck
pnpm test                # Vitest unit/component tests
pnpm test:e2e            # Playwright end-to-end test
pnpm build
```
