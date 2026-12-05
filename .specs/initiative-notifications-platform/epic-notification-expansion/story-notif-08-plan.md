# NOTIF-08 build plan

Status: BUILT, pending user review. Track: One Session. Source: NOTIF-08 in `tickets.toml`, the notification architecture spine, and the supplied implementation plan. [ASSUMPTION] The request to implement this plan authorized DRAFT → APPROVED. Only the user may mark DONE.

## Scope and files

- Add a controlled notification type registry and a trusted MongoDB publisher under `lolypos/src/lolypos/contexts/notification/`. The registry owns Spanish text, required versioned parameters, roles, importance, source context, and safe destination policy. The publisher takes an authenticated server context or an allowlisted system producer, resolves eligible active members or explicit personal recipients, and uses stable IDs and insert-only recipient state.
- Extend the notification model for optional store scope and verified sender. Add the sender display snapshot to the existing store notification response, with `Origen no disponible` for legacy records lacking a provable sender.
- Add focused domain and MongoDB tests under `lolypos/tests/`. Preserve inventory episode writes and existing store routes. No business event producer, personal read API, preference UI, or shell sender is added here.

## Interface and verification

- Internal async publisher accepts a registered type, versioned parameters, source event, optional store, explicit recipient IDs where required, verified sender, and optional push request. It returns the stable notice ID. Unknown or extra parameters, forged sender shape, unsafe destination, inactive/cross-store recipient, and implicit personal/test broadcast fail before writing.
- Push is queued only for warning/critical recipients with an active eligible subscription; existing inventory alert behavior stays intact. Personal subscription registration and dispatch belong to NOTIF-20, so personal notices stay inbox-only until then. [ASSUMPTION] A storeless personal warning can be persisted now but cannot queue push before that subscription path exists.
- Verify repeated and concurrent publication, independent recipient state, role/store isolation, source/sender validation, and legacy sender rendering. Run Python domain/bootstrap and focused MongoDB notification/inventory integration tests.

## Built walkthrough

- `domain/registry.py` defines the accepted Spanish catalog, importance, roles, source contexts, icons, safe detail/inventory destination policy, exact version-1 fields, and text/numeric validation. The `test` key is stable and requires named recipients.
- `infrastructure/publisher.py` validates a typed source and trusted system producer or authenticated store user, active store and audience, explicit personal recipients, and store-bound inventory destinations before writing. Its UUIDv5 key derives from type, scope, and source. MongoDB `$setOnInsert` preserves notice snapshots and each recipient's seen/read/push state on repeated or concurrent publication. Info is inbox-only; warning/critical queue only for subscribed active owner/manager store devices supported by the current dispatcher. Assigned-worker shift reminders exclude other workers.
- `domain/models.py` accepts optional store scope and names the catalog types. `api/router.py` adds a safe sender label to existing store-list items; legacy rows with no provable sender show `Origen no disponible`. Inventory episode projection and existing routes are unchanged.
- New registry and MongoDB publisher tests check parameters, forgery, role/store boundaries, inactive users, personal explicit selection, independent state, concurrency, push eligibility, and assigned-worker filtering. The existing notification HTTP test asserts the legacy sender label.

## Verification

- `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts='' -q`: **110 passed**.
- Disposable MongoDB 8 replica set (`mongodb://127.0.0.1:55438/?directConnection=true`): `poetry run pytest tests/test_notification_publisher.py tests/test_notifications.py tests/test_inventory_alert_policy.py tests/test_inventory.py -o addopts='' -q`: **27 passed**, one pre-existing FastAPI deprecation warning.
- No deployment or test command changed. Personal inbox/API and personal/worker device push remain in NOTIF-18/20; per-type preferences and business producers remain in their listed stories. [ASSUMPTION] Storeless warning/critical publication can be added to the catalog later, but personal push stays unavailable until NOTIF-20.
