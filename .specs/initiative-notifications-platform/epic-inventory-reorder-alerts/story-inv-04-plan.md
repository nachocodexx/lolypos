# INV-04 — Push and device verification

Status: BUILT, awaiting installed-device human verification. Source: `tickets.toml` INV-04 (R3, C1), the inventory epic, and `../arch-spine.md`.

## Build plan

1. Verify the existing store-scoped subscription API, push dispatcher, settings switch, and service-worker registration/click behavior against the current code. Preserve inbox delivery as the durable record and browser permission as an explicit opt-in.
2. Add focused automated checks for authenticated store/user subscription scope, unsubscribe, disabled/unavailable push, active owner/manager eligibility, invalid endpoint expiry, retry behavior, and no duplicate successful device send within one recipient delivery. Fix any concrete defect these checks expose without implementing INV-06 zero-stage behavior or NOTIF-14 worker push.
3. Confirm the production PWA build imports `push-sw.js` and give a practical HTTPS installed-PWA checklist for desktop, Android, and iOS. Record exact environment/device evidence and any checks that remain for human review (`hitl = true`).

## Interfaces and boundaries

- Keep push opt-in and store-scoped; no new public notification message API or sensitive push payload.
- A push can wake the app and open the authorized inbox. It cannot promise exact browser/OS delivery. INV-06 will distinguish low and zero stages in a later story.
- Existing notification inbox, seen/read, and stock episode records must remain authoritative.

## Verification

- Run focused API and UI tests, type check, production build, and static service-worker checks.
- Installed HTTPS PWA and OS notification display require manual evidence before user marks INV-04 DONE.

## Walkthrough (2026-11-30)

- `lolypos/src/lolypos/contexts/notification/infrastructure/push.py` now records each successful subscription ID on the recipient delivery immediately. If device A accepts a push while device B returns a retryable error, the next dispatch skips A and retries only B. Any 2xx response counts as accepted; expired 404/410 subscriptions are still removed. `push_sent_at` is not erased by a later failed attempt. This is best-effort external delivery, not an exactly-once browser guarantee.
- `lolypos/tests/domain/test_notification_push.py` covers retry without resending to A, active owner/manager eligibility, invalid endpoint expiry, unconfigured push remaining idle, and user/store-scoped subscription removal.
- `lolypos-ui/src/composables/__tests__/usePushNotifications.test.ts` checks permission only after explicit enable, store-scoped registration/removal, and denial without registration. `src/composables/__tests__/pushServiceWorker.test.ts` verifies generic notification content, foreground window message, and click navigation to the inbox.
- The production build contains `dist/push-sw.js` and imports it from `dist/sw.js`; the existing PWA manifest uses standalone display. No application UI or deployment configuration was changed.

## Verification results and limits

- API domain/bootstrap suite: 103 passed. New push-focused tests: 6 passed.
- UI suite: 193 passed. Type check, production build, new-test ESLint, and component-repo whitespace checks passed. Vitest emitted happy-dom teardown `AbortError` logs while still exiting successfully.
- The checked `deploy/env/lolypos.env` has no VAPID private key or subject set. This workspace has no browser binary or connected phone; Docker API access was denied in this session. No live push service, HTTPS installed PWA, Android, or iOS result is claimed.

## Human verification checklist (`hitl = true`)

Record the device, OS/browser version, HTTPS origin, installed-PWA state, and result for each supported Android and iOS device (plus a desktop browser if available):

1. Configure stable VAPID keys using `docs/deployment/docker.md#browser-notifications`, serve the app over HTTPS, install the PWA, sign in as an owner or manager, and select the intended store. Confirm the inbox works before enabling push.
2. In **Configuración → Notificaciones push**, enable push and grant OS/browser permission. Set a positive reorder point, reduce stock into the low range, and verify one inbox item plus one OS notification. Tap it; the authenticated inbox must open. Check the item links to the authorized product/variant.
3. Apply another sale/adjustment while the same episode remains low and wait for the dispatcher. Confirm no second low-stage device notification. Retry processing/reconciliation and confirm recipient seen/read state is preserved.
4. Disable push for that store or deny notification permission on another device. Open a fresh alert episode by restocking above the point and lowering stock again. Confirm an inbox item still arrives, but the opted-out/denied device gets no OS notification. A still-subscribed eligible device may receive one.
5. Verify that switching stores does not enable another store implicitly. Remove store access and verify no later push for that store. Record whether tapping a notification after access loss opens only an authorized inbox/unavailable view.

INV-06 will later verify a *second, distinct* zero-stage notification and device display; this checklist verifies the current single-stage per-episode push behavior.
