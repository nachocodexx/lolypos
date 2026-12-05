# DEMO-02 build plan: one-store catalog and shift review fixture

Status: BUILT on 2026-11-28, pending disposable Compose and phone verification. The user explicitly requested implementation. Source: [initiative](../initiative-demo-data.md), [current architecture](../arch-revision-catalog.md), and the [DEMO-02 board entry](tickets.toml).

## Scope and files

- Extend `lolypos/scripts/seed_demo_shift.py` with a `--scenario ux22` path while retaining the existing DEMO-01 CLI.
- Add a small setup/planning helper under `lolypos/scripts/` for store/worker/catalog API operations and deterministic uniform or exponential product selection.
- Update `lolypos/seed_store.sh` with executable examples for an existing store/worker and a fresh store.
- Add focused tests under `lolypos/tests/` for worker/store attribution, catalog deficit and stock-type selection, distribution feasibility/coverage, and document/stock/report reconciliation.
- Update this plan, the epic and project context with actual verification and known limits, then mark the story BUILT. Device review remains HITL.

## Interface and execution flow

`--scenario ux22 --mode fast-history` accepts optional `--store-id` and `--worker-id`, catalog counts, `--stock-mix`, sale count or hourly average, product distribution (`uniform` or `exponential` with X/Y), `--cover-all-variants`, seed, past shift window, and output/dry-run. Existing DEMO-01 arguments still work without `--scenario`.

Authenticate an owner via local API. Select or create one demo store, then select the explicitly requested eligible worker or discover/provision a worker. Reuse eligible brands/categories/products/variants through API reads; create only deficits through API. Replenish stock through the API and process events. Plan sales with both stock scopes before writes. Write one closed historical shift, sales/events/balances/snapshot in a local Mongo transaction, generate and verify the report. Reuse/open today's shift only for the selected worker's authenticated session; if unavailable, record an explicit partial live-shift result.

## Verification

- Unit tests cover the pure catalog/distribution planner, worker ID validation, multi-variant document creation and stock aggregation.
- Existing DEMO-01 tests remain green. Run API domain/test gates available locally and a disposable local Compose smoke run if services are available.
- Check `--help`, `seed_store.sh` syntax, dry-run no-write behavior, report/worker/store/stock reconciliation, and secret-free manifest. Never run against a remote or production database.

## Boundaries

No backend/UI route changes, no Xolo direct writes, no collection wipes, no real eight-hour wait. A direct historical fixture validates read models and report UI data, not live checkout rules. Do not mark the HITL phone review DONE from automated tests.

## Build walkthrough

- `scripts/seed_demo_shift.py` accepts `--scenario ux22` with catalog counts, stock mix, worker/store IDs, sale count or hourly average, uniform or exponential product popularity, and optional variant coverage. Without `--scenario`, the original single-variant DEMO-01 path still requires its three IDs.
- `scripts/demo_ux22.py` authenticates the owner, selects or creates one dedicated `[UX-DEMO:]` store, validates an explicit same-store worker or selects/provisions one, and reuses eligible brands, categories, products, and variants before filling deficits through API routes. It plans sale/product/variant selections, stock by scope, then replenishes through API. Historical shift, sales, processed events, stock decrements, and snapshot commit in one local MongoDB transaction. It generates the report and verifies the report API, worker/store attribution, event count, and stock balances. A same-worker live shift is reused or opened through worker authentication; missing credentials produce an explicit partial result.
- `seed_store.sh` has runnable existing-store and fresh-store examples. Both preview with `--dry-run` by default; set `DRY_RUN=0` for the actual fixture. The Compose run mounts the local script and output directory, using the API service's local MongoDB configuration. The output manifest records IDs, catalog counts, product/variant sale counts, top sale and revenue shares, stock needs, report ID, and live-shift status without credentials.
- A fresh store requires `LOLYPOS_DEMO_WORKER_PASSWORD` to create its worker. For an existing selected worker, the same password and matching `LOLYPOS_DEMO_WORKER_USERNAME` permit opening today's shift; if absent, the historical report can still be generated.

## Verification result

- `poetry run pytest tests/test_seed_demo_shift.py tests/test_demo_ux22.py -o addopts=''`: 12 passed. The new tests cover stock-type quotas, exponential 20/80 coverage and minimum 160 sales, worker attribution and mixed stock events, dry-run no-write behavior, API creation routes, and complete-catalog reuse.
- `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts=''`: 84 passed.
- `python3 -m py_compile scripts/seed_demo_shift.py scripts/demo_ux22.py`, `bash -n seed_store.sh`, and CLI `--help`: passed.
- A real disposable Compose smoke run was attempted but Docker socket access was denied in this sandbox. API-backed creation, historical commit, report reads, and phone UI inspection remain unverified end to end. Run the shell example in a local disposable stack, inspect the manifest and owner report screen, and complete the HITL phone review before marking DONE.
