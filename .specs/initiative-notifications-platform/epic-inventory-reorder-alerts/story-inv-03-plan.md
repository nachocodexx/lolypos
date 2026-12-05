# INV-03 — Inventory alert integration verification and threshold policy

Status: BUILT, awaiting user review. Source: `tickets.toml` INV-03 (R4, C1), INV-05 decision, and `../arch-spine.md`.

## Build plan

1. Update the stock-level rule and inventory alert projector so `reorder_point` 0 disables low and zero alerts, including reconciliation of previously active episodes. Keep a positive threshold's low (`1..threshold`) and zero (`0`) classifications separate. Preserve one active episode per store/scope and recipient state on retries.
2. Accept disabled threshold values in the inventory API and catalog variant inputs; normalize `null` to the existing stored 0 representation, without a database migration. Reject negative values. Preserve omission-as-no-change on variant updates.
3. Update product and variant editors to explain that 0 disables alerts and validate nonnegative whole numbers before saving. Cover initial variant creation, variant metadata, and shared/per-variant inventory threshold controls.
4. Add focused domain, API, and projector/integration checks for threshold transitions, disabled/re-enabled alerts, sale/adjustment/replenish event processing, shared and per-variant scope, retry/reconciliation, and store/recipient isolation. Run feasible API and UI gates; document any environment limits.

## Interfaces and boundaries

- Keep response shape and persisted integer `reorder_point` compatible; a request `null` is normalized to 0 where explicitly supplied.
- INV-04 owns installed-device push verification. INV-06 owns the distinct zero-stage notice/push. INV-03 must not implement either.
- Do not change worker recipient eligibility; that remains NOTIF-14.

## Verification

- Targeted Python domain/use-case/integration tests and UI type check, tests, and build where feasible.
- Review changed code against R4/C1 and confirm all board statuses remain unchanged until a verified build can be marked BUILT.

## Walkthrough (2026-11-30)

- `lolypos/src/lolypos/shared/domain/value_objects.py` now reports low stock only for a positive threshold and a positive quantity. Stock 0 is the separate out-of-stock stage. `contexts/notification/infrastructure/projector.py` opens an episode only when a positive threshold is reached; switching to 0 resolves an active episode on the next stock write or sweep. It preserves one episode per store/scope and existing recipient seen/read state on retry.
- Inventory API schemas/router accept an explicit null point as disabled, normalize it to stored 0, and reject negatives. Catalog variant add/update schemas/router apply the same rule; omitted update fields still mean no change. `ProductVariant` also rejects negative points at the domain boundary. Existing response and document shapes remain integer-valued; no migration was made.
- `lolypos-ui/src/pages/addproduct.vue`, `products/[product_id].vue`, `products/[product_id]/variants/[variant_id].vue`, and `owner/inventory/products/[product_id]/variants/[variant_id].vue` explain the disabled value and validate whole nonnegative input at the editor. A blank variant metadata field explicitly sends null to disable; shared inventory rejects malformed input before save.
- Domain, inventory HTTP, and catalog HTTP tests cover low/zero separation, null/negative inputs, and update omission. `tests/test_inventory_alert_policy.py` covers projector retry and recipient state, disabled/re-enabled episodes, product/variant scopes, two stores, owner/manager selection, and processed adjustment, restock, and sale events.

## Verification results

- Local domain/use-case suite: 114 passed.
- Isolated MongoDB integration: inventory/notification files 20 passed; six focused policy/catalog route cases passed.
- UI: `pnpm run type-check` passed; Vitest 189 passed; `pnpm run build-only` passed. `git diff --check` passed in both component repos.
- A broader `tests/test_catalog.py` run had 76 passes and one failure in the existing product search/category-path test (`test_search_product_includes_category_path`, search returned zero rows). The two changed catalog route cases passed separately. This unrelated search failure was not changed by INV-03.
- No installed PWA/device push verification was performed; that belongs to INV-04. No distinct zero-stage delivery or second push was added; that belongs to INV-06. The UI editors have not been checked on a physical phone in this build.
