## TypeScript and web apps


- TypeScript `strict` plus `noUncheckedIndexedAccess`. No `any`; use `unknown` and narrow. No default exports unless a framework demands one.
- Always `pnpm`: `"packageManager": "pnpm@<exact>"`, Node pinned in `.node-version`, `pnpm install --frozen-lockfile` in CI. Never `npm` or `yarn`.
- Validate external data (API responses, env, `localStorage`) with Zod at the boundary.
- Web apps: Vite + React + React Router, Tailwind + shadcn/ui, client-rendered and statically hosted. Vitest for units; Playwright e2e written as Screenplay (tasks and questions, no locators in test bodies).
- A PWA ships a manifest, maskable icons, an offline fallback and a tested update prompt. Never cache authenticated API responses.
- Every async view handles loading, empty, error and success. Retry `GET` only. Every fetch has a timeout. Never show a raw error.
- Accessibility is WCAG 2.1 AA: native elements, a real `<label>` for every input, keyboard-operable, visible `:focus-visible`, contrast 4.5:1, never colour alone.
- Store time in UTC and money as integer minor units.
