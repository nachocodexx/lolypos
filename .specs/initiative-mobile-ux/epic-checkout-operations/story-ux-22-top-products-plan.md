# UX-22 top products build plan

Status: BUILT on 2026-11-28, pending human phone/browser review. One Session follow-up authorized by the user and approved in [UX-22 ticket](tickets.toml). Contracts: [architecture](ux-22-top-products-architecture.md), [UX design](ux-22-top-products-design.md), and [project context](../../project-context.md). [ASSUMPTION] K is an owner profile display preference from 1 to 20; default 3.

## Interface and flow

1. Add an optional product ID to each persisted variant breakdown row and report API response. Keep existing rows and totals. On old report reads, resolve missing IDs from the same store's variants in one read; missing relationships stay nullable.
2. Persist `exploration.report_top_products_limit` with backend default 3 and validate 1–20 before settings writes. Add the owner-only setting to the existing settings form and Pinia profile synchronization.
3. Derive distinct product rankings from full report variant rows, combine units/revenue exactly, then display K rows. Link resolved rows to owner product analytics; unresolved rows are readable without a link. Keep selected `report_id` in the route query for Back.

## Target files

- API identity settings domain/document/DTO/schema and any mapping needed for profile round-trip.
- Shift report generator, read model, repository, API schema/mapper, and dependency wiring.
- UI auth/settings store, settings page, report type/page, and a focused ranking helper.
- Focused backend and UI tests for defaults, validation, report ID, old documents, grouping, link behavior and route selection.

## Verification

- Run focused API tests, UI Vitest tests, `pnpm run type-check`, and `pnpm run build-only`.
- Check original report totals, empty/legacy states, and compatibility of old profile documents. Human 320/360/390 px and keyboard checks remain HITL; the developer leaves UX-22 BUILT for user sign-off.

## Build and verification

- The profile exploration setting defaults to 3 through domain, persistence document, auth DTO, and API response layers. PATCH rejects noninteger/out-of-range values with 422. The settings page shows an owner-only labeled control and uses its existing save action; failed reads/saves have visible feedback.
- New shift report variant rows retain the complete breakdown and include nullable `product_id`. Legacy rows resolve in one store-scoped variant lookup per page without rewriting reports. The single-report lookup now includes both shift and store IDs. The report UI combines variants by product with exact decimal-string arithmetic, stable rankings, K slicing, links to overall product analytics, and selected-report query synchronization.
- `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts='' -q`: 88 passed. Pure report tests cover legacy/new IDs, batch lookup, missing variants, settings validation/default, API list/single mapping, and cross-store lookup.
- `poetry run pytest tests/test_identity.py -o addopts='' -q`: 4 passed, 13 skipped because this session's pytest Mongo fixture is unavailable; HTTP round-trip evidence remains pending.
- `pnpm exec vitest run`: 178 passed across 17 files. `pnpm run type-check` and `pnpm run build-only` passed. Focused ESLint on the new ranking helper/test passed; broad changed-file ESLint reports pre-existing Vue formatting findings. Phone/browser checks at 320, 360, and 390 px, keyboard focus, and Back navigation remain HITL.
- Final review fixed two edge cases: failed profile refresh now returns an explicit failure even when an older profile is cached, and returning from analytics can load later report pages until the selected `report_id` is found. Refresh uses the same lookup to retain a selected older report. A focused auth regression test was added. After these changes, UI Vitest passed 179 tests, type-check and production build passed, and the pure backend report tests passed 4 tests. The browser/device checks remain HITL.
