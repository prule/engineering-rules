## Tools

- **build**: pnpm, never `npm` or `yarn`: `"packageManager": "pnpm@<exact>"`, Node pinned in `.node-version`, `pnpm install --frozen-lockfile` in CI. `./run <task>` calls `pnpm run <task>`; the commands live in `package.json` scripts.
- **format**: Prettier. The pre-commit hook is Husky + lint-staged in place of `.githooks`.
- **markdown**: Prettier, as for the code.
- **lint**: oxlint.
- **null-safety**: TypeScript `strict` plus `noUncheckedIndexedAccess`. No `any`; use `unknown` and narrow.
- **coverage**: lcov from Vitest.

## TypeScript and web apps

- No default exports unless a framework demands one.
- Validate external data (API responses, env, `localStorage`) with Zod at the boundary.
- Web apps: Vite + React + React Router, Tailwind + shadcn/ui, client-rendered and statically hosted, with every route lazy-loaded. Hashed assets are served `immutable`; `index.html` is never cached.
- A PWA ships a manifest, maskable icons, an offline fallback and a tested update prompt. Never cache authenticated API responses.
- Show an action only when the API response has its link in `_links`. Never evaluate a feature flag in the browser.
- Every async view handles loading, empty, error and success. Retry `GET`, and a mutation only with its `Idempotency-Key`. Every fetch has a timeout. Never show a raw error.
- Accessibility is WCAG 2.1 AA: native elements, a real `<label>` for every input, keyboard-operable in visual tab order, visible `:focus-visible`, contrast 4.5:1 (3:1 for large text and UI borders), never colour alone.
- ARIA only where native HTML falls short. Modals trap focus, close on `Escape` and return focus to their opener.
- Every `<img>` has `alt`: `alt=""` when decorative. Headings descend in order. A skip link to the main content; honour `prefers-reduced-motion`.
- Every Playwright journey runs `@axe-core/playwright` and fails on any violation.
- Format dates and money with `Intl.DateTimeFormat` and `Intl.NumberFormat`. Translations use `react-i18next` with `en.json`.
