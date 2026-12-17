# frontend

Next.js (App Router, TypeScript) app. See root [CLAUDE.md](../CLAUDE.md) for
project-wide conventions.

## Commands

```bash
pnpm dev                 # dev server, http://localhost:3000
pnpm lint
pnpm typecheck           # runs `next typegen` first — needed on a fresh checkout
pnpm test                # Vitest + Testing Library
pnpm test:e2e            # Playwright, mocks the backend
pnpm test:e2e:compose    # Playwright against the real `docker compose` stack
pnpm build
```

## Conventions specific to this app

- Components live in `src/components/`, colocated with a `*.test.tsx` of the same
  name — don't put component tests in a separate `tests/` tree.
- All backend calls go through `src/lib/api.ts` (typed, throws `ApiError`); no
  component calls `fetch` directly.
- Types in `src/lib/types.ts` mirror the backend's Pydantic models — update both
  sides together when the API shape changes.
- `NEXT_PUBLIC_*` env vars are inlined at build time, not read at runtime: changing
  `NEXT_PUBLIC_API_BASE_URL` means rebuilding, not just restarting.
- A hook runs `vitest related` on the edited file's tests after every edit under
  `src/` (see root `.claude/settings.json`); a failing test is reported back, not
  silently skipped.
