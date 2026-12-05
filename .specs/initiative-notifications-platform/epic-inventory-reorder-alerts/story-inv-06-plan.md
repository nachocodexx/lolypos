# INV-06 build plan

Status: BUILT, pending HITL device review (2026-11-30)

## Contract

- Retain one active inventory episode per store and item. Store separate low and zero notification IDs in it. A direct-to-zero episode has only a zero ID. Preserve existing first `notification_id` for compatibility and infer the stage of older active episodes from their notification type.
- Insert each stage's notice and per-owner/manager recipient rows once. Reconciliation may refresh the current stage's stock text, but never replace a low notice with a zero notice or reset recipient attention/push state. Resolve both notices only after stock exceeds the positive threshold or alerts are disabled.
- Send an encrypted, non-sensitive zero-stage marker in Web Push and use it as a distinct service-worker display tag. Keep the notice text generic and the click destination in the inbox. Device subscription remains optional and store scoped.

## Files and checks

- `lolypos/.../notification/infrastructure/projector.py`: stage projection and episode persistence.
- `lolypos/.../notification/infrastructure/push.py`: RFC 8291 single-record `aes128gcm` payload for the zero-stage marker; reuse current VAPID and retry bookkeeping.
- `lolypos-ui/public/push-sw.js`: validated zero-stage tag and generic notice display.
- Inventory alert integration, push unit, and service-worker tests: low-to-zero, direct zero, retry, per-store recipient isolation, disabled threshold, restock/new episode, and distinct display.
- Update story board, master index, initiative context, and architecture notes after verification. Keep `hitl = true`; device display requires human review before DONE.

## Walkthrough

- `projector.py` persists `low_notification_id` and `zero_notification_id` alongside the compatible first `notification_id`. Low-to-zero creates a second critical notice with separate recipient rows. A direct-to-zero episode has no low-stage row. Legacy active episodes infer their existing stage from the saved notice type. Repeating zero, going to low and back, or retrying a projection preserves the zero ID and per-recipient seen/read/push fields. Stock above a positive point or disabling alerts resolves all stage notices; the next episode gets new IDs.
- `push.py` sends the zero recipient's opaque tag as a one-record RFC 8291 encrypted Web Push payload, using each browser subscription's P-256 public key and auth secret. It keeps VAPID authentication, active store assignment checks, opt-in subscriptions, and per-device success checkpointing. Ordinary notices stay payload-free.
- `push-sw.js` accepts only the expected opaque zero-stage tag shape and uses a separate browser notification tag; displayed text and click destination remain generic and store-safe.
- `test_inventory_alert_policy.py` covers two stores, owner/manager vs worker, low-to-zero, zero re-entry, recipient state, direct zero after a fresh episode, and resolving both notices. `test_notification_push.py` covers payload decryption and retrying one device without re-sending to an accepted device. `pushServiceWorker.test.ts` covers separate display tags and malformed marker fallback.

## Verification results

- Python domain/bootstrap suite: 108 passed. Isolated disposable MongoDB: inventory policy, notification, and inventory integration files, 21 passed. Local Python-to-Mongo integration could not connect through the workspace sandbox; the same test files passed inside an isolated Docker network with the host source and Python dependencies mounted.
- UI: 194 Vitest tests passed; `pnpm type-check`, `pnpm build`, and targeted ESLint passed. `git diff --check` passed in both component repositories.
- HITL remains: on a configured HTTPS PWA, opt in an owner and manager on a supported browser/device, take a positive-threshold item from low to zero, and confirm two distinct OS notices and inbox rows; revisit zero within the same episode and confirm no third push; restock above the point and reach zero again to confirm a new push. Repeat with an opted-out device and a second store. Review Android and iOS behavior where supported. INV-04 device evidence is still pending.
