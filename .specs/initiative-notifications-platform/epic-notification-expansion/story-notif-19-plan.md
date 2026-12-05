# NOTIF-19 build plan

Status: BUILT, pending user review and HITL. NOTIF-18 and NOTIF-10 are DONE. This was a One Session UI story. There is no separate notification UX spec in this initiative; the accepted personal inbox contract is in `../arch-spine.md`.

## Scope and files

- Change `lolypos-ui/src/stores/notifications.ts` to use the recipient-authorized `/notifications/me` list, count, bulk attention, and individual read routes. Pass only the selected store ID; with none, request personal notices. Keep personal count visible across store changes, reject stale responses, deduplicate pages by notice ID, and respect the server cutoff when updating local attention state.
- Update `lolypos-ui/src/pages/notifications.vue` to label personal rows `General` and store rows with the active store name, show a combined unread count, and open each row through NOTIF-10's authorized detail/action path.
- Update `lolypos-ui/src/components/AppBar.vue` so the badge uses the combined count and the NOTIF-06 arrival cue recognizes personal count changes once across store switches without treating a new store baseline as an arrival.
- Refresh counts after direct personal detail reads in `lolypos-ui/src/pages/notifications/[notification_id].vue`; clear notification state on logout in `lolypos-ui/src/stores/auth.ts`.
- Extend store and arrival tests under `lolypos-ui/src/stores/__tests__/` and `lolypos-ui/src/composables/__tests__/`.

## Verification

- UI tests cover personal-only mode, selected-store plus personal scope, another store excluded, deduplicated and sorted pages, cutoff attention writes, independent personal/store counts, store switching and stale responses, revoked store fallback, and the cue baseline.
- Run the complete UI unit suite, type check, production build, and focused lint. Reuse NOTIF-18 connected API authorization tests because this story changes no backend route.
- HITL remains: inspect 320/360/390 px, keyboard and screen reader row actions and count announcement, browser Back, and an arrival cue after a personal notice and store switch. Do not claim those manual checks passed without evidence.

## Boundaries and self-review

- No personal push subscriptions, per-type preferences, producer changes, or global-role hardening; they belong to NOTIF-20, NOTIF-09, later producer stories, and HARDEN-01 respectively.
- Review R5, C1, and C6: the server derives the recipient; UI sends at most one selected store, never a recipient ID; personal rows stay available without a store; no other store appears; existing attention timestamps remain monotonic.

## Walkthrough

- `lolypos-ui/src/stores/notifications.ts` now uses `/notifications/me` for list, counts, bulk seen/read, and individual read. With a selected store it sends that one `store_id`; without one it requests personal only. The server returns total, personal, and active-store counts. The store keeps the personal count while changing stores, discards stale responses, filters any row outside the selected scope, deduplicates page overlap, sorts by delivery time, and uses the server cutoff for local seen/read updates. A revoked or missing selected store clears the selection and retries in personal-only mode. Reset clears recipient state on logout.
- `lolypos-ui/src/pages/notifications.vue` shows the combined unread number and labels each row `General` or with the active store name. A tap rechecks the recipient-authorized detail route before using the NOTIF-10 action/detail navigation, and a failed read falls back to safe detail. `lolypos-ui/src/pages/notifications/[notification_id].vue` refreshes the combined bell count after a personal detail read.
- `lolypos-ui/src/components/AppBar.vue` uses the combined total. `lolypos-ui/src/composables/notificationArrival.ts` tracks personal and selected-store changes separately, so switching stores establishes a new store baseline while a personal increase can still produce one foreground cue. `lolypos-ui/src/stores/auth.ts` clears notification state on logout.
- Store and arrival tests cover no-store personal mode, selected-store isolation, duplicate and out-of-order pages, store switching and stale responses, revoked-store fallback, cutoff attention, and the cue baseline. `.specs/domain-rules.md` updates NOTIF-05 to match the built UI.

## Verification results

- UI: `pnpm exec vitest run --silent` — **206 passed** across 23 files. `pnpm run type-check`, `pnpm run build-only`, and focused ESLint on changed UI files passed. Vitest printed non-failing Happy DOM abort messages during teardown.
- API: `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts='' -q` — **110 passed**. With a disposable MongoDB 8 replica set, connected `test_notification_personal.py`, `test_notifications.py`, `test_notification_publisher.py`, `test_inventory_alert_policy.py`, and `test_inventory.py` — **31 passed**. One existing FastAPI 422 deprecation warning appeared. The disposable container was removed.
- R5: the combined view and bell use only one selected active store plus personal notices, including no-store mode; overlapping page rows are deduplicated. C1/C6: list and attention operations use recipient-authorized server routes, and the UI never supplies a recipient ID or another store. No backend or permission contract changed.
- HITL still required before user DONE: inspect the bell, mixed rows, empty state, and detail/Back flow at 320, 360, and 390 px; use keyboard and screen reader on row actions and count announcements; observe one foreground arrival cue for a personal notice and no false cue on store switch. No manual browser/device result is claimed.
