# NOTIF-18 build plan

Status: BUILT, pending user review. Track: One Session. Source: NOTIF-18 in `tickets.toml`, epic R5/C1/C2/C6, initiative R10/C1/C2/C9, and `arch-spine.md` personal inbox contract. NOTIF-08 is DONE.

## Exact files and interfaces

- Add `lolypos/src/lolypos/contexts/notification/api/personal_router.py` for authenticated `GET /notifications/me`, `GET /notifications/me/counts`, `POST /notifications/me/seen-all`, `POST /notifications/me/read-all`, `POST /notifications/me/{notification_id}/read`, and `GET /notifications/me/{notification_id}`. The optional `store_id` query selects one currently authorized active store plus personal records; omission selects personal records only. Counts report `total`, `active_store`, and `personal`, each with unseen/unread values. Items include `scope` and preserve the stored sender snapshot or safe legacy label.
- Register the new router in `lolypos/src/lolypos/api/v1/router.py`. Leave `/stores/{store_id}/notifications` unchanged. Add a recipient-first index in `lolypos/src/lolypos/db/__init__.py` if the combined query needs it.
- Add `lolypos/tests/test_notification_personal.py` for end-to-end HTTP and persisted MongoDB checks. Use the NOTIF-08 publisher for real personal fixtures and existing inventory/store fixtures for compatibility.

## Decisions and boundaries

- A selected store is checked with the existing store authorization service on every operation. Store-linked individual read/detail requires its matching optional `store_id`; without a store selector, only personal records are reachable. [ASSUMPTION] This applies the ticket's selected-scope rule consistently to individual actions.
- `store_id = null` means an explicit personal record; records missing `store_id` are not silently treated as personal. [ASSUMPTION] This keeps older malformed rows out of the personal feed.
- Count JSON shape is `{total: {unseen, unread}, active_store: {unseen, unread}, personal: {unseen, unread}}`. [ASSUMPTION] The ticket names these three count groups but does not prescribe a wire shape.
- Full detail retains the notice text if its typed product/variant destination was deleted, and omits that stale action. The in-app detail page, combined bell/UI, preferences, and personal push remain NOTIF-10/19/09/20.

## Verification

- Two users and two stores: one recipient sees their personal notice once across store selections; only the selected authorized store is included; no selected store returns personal only.
- Count and pagination, independent seen/read state, repeated bulk actions, server cutoff with late arrival, individual read/detail recipient checks, revoked/inactive store access, forged recipient rows, and deleted destination fallback.
- Existing store notification routes and inventory episodes still pass. Run the Python domain/bootstrap suite and focused MongoDB notification/inventory integration tests. Record results, self-review R5/C1/C2/C6, and mark this plan BUILT only after verification.

## Built walkthrough and self-review

- `personal_router.py` adds the six recipient-authorized routes. A signed-in user's ID is the only recipient selector. An optional store ID is checked against the current active store assignment and the existing authorization service before any combined query. `store_id = null` selects explicit personal rows; missing store IDs are excluded. A list returns newest first with a stable cursor and cutoff; counts split personal, selected store, and total. Seen/read writes are monotonic and scoped to the selected view. Individual actions also require the selected store ID for store-linked notices. Detail keeps full content and removes stale or unsafe inventory actions.
- `api/v1/router.py` registers the new route; the old store routes remain in place. `db/__init__.py` adds a recipient-first index for the combined feed. `docs/api/reference.md` documents the new endpoints and corrects the prior zero-threshold description.
- `tests/test_notification_personal.py` covers two users and stores, personal-only and combined views, pagination, count groups, cutoff and repeated actions, authentication, inactive/revoked store access, recipient-only read/detail, a forged recipient row, and deleted/unsafe destinations. Existing notification publisher, store-route, inventory alert, and inventory HTTP tests still pass.
- R5/C1/C2/C6 review: personal publication stays with NOTIF-08's verified system sender and explicit recipient IDs; no route accepts a caller-supplied recipient ID. Store selection is authorized on every operation, and saved attention state is never reset. The existing store API and inventory episodes are unchanged. NOTIF-19/10/20 retain the combined UI/detail page and personal push work.

## Test results

- `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts='' -q`: **110 passed**.
- Disposable MongoDB 8 replica set, `LOLYPOS_MONGODB_URI=mongodb://127.0.0.1:55438/?directConnection=true poetry run pytest tests/test_notification_personal.py tests/test_notifications.py tests/test_notification_publisher.py tests/test_inventory_alert_policy.py tests/test_inventory.py -o addopts='' -q`: **31 passed**, one existing FastAPI HTTP 422 deprecation warning.
- Final focused personal HTTP rerun after the authentication and destination checks: **4 passed**. No UI code, deployment configuration, or background worker changed.
