## Tools

- **build**: pnpm, never `npm` or `yarn`: `"packageManager": "pnpm@<exact>"`, Node pinned in `.node-version`, `pnpm install --frozen-lockfile` in CI. `./run <task>` calls `pnpm run <task>`; the commands live in `package.json` scripts.
- **format**: Prettier. The pre-commit hook is Husky + lint-staged in place of `.githooks`.
- **markdown**: Prettier, as for the code.
- **lint**: oxlint. jscpd fails on duplicated code.
- **null-safety**: TypeScript `strict` plus `noUncheckedIndexedAccess`. No `any`; use `unknown` and narrow.
- **coverage**: lcov from Vitest.

## TypeScript and web apps

- No default exports unless a framework demands one.
- Validate external data (API responses, env, `localStorage`) with Zod at the boundary.
- Web apps: Vite + React + React Router, Tailwind + shadcn/ui, client-rendered and statically hosted, with every route lazy-loaded. Hashed assets are served `immutable`; `index.html` is never cached.
- State: Zustand for UI state, Dexie for local data, TanStack Query only for server state. Forms use react-hook-form with a Zod resolver.
- `openapi-typescript` generates REST types, committed and kept in an adapter; CI fails on drift.
- A PWA uses `vite-plugin-pwa` and ships a manifest, maskable icons, an offline fallback and a tested update prompt. Never cache authenticated API responses.
- Show an action only when the API response has its link in `_links`. Never evaluate a feature flag in the browser.
- Every async view handles loading, empty, error and success. Retry `GET`, and a mutation only with its `Idempotency-Key`. Every fetch has a timeout. Never show a raw error.
- Accessibility is WCAG 2.1 AA: native elements, keyboard-operable, visible `:focus-visible`, never colour alone, a skip link, `prefers-reduced-motion` honoured. Modals trap focus, close on `Escape` and return focus.
- Every Playwright journey runs `@axe-core/playwright` and fails on any violation.
- Format dates and money with `Intl.DateTimeFormat` and `Intl.NumberFormat`. Translations use `react-i18next` with `en.json`.
