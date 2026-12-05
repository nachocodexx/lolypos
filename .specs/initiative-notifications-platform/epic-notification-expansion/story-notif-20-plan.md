# NOTIF-20 build plan

Status: BUILT. NOTIF-20 was APPROVED; NOTIF-09 was DONE. This is a One Session notification delivery story. Physical device checks are deferred until NOTIF-07.

## Scope and files

- Extend `lolypos/src/lolypos/contexts/notification/api/personal_router.py` and `api/router.py` with recipient-authenticated personal device registration and per-type Push settings. Keep existing store routes compatible and require valid browser keys and current store access.
- Extend `infrastructure/preferences.py`, `publisher.py`, `projector.py`, and `push.py` so push eligibility uses Inbox ON, per-type Push ON, an opted-in device, the confirmed global role, and current store assignment. Keep independent recipient state and retry-safe push attempts; use an isolated test fixture for personal warning/critical transport without adding a production catalog type.
- Extend `lolypos-ui/src/stores/notificationPreferences.ts`, `composables/usePushNotifications.ts`, `pages/settings.vue`, and `public/push-sw.js` with distinct Inbox and Push controls, personal device opt-in, and opaque notice-specific click targets. Inbox OFF disables its Push control. Keep existing sound controls separate.
- Add focused HTTP/MongoDB, domain, dispatcher, and UI tests for defaults, Info opt-in, Critical push-off with mandatory inbox, personal and worker devices, role mismatch, access revocation, multi-store/multi-device, low/zero tags, subscription removal, and retry behavior.

## Interface and implementation choices

- Existing `enabled` remains the Inbox setting. Add `push_enabled` to the per-type preference response and a separate authenticated push-toggle route. The effective push setting is false while Inbox is off; the stored Push choice is preserved and resumes for future events if Inbox is later re-enabled. [ASSUMPTION] This preserves the user's prior Push choice while meeting the confirmed Inbox OFF rule.
- Personal subscriptions use `(user_id, endpoint, scope=personal)` and a nullable store ID. The same endpoint may have separate store records. Device removal deletes only the selected scope record.
- Push rows carry only opaque notification ID/scope/stage markers. A click opens recipient-authorized detail, and missing or revoked targets use its existing unavailable state.

## Verification and boundaries

- Run the Python domain/bootstrap suite and connected notification/inventory tests on MongoDB, plus UI unit tests, type check, build, and focused lint. Self-review epic R1/R5 and C1/C2/C3/C6/C7.
- Do not add new business producers, a production personal warning/critical type, the NOTIF-07 script, or HARDEN-01 global-role repair.
- HITL: physical desktop, Android, and iOS installed-PWA push checks wait for NOTIF-07 and are not claimed at BUILT.

## Build walkthrough

- The preference API and Settings now expose independent Inbox and Push switches. Info Push defaults OFF, Warning/Critical ON, and all eligible types may change Push while Inbox is ON. Critical Inbox remains locked ON. A stored Push choice is retained while a noncritical Inbox switch is OFF, but its effective delivery is suppressed.
- Personal device registration uses the signed-in user's ID, endpoint, and a personal scope. Store registrations remain separate for the same browser endpoint. Store registration requires an active store and an active assignment whose role matches `UserProfile.role`, including workers.
- The trusted publisher and inventory alert projector queue only eligible scoped devices. The dispatcher rechecks current preferences and store access at send time, so role conflicts or revoked access stop delivery. Per-recipient sent subscription IDs preserve retry state.
- Encrypted push payloads contain only an opaque notice ID, scope, store ID when needed, and stage. The service worker shows generic copy, gives low and zero stock distinct tags, and opens the recipient-authorized detail route. The existing detail fallback handles missing or revoked notices.
- No production personal warning/critical type was added. Integration tests temporarily register isolated catalog fixtures to verify those severities and two personal endpoints.

## Verification results (2026-12-01)

- Python domain and bootstrap: 110 passed.
- MongoDB connected notification, inventory, preference, publisher, and push policy suite: 41 passed, 1 existing FastAPI 422 deprecation warning.
- UI suite: 212 passed across 24 files, including the final low/zero regression.
- UI type check and production build: passed. Focused ESLint on the preference store and service-worker tests: passed.
- Broader focused ESLint across Settings and the push composable reported style violations in those files; a formatting-only rewrite is outside this story. Type check, build, and behavior tests passed.
- Physical desktop, Android, and iOS installed-PWA checks: pending until NOTIF-07 supplies the manual test sender. `HITL = Yes` remains.

## Self-review

R1/R5 and C1/C2/C3/C6/C7 were checked against the publisher, projector, dispatcher, APIs, Settings, and the authorized detail flow. Store and personal scopes stay separate; `UserProfile.role` controls push eligibility and a mismatched assignment fails closed. No business producer, NOTIF-07 script, or HARDEN-01 schema repair was added. The confirmed Inbox OFF rule applies to both catalog and inventory delivery; existing history is retained. Retry tags are stable for each notice and stock stage, and no message title or description enters push payloads.
