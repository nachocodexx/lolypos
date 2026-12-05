# NOTIF-24 — Restore deployed Web Push and verify device delivery

Status: DONE. The user verified live HTTPS push delivery on a device via Cloudflare Tunnel and marked the story complete. NOTIF-03, NOTIF-20, and NOTIF-07 are DONE.

## Build

- `docker-compose.yml` uses the API's existing deploy environment file as the source for both VAPID variables. Keep push opt-in and preserve deployments with no private key. Make health checks catch unusable VAPID configuration when a private key is supplied, and verify startup with a disposable configuration.
- `lolypos-ui/nginx.conf` serves the three stable worker script URLs with `Cache-Control: no-cache, no-store, must-revalidate`. The existing cache policy continues to apply to hashed build assets.
- `docs/deployment/docker.md` explains how to apply environment-file changes, verify readiness without printing key material, and prepare a same-origin HTTPS test deployment.
- Add deployment regression tests for resolved Compose environment and actual Nginx response headers. Run Python and UI tests and lint. Record deployment results independently from physical desktop, Android, and iOS verification.

## Contracts

- R2, C3, C7 keep per-type Inbox and Push preferences and device opt-in in force.
- R4, C2, C4 keep the existing trusted, local, bounded, preview-first fixture sender.
- R5, C1, C6 keep authenticated click-through, active-store and role checks, scoped subscriptions, and explicit personal recipients.
- Device testing uses an authorized same-origin HTTPS deployment and a disposable local fixture database. User review supplies physical device evidence.

## Deployment smoke checks

- `docker compose --env-file deploy/env/compose.env config --quiet` passed. The API service reads `LOLYPOS_VAPID_PRIVATE_KEY` and `LOLYPOS_VAPID_SUBJECT` from its existing configurable `env_file`. The health probe both checks OpenAPI and validates VAPID when a private key is supplied.
- An isolated API with a disposable MongoDB returned OpenAPI HTTP 200 and became healthy with a test key. The derived public key stayed the same across an API container restart. The push-disabled API also became healthy. A malformed key and a configured key with a missing subject each caused an unhealthy result. The network was internal and the probe printed no key material.
- Nginx passed `nginx -t` using the new config and existing production build assets. An HTTP probe returned exactly one `Cache-Control: no-cache, no-store, must-revalidate` header on each stable worker URL. A hashed JavaScript asset still returned one-year freshness and immutable caching.

## Automated verification and review

- `lolypos/tests/test_notification_deployment.py` exercises actual Nginx headers and a one-off API container's VAPID environment from a temporary Compose env file. Both tests passed. The separate 39-test push, test sender, publisher, preferences, and personal inbox regression run passed with no skips on a disposable MongoDB replica set. All 212 Vitest checks passed.
- Ruff passed on the new deployment test file. The broader Ruff scan reported 100 findings in existing Python files. UI ESLint reported 1,486 errors and 164 warnings in existing UI files. The deployment changes touch no Vue, TypeScript, or Python application modules.
- R2, C3, and C7 were verified by per-type defaults, Info opt-in, Inbox-off suppression, device opt-in, and revocation regression tests. R4, C2, and C4 were verified by the sender's read-only preview, named local targets, bounded input, safe destinations, and stable retry tests. R5, C1, and C6 were verified by personal recipient authorization, store isolation, independent seen/read state, scope-specific device rows, and current access checks.
- The automated build checks left the shared stack running as found and sent no live Web Push.

## Manual HTTPS verification

The user confirmed live HTTPS push delivery on a device through Cloudflare Tunnel. The report did not specify the device platform or individual checklist results.

1. On an authorized disposable deployment, configure the stable private key and subject and apply Compose changes with `./deploy.sh deploy lolypos lolypos-ui`. Use the same HTTPS origin for the app and its `/api/` proxy. Confirm an older browser profile loads the new worker after updating. Record the origin, browser/OS, and install state for desktop, Android, and the installed iOS PWA.
2. Sign in as a worker in the disposable store, grant permission, and enable device push for that store. Enable the `test` type's Push switch while Inbox is on. Run the examples below with the disposable stack's local `LOLYPOS_MONGODB_URI`, database name, and VAPID environment available to the CLI. Run each preview first and append `--execute` after it shows the expected recipient and push eligibility. Use a fresh run ID per test case.

   ```sh
   ./lolypos/send_notification.sh --store-name 'Example test store' --user test_worker --type test --run-id webpush-store-01 --send-push
   ./lolypos/send_notification.sh --scope personal --user test_worker --type test --run-id webpush-personal-01 --send-push
   ```

3. With the app backgrounded, check the OS notification and tap it to open the authenticated, authorized notice. Repeat the personal case with personal device push enabled and no active store. Check denial, another-store and nonrecipient isolation, and the Info Push default. Check that Push OFF or scope device opt-out still leaves an inbox notice, and that noncritical Inbox OFF suppresses both. Record actual provider/device behavior separately from automated coverage.
