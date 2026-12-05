# NOTIF-10 build plan

Status: DONE by user direction for sequencing on 2026-12-01. Approved and built 2026-12-01. Prerequisite NOTIF-18 is DONE. The manual HITL checks below have not been reported as completed.

## Scope and files

- Add a notification detail route in `lolypos-ui/src/pages/notifications/[notification_id].vue`. It fetches the recipient-authorized `/notifications/me/{id}` response with an optional explicit `store_id`, shows full text, sender, scope, time, and only server-approved actions. Direct personal links work without an active store.
- Add small URL/action helpers and focused tests in `lolypos-ui/src/features/notifications/` so list taps and detail actions use only accepted typed destinations and safe IDs.
- Update the existing store inbox page to recheck each row through the authorized detail endpoint before navigating. Test/announcement/other rows open detail; stock and price rows go to a valid product/variant route, otherwise detail. Keep combined personal inbox presentation in NOTIF-19.
- Keep existing store API and recipient state intact. Add backend tests only if inspection finds an authorization or deleted-target gap in the existing detail contract.

## Interface and verification

- Detail URL: `/notifications/{notification_id}` with `?store_id={store_id}` only for a store-scoped notice. The API remains the authority for recipient, current store access, and destination existence.
- Verify direct personal links, store row actions, missing target fallback, unknown/unsafe routes, revoked store access, loading/error states, keyboard navigation, and browser Back behavior.
- Run focused UI tests, the complete UI unit suite, type-check and production build. Run relevant Python domain and notification HTTP tests if backend changes are necessary.

## Walkthrough and self-review

- `lolypos-ui/src/features/notifications/navigation.ts` and its test allow only UUID-based notification links and product/variant actions. Test and announcement taps always choose detail; inventory and price taps choose the typed route only after the server detail response confirms that the target still exists.
- `lolypos-ui/src/pages/notifications.vue` rechecks each store row through recipient-authorized detail before marking it read and opening the action or detail. A failed access check goes to the safe unavailable detail state.
- `lolypos-ui/src/pages/notifications/[notification_id].vue` loads direct personal links without a selected store and store links with their explicit store ID. It shows the full message, verified sender or `Origen no disponible`, scope, and time. It marks the notice read through the recipient route. Deleted targets remain readable without an action; revoked access reveals no notice content. The inbox link and normal browser Back both remain available.
- `lolypos-ui/src/stores/notifications.ts` types the optional store and sender fields used by the new detail API. NOTIF-19 retains responsibility for combined personal inbox rows.
- R1: all built notice types have a useful detail route or authorized product/variant action. C1/C6: the server authorizes recipient and current store access on every detail and read request; personal links carry no inferred store or recipient. C2: UI accepts only the server-confirmed typed destination and never constructs arbitrary URLs. No publisher or preference behavior changed.

## Verification

- UI: `pnpm exec vitest run` — 199 passed, including five new navigation cases. `pnpm run type-check`, `pnpm run build-only`, and focused ESLint on all changed UI files passed.
- API: `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts='' -q` — 110 passed. Connected `tests/test_notification_personal.py`, `test_notifications.py`, `test_notification_publisher.py`, `test_inventory_alert_policy.py`, and `test_inventory.py` — 31 passed on a disposable MongoDB replica set. The first run used standalone MongoDB and six transaction-dependent inventory tests failed; rerunning on a replica set passed all 31. The disposable container was stopped afterward.
- HITL still required: inspect the detail and fallback at 320, 360, and 390 px; open store and direct personal links by keyboard and screen reader; verify focus, the inventory action, unavailable state, and browser Back. No browser/device result is claimed here.
