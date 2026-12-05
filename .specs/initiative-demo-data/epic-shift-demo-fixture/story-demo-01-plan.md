# DEMO-01 build plan — existing-store eight-hour fixture

Status: DONE by explicit user sign-off on 2026-12-04. Approved ticket: [DEMO-01](tickets.toml). Sources: [project context](../../project-context.md), [architecture](../arch-spine.md), and [epic](epic-shift-demo-fixture.md). Track: Epic-Sized initiative, first One Session story. [ASSUMPTION] The first usable slice takes an existing dedicated demo store, active worker/store member, active per-variant product, and stock item; automatic entity creation belongs to DEMO-02.

## Target files

- `lolypos/scripts/seed_demo_shift.py`: local-only CLI, deterministic fixture planner, MongoDB transaction, existing report generation, reconciliation, and secret-free manifest.
- `lolypos/tests/test_seed_demo_shift.py`: focused tests for timestamp planning, local URI/time/store guardrails, document consistency, and report checks without a live database.
- `.specs/backlog/tickets.toml` and this epic's `tickets.toml`: DEMO-01 is DONE by the user's explicit 2026-12-04 sign-off.

## CLI and data contract

- Required: `--store-id`, `--worker-id`, `--variant-id`, `--run-id`, `--shift-date`, `--start-local`, and `--output`. Optional: `--duration-hours` (8), `--sales` (24), `--seed` (42), `--payment-mix` (four methods), `--dry-run`.
- Read `LOLYPOS_MONGODB_URI` and `LOLYPOS_MONGO_DATABASE_NAME` from environment. Reject nonlocal MongoDB hosts, unknown database names, missing local replica-set support, non-demo stores, missing worker membership, cross-store or shared-inventory variant, inadequate stock, duplicate run IDs, future windows, and existing output files.
- Deterministically build closed shift, completed sales with embedded item/payment/invoice, processed inventory events, matching current inventory quantity, and snapshot using existing domain/document classes. All historical store-scoped records carry the explicit store ID. Persist linked records within one MongoDB transaction. Generate and save report after commit using existing use case/repository, then check duration, counts, money, payments, stock, and store ID.
- `--dry-run` makes no writes. Manifest includes input IDs, generated IDs, timestamps, counts, totals, report state, and UI route; never credentials or MongoDB URI. If report generation fails after commit, preserve the manifest and return a clear recoverable error.

## Verification

- Test planning over eight hours, payment rotation, deterministic IDs/timestamps, invalid date/method/URI/stock/store conditions, and all store IDs in serialized documents.
- Run focused tests and repository API domain/use-case suite with coverage override as needed. Check `--help` and Python compilation. If MongoDB is available, run a disposable integration smoke test only with a dedicated demo store; do not mutate real store data.
- Self-review each epic R1/R2 and C1–C3, including transaction scope and post-commit failure behavior.

## Boundaries

- No new API routes, UI changes, Xolo writes, automatic store/staff/catalog setup, current open shift, or full-UI profile in DEMO-01. DEMO-02 follows this story.

## Execution now available

From the repository root, with the local Compose stack running, set `DEMO_STORE_ID`, `DEMO_WORKER_ID`, and `DEMO_VARIANT_ID` to actual UUIDs in a dedicated active `[UX-DEMO:]` store. The worker must be an active store member with a local profile, the variant must belong to an active per-variant product in that store, and its processed stock must cover the requested sales plus its reorder point. Use a fresh run ID and a past date in the store timezone.

```sh
mkdir -p /tmp/lolypos-demo-output
docker compose run --rm --no-deps \
  -v "$PWD/lolypos/scripts:/app/scripts:ro" \
  -v /tmp/lolypos-demo-output:/output \
  lolypos python scripts/seed_demo_shift.py \
  --store-id "$DEMO_STORE_ID" --worker-id "$DEMO_WORKER_ID" \
  --variant-id "$DEMO_VARIANT_ID" --run-id ux22-8h-01 \
  --shift-date 2026-11-26 --start-local 09:00 \
  --duration-hours 8 --sales 24 --seed 42 \
  --payment-mix CASH,CARD,TRANSFER,OTHER \
  --output /output/ux22-8h-01.json --dry-run
```

Run again without `--dry-run` to persist the fixture. The host manifest is `/tmp/lolypos-demo-output/ux22-8h-01.json`; the owner report route is `/owner/shifts/reports`. The current script reads local Compose `LOLYPOS_MONGODB_URI` and `LOLYPOS_MONGO_DATABASE_NAME` from the service environment. It does not create a store, worker, or variant. The full two-store command in the architecture belongs to DEMO-02.

## Walkthrough and verification

- `lolypos/scripts/seed_demo_shift.py`: validates the local replica set, selected demo store/member/variant, past time window, stock, and unique run ID. It plans deterministic sales, persists the linked fixture in one transaction, computes the existing Z-report after commit, reconciles report/payment/stock totals, and writes a manifest. A report failure leaves committed fixture IDs and a recovery note in that manifest.
- `lolypos/tests/test_seed_demo_shift.py`: five pure tests check deterministic eight-hour timing, local URI and input rejection, document ownership/payment/event timestamps, report mismatch detection, and cross-store variant rejection.
- Verification passed: five tests under Python `unittest` in the running API container; Python compile; CLI `--help` in a one-off Compose container; a disposable `lolypos_demo` MongoDB smoke run returned 24 completed sales, `duration_seconds=28800`, and stock 100→76, then removed the test database.
- The repository's `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts=''` could not start: local Poetry lacks pytest, and `poetry install --with dev` could not reach PyPI. The API container has runtime dependencies but no pytest. No production or existing store data was modified for verification.
- Self-review: epic R1/R2 and C1–C3 are met for the existing-store slice. Initiative C8's authenticated API owner check and R1–R4's auto setup remain in DEMO-02; DEMO-01 checks active owner/member/catalog ownership in the local DB. The phone review remains UX-22 HITL.
