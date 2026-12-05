# UX-09 — Full-width search and labeled catalog controls

Status: BUILT after UX-08; phone/browser review remains open (`hitl = true`). Source: [epic story board](tickets.toml) and [architecture spine](../arch-spine.md).

## Target files

- `lolypos-ui/src/pages/owner/catalog/brands.vue`
- `lolypos-ui/src/pages/owner/catalog/categories.vue`

## Interface change

Place each local search field in its own full-width row with an accessible name beyond placeholder text. Add a labeled, 48 px **Más** trigger in the compact header; its **Importar o exportar CSV** item opens the existing `CatalogCsvDialog`, which retains separate import and export actions. Replace each icon-only create action with a visible 48 px primary **Añadir marca** or **Añadir categoría** control. Keep `#tour-add-brand-btn` and `#tour-add-category-btn` on those controls and update tour copy that refers to a `+`. Preserve `searchQuery`, `csvDialogOpen`, `openCreateDialog`, CRUD, and the category tree.

## Verification plan

- Inspect the bindings, labels, 48 px targets, focus order, menu path, and unchanged tour IDs in both templates.
- Run `pnpm run type-check`, `pnpm exec vitest run`, and `pnpm run build-only` from `lolypos-ui/` after both stories are implemented.
- HITL: at 320/360/390 px, search and clear; open Más and both CSV operations; create a brand/category; run the catalog tours; check keyboard and screen-reader names. Confirm completed Productos/Variantes controls remain usable before user DONE sign-off.

## Build record

- Changed both target pages so the local search is full width and explicitly named. Added the labeled Más → Importar o exportar CSV path to the existing dialog, plus 48 px primary Añadir marca/Añadir categoría controls. Updated both catalog-tour first-step descriptions to match the visible labels.
- Execution flow: the Más item sets the existing `csvDialogOpen` state, and `CatalogCsvDialog` still owns separate import/export actions; the create buttons still call the existing `openCreateDialog` handlers and retain their tour IDs. No CRUD, search computation, or category-tree logic changed.
- Verification: `pnpm run type-check` passed; `pnpm exec vitest run` passed (16 files, 168 tests); `pnpm run build-only` passed; `git diff --check` passed. Vitest printed happy-dom fetch-abort teardown messages but exited successfully.
- Targeted ESLint still reports existing findings in these two pages. Against committed versions, the current files introduce zero new findings and resolve two in each page.
- HITL remains: exercise search, Más, both CSV operations, create, keyboard/screen-reader names, and tours at 320/360/390 px on devices before DONE sign-off.
