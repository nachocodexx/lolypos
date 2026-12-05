# NOTIF-11 — Owner notice for a worker sale

Status: DONE. The user verified manual worker-sale checkout and the authorized notification detail view on device. NOTIF-10, NOTIF-09, and NOTIF-20 are DONE.

## Build

- At the normal checkout endpoint, after the sale use case returns successfully, record an authenticated worker sale completion scoped to the same active store and the worker's own shift. Capture the worker ID, authoritative role, display name, store name, and final total. Leave checkout validation and sale read routes to their existing stories.
- Use a small durable completion record keyed by sale ID and retry pending delivery from the existing notification worker. Feed the trusted publisher with the captured actor and restricted owner/manager audience. Keep existing stable recipient IDs and Inbox/Push rules. Advertise the sale type as active in preferences.
- Show the catalog receipt icon in the inbox and reuse the recipient- and store-authorized notice detail view in the inbox and Web Push path. No sale or receipt action is required until SALES-01 and HARDEN-04 settle authorization.

## Verification

- Unit tests cover checkout notification eligibility and source handling. Disposable MongoDB integration tests cover checkout success, failed required work after sale insertion, one notice per sale, owner/manager fan-out, active and matching assignments, store isolation, opt-outs, retry state, and authorized detail when the sale is unavailable.
- Run Python lint and tests plus UI navigation regression tests. Record manual disposable-store checkout verification separately.

## Implementation and review

- The checkout route hands the completed sale and authenticated identity to `worker_sale.py` after required inventory and credit work succeeds. The producer verifies the worker's current profile role, active store and assignment, and matching shift. It stores the verified actor and template values keyed by sale ID. The notification worker retries due records using the index created at database startup.
- The trusted publisher verifies production `sale.completed` sources against that record and selects eligible active owners and managers with matching global roles. It preserves stable recipient IDs and existing attention and push state. Info push still requires Inbox, per-type Push, and device opt-ins. Production actor checks preserve marked demo fixture behavior.
- Preferences mark the sale producer active. The inbox shows the receipt icon and opens the existing recipient-authorized notice detail; it remains readable if the original sale is gone. Sale routes and receipt access rules stay under SALES-01 and HARDEN-04.
- R1 and C1/C2/C6 were checked through source verification, seller eligibility, owner/manager fan-out, cross-store negatives, separate state, checkout failures, deduplication, and protected detail. R2 and C3/C7 were checked through preference defaults, per-type opt-outs, and eligible device push.
- Once the completion record is stored, publication failures retry. If the completion record itself cannot be written after checkout succeeds, checkout remains successful and a notice can be missed. Checkout idempotency and an atomic cross-context commit are outside this story.

## Results

- Passed 110 Python domain/startup checks and 56 focused suite tests using a disposable MongoDB replica set. The suite includes two new worker-sale modules and existing sales, publishing, preference, personal inbox, push, and test-sender regressions. Twelve Vitest navigation and notification-store checks passed. Targeted Ruff and ESLint passed, as did the UI type check.
- A pre-change run identified six existing sale-unit failures because old fixtures pass an in-memory repository without the required inventory port methods. The HTTP sales regression suite passed. No live push was sent.
- The user confirmed the manual worker-sale checkout and authorized notification detail view on device.

## Implementation walkthrough

- `lolypos/src/lolypos/contexts/sale/api/router.py` calls the completion hook only after the normal checkout finishes. A notice failure leaves the successful checkout response intact.
- `lolypos/src/lolypos/contexts/notification/infrastructure/worker_sale.py` validates the authenticated worker against the profile, store assignment, and shift, then captures the immutable sale snapshot in `notification_sale_completions`. The publisher attempts delivery immediately. If that attempt fails, the existing 30-second worker polls due records again. `lolypos/src/lolypos/db/__init__.py` indexes pending work.
- `lolypos/src/lolypos/contexts/notification/infrastructure/publisher.py` verifies the sale marker and reads its worker identity, scope and template values before publication. Sale audience selection matches each active assignment to the authoritative lead profile. The existing insert-only notice and recipient IDs preserve prior state. `preferences.py` exposes the sale type as active and the existing preference and device checks govern delivery.
- `lolypos-ui/src/pages/notifications.vue` shows the catalog receipt icon. The existing notice detail route authorizes the current selected store and recipient, then displays the captured title, total and sender. It stays useful if the sale is removed.

The completion hook follows the existing checkout writes. Recovery begins once the completion marker is stored. Failure to insert the marker is logged while checkout stays successful. Combining checkout writes and marker insertion into one transaction is outside this story.
