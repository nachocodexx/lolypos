# UX-08 — Compact task headers

Status: BUILT; phone/browser review remains open (`hitl = true`). Source: [epic story board](tickets.toml) and [architecture spine](../arch-spine.md).

## Target files

- `lolypos-ui/src/pages/owner/catalog/brands.vue`
- `lolypos-ui/src/pages/owner/catalog/categories.vue`

## Interface change

Match the existing Productos/Variantes task-header hierarchy on Marcas and Categorías: a `primary-light`, `rounded-[20px]` card with `p-4`, a `text-lg` title, a 48 px decorative icon hidden below `sm`, and help text hidden below `sm`. Keep the existing page-specific title and desktop helper copy. Preserve all search, CSV, create, CRUD, tree, and tour behavior for UX-09 and later checks. No shared component extraction.

## Verification plan

- Inspect both page templates for the compact classes and unchanged tour anchors/handlers.
- Run `pnpm run type-check`, `pnpm exec vitest run`, and `pnpm run build-only` from `lolypos-ui/`.
- HITL: inspect 320/360/390 px viewport layouts and desktop text, including list/tree content above the fold and the completed Productos/Variantes pages. Record any device/browser findings before user DONE sign-off.

## Build record

- Changed both target page headers to the compact card, padding, title, icon, helper-text, and spacing hierarchy. No route, store, dialog, or list/tree logic changed.
- Self-review: the existing brand/category create controls and their tour IDs remain in the header flow; no product/variant source was modified.
- Verification: `pnpm run type-check` passed; `pnpm exec vitest run` passed (16 files, 168 tests); `pnpm run build-only` passed; `git diff --check` passed. Vitest printed happy-dom fetch-abort teardown messages but exited successfully.
- Targeted ESLint still reports existing findings in these two pages. Against committed versions, the current files introduce zero new findings and resolve two in each page.
- HITL remains: review 320/360/390 px widths, actual phone viewport height, desktop help text, and completed product/variant pages before DONE sign-off.
