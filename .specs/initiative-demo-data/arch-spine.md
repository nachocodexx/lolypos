# Architecture spine: hybrid demo data and fast eight-hour fixture (original DEMO-01 design)

Status: APPROVED on 2026-11-27 for DEMO-01, which is BUILT for an existing demo store. **Current architecture for DEMO-02:** [arch-revision-catalog.md](arch-revision-catalog.md), updated 2026-11-28 for N-product catalog reuse/creation, both stock types, uniform or exponential product popularity, varied sales, and an explicit optional `--worker-id` that assigns the selected worker to the historical shift and sales. **Proposed usability follow-up:** [configurable names with default `DEMO:<name>`](arch-revision-configurable-names.md), building on the earlier [name-or-ID design](arch-revision-friendly-identifiers.md). The two-store setup and command below are historical design notes and are superseded for DEMO-02. Source: [initiative-demo-data.md](initiative-demo-data.md), [UX-22 mobile review](../initiative-mobile-ux/epic-checkout-operations/ux-22-mobile-review.md), and the existing API routers, document serializers, use cases, and `lolypos/tests/test_e2e.py`.

## Current system and key finding

The API already provides the sequence needed for a realistic *current* shift report: create a store, provision staff, create catalog items, replenish/process inventory, create today's schedule, open a shift, create sales, close the shift, and read the report. The existing `test_e2e.py` exercises much of this path in-process. `lolypos/scripts/seed_products.py` is unsuitable because it writes to MongoDB directly and clears catalog collections.

The API-only short path avoids waiting for a shift to end: a worker opens it and records sales, then an authorized owner calls `POST /shifts/{id}/close`. The close use case only applies the “wait until scheduled end” rule to workers. It invokes report generation before returning, but the hook catches report failures, so a successful close response does **not** prove that the report exists. The CLI must read `GET /stores/{store_id}/shifts/{shift_id}/report` and fail clearly if absent.

There is also a hard API limit: `OpenShiftUseCase` requires a schedule for the current local day and rejects a second shift for the same schedule entry that day; store schedules cannot overlap. The fixture should generate two separate demo stores: one current open shift through the API and one past closed shift through bounded direct MongoDB writes. It must not claim the historical shift passed normal opening validation.

Time is the reason for the direct fixture. `CreateSaleRequest` has no timestamp input; the sale entity's `created_at` and shift `started_at`/`ended_at` come from the server clock on normal API writes. The live shift chart groups sales by stored `created_at` into configurable buckets (five minutes by default in the UI). The closed report calculates duration from stored start/end times. A burst of API sales creates a valid report quickly, but all points land near the start of the chart and the shift duration is short. In a disposable database, a fixture can write a *past* 09:00–17:00 shift and sales throughout that window in seconds.

The fixture must write more than a `sales` collection. `SaleDocument` embeds items, payment, and invoice; each item normally emits an inventory event after the sale is saved. The inventory processor changes `inventory_items`, so a direct fixture must make its processed events and final stock balance agree. Closing also saves a `shift_snapshots` document and generates a separate `shift_reports` document. The report generator reads the persisted shift, sales, catalog, expenses, and identity collections; reusing it is safer than hand-writing a report. The local root Compose stack runs LolyPos MongoDB as a replica set, which supports a transaction for the linked fixture writes. Report generation follows commit because the current generator does not pass a MongoDB session to its reads.

## Requirements and constraints

- **R1:** Reproducibly seed run-labeled stores and a manifest, using API setup plus a guarded historical fixture.
- **R2:** Provision workers through the real staff route and use authenticated sessions for live API actions; reference real profile IDs in fixture data.
- **R3:** Produce one current open shift and one historical, report-verified closed shift without waiting for scheduled end.
- **R4:** Support a UX-22 profile now and extensible full-UI profiles later.
- **R5:** Verify every created object and show actionable failure/partial-run output.
- **R6:** Retain optional real-time pacing for a separate API-only mode.
- **R7:** Place sales throughout a past eight-hour interval and close the synthetic shift at its end.
- **R8:** Keep sale, payment, invoice, stock event, inventory balance, snapshot, and generated report consistent.
- **R9:** Accept an explicit historical `--store-id`, or create a new historical store and use its returned ID; report both store IDs in the manifest.
- **C1:** Permit bounded direct LolyPos MongoDB writes only for historical fixture records; use API for identity/store/catalog/live setup.
- **C2:** Restrict fixture writes to disposable local Compose and reject remote/mismatched database targets.
- **C3:** Respect schedule and role rules for the live API path; label historical fixture data as synthetic.
- **C4:** Keep Xolo credentials out of logs and repo artifacts.
- **C5:** Do not wipe or reuse unrelated existing store data.
- **C6:** Keep server time for API actions; use explicit past timestamps only for the isolated fixture.
- **C7:** Require dry run, fresh run ID, transaction for linked fixture writes, and post-commit report verification.
- **C8:** Verify that every historical record and referenced catalog item belongs to the chosen owner-accessible demo store in the same local database.

These IDs match the initiative spec.

## Recommended implementation contract

Build a Python CLI at `lolypos/scripts/seed_demo_shift.py` using the repository's existing `httpx`, Motor, Pydantic document classes, and standard `argparse`. The first scenario is `ux22` with `--mode fast-history`: API setup for store/staff/catalog and current open shift, followed by a bounded local MongoDB fixture for yesterday's closed shift. `--store-id` selects the historical store explicitly; if omitted, the CLI creates that store and retains the ID returned by `POST /stores`. In both cases, the live open-state store is separate. Keep `--mode api-paced` as a later option. The CLI must use the same local LolyPos database as the API; `LOLYPOS_MONGODB_URI` and `LOLYPOS_MONGO_DATABASE_NAME` come from the environment, not command-line secrets.

Proposed full **two-store** command for DEMO-02 (not yet runnable). DEMO-01 currently accepts explicit store, worker, and variant UUIDs only; its runnable command is in [story-demo-01-plan.md](epic-shift-demo-fixture/story-demo-01-plan.md).

```sh
poetry run python scripts/seed_demo_shift.py \
  --mode fast-history --scenario ux22 --run-id ux22-8h-01 \
  --store-id "$DEMO_STORE_ID" \
  --api-base-url http://127.0.0.1:20000/api/v1 \
  --shift-date 2026-11-26 --start-local 09:00 \
  --duration-hours 8 --sales 24 --distribution even \
  --workers-per-store 1 --products-per-store 5 --initial-stock-per-variant 100 \
  --payment-mix CASH,CARD,TRANSFER,OTHER --seed 42 \
  --output /tmp/ux22-8h-01.json --dry-run

# After checking the preview, rerun the same command without --dry-run.
```

To have the script create a new historical demo store, omit `--store-id`; the API returns its UUID and the script uses that UUID for the historical fixture. The command still creates a separate live-state store. For an existing store, obtain its UUID from the authenticated `GET /stores` response and use that UUID as `DEMO_STORE_ID`. A supplied ID must pass `GET /stores/{store_id}` with the authenticated session, have an active owner membership in `store_users`, and match a dedicated demo store document in the target local MongoDB. [ASSUMPTION] Dedicated demo stores use the `[UX-DEMO:]` name prefix. The script never chooses the first store in a list.

Owner credentials and a demo-worker password come from environment variables. The script obtains bearer tokens and the `Temporal-Secret-Key` via `POST /profile/signin` using form data, keeps them in memory, and sends both headers where returned. [ASSUMPTION] A local Xolo instance and an owner account already exist. Worker usernames/emails are unique to `--run-id`. The `--shift-date` must be in the past in the created store's timezone and the 09:00–17:00 window must end before current local time.

### Sequential setup and fixture flow

| Step | Operation | Result used next |
| --- | --- | --- |
| Authenticate | `POST /profile/signin` as owner; later as worker | Bearer token and temporal secret, never logged. |
| Select stores | If `--store-id` is given, validate that historical store through `GET /stores/{store_id}` and MongoDB; otherwise `POST /stores` for it. Always `POST /stores` for the separate live-state store. | `historical_store_id` and `live_store_id`. Stop if the run name or intended historical window conflicts with existing data. |
| Provision | `POST /stores/{id}/staff` | Worker profile/username; actual Xolo identity is created. |
| Catalog | `POST /stores/{id}/catalog/categories`, `/brands`, `/products`, `/products/{product_id}/variants`, and `/products/{product_id}/activate` | Real variant IDs/SKUs with deterministic prices and names. |
| Stock setup | `POST /inventory/replenish`, then `POST /inventory/process?store_id=...` and `GET /inventory/{variant_id}/{store_id}?inventory_scope=variant` | Confirm stock exists before the historical fixture and current live shift. |
| Current open state | Create today's schedule and worker `POST /shifts/open` in the live-state store | A real open shift, separate from the historical closed store. Add a few current sales through `POST /sales` for checkout review. |
| Plan history | Resolve the selected historical store's timezone; validate past local date and eight-hour window; deterministically distribute 24 sale times and prices | Preview exact shift, sale, payment, and inventory totals with the selected `historical_store_id` before writes. |
| Commit fixture | In one local MongoDB transaction, insert historical `shifts`, `sales`, `inventory_events`, update matching `inventory_items`, and insert `shift_snapshots` | Linked documents are all present or all absent. Use the repository's document serializers and `historical_store_id` for each store-scoped record; mark historical stock events processed so the background worker does not deduct twice. |
| Generate report | After commit, call `GenerateShiftReportUseCase` and `MongoShiftReportRepository.save` against the same local database | Persist the computed `shift_reports` record; `generated_at` is the real run time, while `started_at`/`ended_at` are the simulated past times. |
| Verify | Read shift analytics and `GET /stores/{historical_store_id}/shifts/{shift_id}/report`; compare report totals, duration, sale timestamps, stock balances, and store IDs | Write a secret-free manifest with both store IDs and UI routes. Stop visibly if any report or reconciliation check fails. |

The API payload field names and role checks come from the local routers/schemas. The historical document format comes from `ShiftDocument`, `SaleDocument`, `InventoryEventDocument`, `InventoryItemDocument`, and `ShiftSnapshotDocument`. Use domain constructors where possible, then the serializers; explicitly set all synthetic timestamps, including embedded payment and invoice times. [ASSUMPTION] The first profile uses per-variant inventory, MXN, no tax or promotion, no customer credit, and one item per sale to make reconciliation straightforward. A later profile can add shared inventory, credit, voids, and expenses after their linked records are modeled.

### Parameters and run behavior

- `--mode fast-history` selects the bounded MongoDB fixture; `--scenario ux22` selects the two-store review dataset. [ASSUMPTION] `--mode api-paced` is a later, separate implementation path.
- `--store-id <UUID>` means “put the historical closed shift and its sales in this existing local demo store.” If absent, create a new historical store and use the returned ID. This flag never selects the separate live open-state store. Before writing, compare the ID returned by `GET /stores/{store_id}` with the `_id` in the target `stores` collection, confirm an active owner `store_users` membership and a demo-labeled store, and check for run/date collisions.
- `--run-id` labels every generated store and username and identifies the manifest. Refuse reuse unless a future explicit resume flow is implemented. `--seed` makes product choice, amounts, and sale times deterministic.
- `--shift-date` and `--start-local` define a past local start; `--duration-hours 8` defines the end. Reject a future end and daylight-saving windows whose actual UTC duration differs from eight hours unless the requested duration semantics are made explicit. Use the store's configured timezone.
- `--sales 24` and `--distribution even` place completed sales throughout the interval; `--payment-mix CASH,CARD,TRANSFER,OTHER` rotates the requested methods. [ASSUMPTION] The first distribution includes a little deterministic jitter while preserving the first/last sale inside the interval.
- `--workers-per-store 1`, `--products-per-store 5`, and `--initial-stock-per-variant 100` bound the API-created demo catalog and starting stock. The fixture checks that per-variant sale quantities never exceed those starting balances.
- `--api-base-url` points to the local API for setup and verification. `--output` writes the manifest. `--dry-run` validates parameters and environment and prints the intended plan without API or database writes.
- The script reads `LOLYPOS_MONGODB_URI` and `LOLYPOS_MONGO_DATABASE_NAME` from environment; it refuses a nonlocal host and proves the selected or API-created historical store ID exists in that exact database before fixture writes. Owner and worker credentials use task-specific environment variables whose exact names the implementation story will define. No `--allow-remote` option exists for direct-write mode.
- Every API write checks status/ID. Mongo fixture writes use a local replica-set transaction. Report generation occurs after commit and may fail separately; on failure, preserve the run-scoped manifest with a clear `report_missing` state and rerun-safe report generation procedure. Never silently retry a non-idempotent create.
- The manifest contains run ID, mode, `historical_store_id`, `live_store_id`, local/UTC shift window, worker/shift/sale/report IDs, counts, reconciliation results, and UI paths (`/shifts/open`, `/owner/shifts`, `/owner/shifts/reports`). It contains no tokens, passwords, or MongoDB URI. Do not auto-delete data at exit.
- Every historical `shifts.store_id`, `sales.store_id`, `inventory_events.store_id`, `inventory_items.store_id`, and generated `shift_reports.store_id` must equal `historical_store_id`; the run's catalog variants must belong to it. `shift_snapshots` does not carry a `store_id`, so verify that its `shift_id` refers to that historical shift. Verify the historical worker's `store_users` membership in the same store. Reject any cross-store reference before transaction commit and recheck after report generation.
- `full` is a later profile adding customers, expenses, inventory alerts, and other UI modules; its direct-fixture scope must be separately reviewed because each feature has more linked records.

## External reference comparison

| Approach | Latency | Fault tolerance | Complexity and operational trade-off |
| --- | --- | --- | --- |
| **Hybrid API setup plus local MongoDB transaction (recommended)** | Generates a past eight-hour sale timeline in seconds plus normal API setup time; no wall-clock wait. | A transaction makes the linked fixture writes all-or-nothing on the local replica set; post-commit report generation needs a visible recovery step if it fails. | Reuses the app's serializers and report generator, but requires checks for every linked record and strict local database targeting. [MongoDB transaction reference](https://www.mongodb.com/docs/manual/data-modeling/enforce-consistency/transactions/). |
| **[MongoDB `mongorestore`](https://www.mongodb.com/docs/database-tools/mongorestore/)** | Bulk loading a prebuilt dump is fast; no wall-clock wait. | Restores a snapshot but does not itself verify that generated IDs, Xolo users, store ownership, stock, or reports agree with the running app. | Good for a fixed full-database snapshot; more cumbersome for parameterized run IDs, dates, and per-run sale counts. `--nsFrom`/`--nsTo` can remap namespaces, but app-level reconciliation remains our responsibility. |
| **[Stripe sandbox test clocks](https://docs.stripe.com/billing/testing)** as a server-time reference architecture | Advances time without real waiting while keeping API behavior under its test clock. | Sandbox separation confines test state; a LolyPos equivalent would need consistent clock injection across shifts, sales, stock, reports, and background jobs. | Better future choice for exercising the entire real API workflow, but requires backend changes and operational controls. |
| **[Playwright browser clock](https://playwright.dev/docs/clock)** | Advances only browser-visible timers quickly. | LolyPos server timestamps remain unchanged, so chart and report data would disagree with the browser clock. | Useful for client timer tests, insufficient for generating the historical database state. |

The speed, recovery, and maintenance comparison is an **inference** from each external system's documented scope and this repository's storage code, not a measured benchmark. MongoDB transactions require a replica set or sharded cluster; the root Compose file configures a LolyPos replica set. The fixture approach satisfies this UI review, while a server clock would be needed to test a *real* eight-hour API workflow quickly.

### Concrete eight-hour example

With `--store-id "$DEMO_STORE_ID" --shift-date 2026-11-26 --start-local 09:00 --duration-hours 8 --sales 24`, the existing demo store identified by `$DEMO_STORE_ID` receives the closed shift and all 24 historical sales. The shift has `started_at` at 09:00 and `ended_at` at 17:00 in that store's timezone. Sales receive timestamps spread through that interval: for example, one near 09:10, another near 12:20, and another near 16:45. The script creates matching embedded payments/invoices and processed stock events, then computes the report from those documents. The report should show `duration_seconds = 28800`, 24 completed sales, and a payment breakdown matching the selected mix. `generated_at` records when the fixture was actually created. The separate current-day store stays open for live checkout review; it is not represented as having been open for eight hours.

## Boundaries

- No application source, database contents, backend route, deployment configuration, or ticket status changes are part of this architecture proposal.
- Direct writes are scoped to synthetic historical fixture records in a disposable local LolyPos database. The fixture deliberately bypasses normal sale and shift business rules, so it is evidence for UI layout and read-model behavior only.
- No change to the operating-system clock, browser clock, Xolo database, production database, or live store data. The earlier API-only path remains available as a separate future mode for end-to-end rule verification.
- No automatic cleanup of Xolo users or stores. A cleanup plan needs its own explicit API and identity review.

## Done when

- A future implementation can seed one real current open shift and one synthetic eight-hour closed-report shift in a disposable local stack from a documented command.
- The closed report is generated by `GenerateShiftReportUseCase`, returned by the API, and has an eight-hour duration, 24 sales for the example input, matching payment totals, and no sale outside the shift window.
- Inventory balances match the processed synthetic sale events; no fixture event remains pending for the background processor to deduct again. The shift snapshot and report totals reconcile with the seeded sales.
- `--dry-run` has no writes; nonlocal or mismatched MongoDB targets and reused run IDs are rejected. Partial post-commit failure yields a secret-free manifest and a clear report-recovery step.
- Supplied `--store-id` is visible as `historical_store_id` in the manifest, and every historical store-scoped record has that ID; omitting it results in a newly created historical store ID with the same guarantees. The separate `live_store_id` is never assigned to a historical sale.
- UX-22 reviewers can open the generated stores and inspect the actual phone layouts; a separate full-UI profile is scoped after the initial path is accepted.

## Open questions

1. [ASSUMPTION] Is local Compose with working Xolo the only supported fixture target for the first build?
2. Which extra modules must `full` populate before a broad UX pass is useful?
3. [ASSUMPTION] Is one current open store plus one yesterday 09:00–17:00 closed store the right UX-22 review set?
4. [ASSUMPTION] Should a later story add a controlled server clock to test an eight-hour API workflow, or is a historical database fixture sufficient for the current UI review?
