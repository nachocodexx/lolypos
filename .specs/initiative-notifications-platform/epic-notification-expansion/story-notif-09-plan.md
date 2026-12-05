# NOTIF-09 build plan

Status: BUILT, pending user review and NOTIF-09 HITL. NOTIF-19 is DONE by explicit user sequencing direction. This was a One Session build. Manual NOTIF-19 UI checks are deferred until NOTIF-07; they are not evidence for this story.

## Scope and files

- Add recipient-owned per-type preferences under the authenticated notification API, using the controlled catalog and the user's `UserProfile.role` to list eligible types. All types default on; noncritical types may be changed; critical types are locked on. Show types without a live producer as `Not active yet`.
- Persist preference decisions per profile and type, shared across stores and devices. Apply the decision at publication, before creating each recipient delivery, in both the trusted publisher and the legacy inventory alert projector. Use stable event/recipient decisions so retries after a later re-enable do not backfill a suppressed delivery.
- Add a Settings UI section and client store for these server preferences. Keep the existing device push opt-in and NOTIF-06 sound mute independent.
- Add domain, HTTP/MongoDB, inventory, and UI tests for defaults, global-role visibility, validation, critical lock, independent users, multi-store and cross-device settings, future-only suppression, history retention, retry idempotence, push policy, and phone/keyboard behavior where automatable.

## Boundaries and verification

- Do not implement HARDEN-01 global-role consistency for all store permissions, NOTIF-20 personal/worker push subscriptions, or new business producers. Read profile role for preference eligibility and leave unrelated authorization flows intact.
- Run Python domain/bootstrap and focused connected notification/inventory suites, plus UI unit tests, type check, build, and focused lint. Self-review R2 and C1/C2/C3 against the build. Manual phone and keyboard Settings checks remain HITL.

## Walkthrough and self-review

- `lolypos/src/lolypos/contexts/notification/api/personal_router.py` adds authenticated list/update routes under `/notifications/me/preferences`. The list uses the current profile's global role and controlled catalog. All eligible types default on; critical controls are locked on; future producer types are labeled `Not active yet`. An update can change only the signed-in recipient's noncritical type. `infrastructure/preferences.py` owns the labels, producer availability, stored settings, and one immutable per-notice/recipient delivery decision.
- `infrastructure/publisher.py` and `infrastructure/projector.py` check that decision before inserting recipient rows. A prior delivery remains readable and a suppressed event cannot be delivered by a retry after re-enabling. Inventory keeps the same episode and low/zero-stage IDs. `db/__init__.py` indexes profile preference reads.
- `lolypos-ui/src/stores/notificationPreferences.ts` fetches and updates server settings, preserves the previous value on failure, and clears account data on logout through `stores/auth.ts`. `pages/settings.vue` shows the type controls alongside existing, independent device push and sound settings. Critical switches are visibly disabled. New backend and UI tests cover the server contract and both publication paths.
- R2/C3: noncritical settings are profile-wide, enabled by default, future-only, and do not erase history; critical delivery is mandatory. C1: the server derives the recipient and role from authenticated profile context. C2: publication still validates registered types and trusted sources, while delivery decisions preserve retry state. The separate global store-role hardening remains HARDEN-01.

## Verification results

- UI: `pnpm exec vitest run --silent` — **208 passed** in 24 files. `pnpm run type-check` and `pnpm run build-only` passed. Focused ESLint passed for the new preference store, its test, and auth store. `settings.vue` has **55 existing errors and 3 warnings outside the added section**; ESLint reported **zero findings on the added lines 309–353**, so a full-file lint pass is not claimed. Vitest printed non-failing Happy DOM abort messages at teardown.
- API: `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts='' -q` — **110 passed**. Connected preference, personal/store notification, publisher, inventory alert, and inventory suite on a disposable MongoDB 8 replica set — **35 passed**, one existing FastAPI 422 deprecation warning. The disposable container was removed.
- HITL remaining: inspect Settings at 320, 360, and 390 px; use keyboard and screen reader to inspect noncritical switches, the locked critical control, `Not active yet` labels, error/retry state, and separation from device push and sound controls. No manual browser/device result is claimed.
- Follow-up for DRAFT NOTIF-23: fixture cleanup must also preview and remove matching `notification_delivery_decisions` records for a selected test run, so an old suppression marker cannot affect a later reused run ID. No cleanup behavior is built here.
